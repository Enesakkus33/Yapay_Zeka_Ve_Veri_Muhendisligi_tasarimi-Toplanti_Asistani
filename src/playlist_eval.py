"""
playlist_eval.py
----------------
50+ videoluk YouTube oynatma listelerini uçtan uca test etmek için:
1. Playlist videolarını listeler (manifest.csv).
2. Her video için ses indirir, varsa YouTube altyazısını çeker, tek bir önbellekli
   Whisper modeliyle transkripsiyon yapar ve Gemini ile ders notu üretir.
3. Her video sonrası checkpoint (records.jsonl) tutar; yarıda kesilirse devam eder.
4. Referanslı (altyazı WER/ROUGE-L) ve referanssız (logprob, tekrar, RTF,
   grounding, bölüm bütünlüğü) otomatik metrikleri hesaplar.
5. Elle test (manuel inceleme) için tabakalı örneklem işaretli `manual_eval.csv`
   üretir ve elle doldurulan puanları otomatik metriklerle birleştirip final rapor oluşturur.

Kullanım:
  python src/playlist_eval.py run "<PLAYLIST_URL>" --limit 50 --whisper-model base
  python src/playlist_eval.py finalize results/playlist_<ID>
"""

import argparse
import json
import logging
import os
import re
import sys
import time
from datetime import date
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pandas as pd
from dotenv import load_dotenv

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

load_dotenv(ROOT_DIR / ".env")

from src.extractor import (
    download_audio,
    fetch_playlist_videos,
    fetch_youtube_subtitles,
    get_whisper_model,
    transcribe_audio_detailed,
)
from src.summarizer import generate_study_notes_with_meta
from src.extract import llm_tasks, rule_tasks
import src.evaluate as ev

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger(__name__)


def _safe_filename(text: str, max_len: int = 45) -> str:
    safe = re.sub(r"[^\w\s-]", "", text).strip()
    safe = re.sub(r"[\s]+", "_", safe)
    return safe[:max_len] if safe else "video"


def _playlist_id_from_url(url: str) -> str:
    parsed = urlparse(url)
    qs = parse_qs(parsed.query)
    if "list" in qs and qs["list"]:
        return re.sub(r"[^\w-]", "", qs["list"][0])
    return _safe_filename(url, max_len=24)


def _load_existing_records(jsonl_path: Path) -> dict[str, dict]:
    records: dict[str, dict] = {}
    if not jsonl_path.exists():
        return records
    for line in jsonl_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
            if rec.get("video_id"):
                records[rec["video_id"]] = rec
        except Exception:
            continue
    return records


def _append_record(jsonl_path: Path, record: dict) -> None:
    with open(jsonl_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def _build_stratified_sample_ids(df: pd.DataFrame, sample_size: int) -> set[str]:
    """
    Elle test için en riskli (düşük grounding / yüksek low_conf / yüksek WER),
    medyan ve en iyi videolardan dengeli bir örneklem seçer.
    """
    ok_df = df[df["status"].isin(["ok", "asr_only"])].copy()
    if ok_df.empty or sample_size <= 0:
        return set()
    if len(ok_df) <= sample_size:
        return set(ok_df["video_id"].tolist())

    selected: list[str] = []

    def _pick(ids):
        for vid in ids:
            if vid not in selected and len(selected) < sample_size:
                selected.append(vid)

    # 1. En düşük grounding veya en yüksek low_conf (potansiyel sorunlular)
    if "grounding_rate" in ok_df and ok_df["grounding_rate"].notna().any():
        _pick(ok_df.sort_values("grounding_rate", ascending=True)["video_id"].head(3))
    if "low_conf_ratio" in ok_df:
        _pick(ok_df.sort_values("low_conf_ratio", ascending=False)["video_id"].head(3))
    if "caption_wer" in ok_df and ok_df["caption_wer"].notna().any():
        _pick(ok_df.sort_values("caption_wer", ascending=False)["video_id"].head(2))
        _pick(ok_df.sort_values("caption_wer", ascending=True)["video_id"].head(2))

    # 2. Kısa / orta / uzun süre çeşitliliği ve rastgele tamamlama
    if "duration_min" in ok_df:
        sorted_dur = ok_df.sort_values("duration_min")
        mid = len(sorted_dur) // 2
        _pick([sorted_dur.iloc[0]["video_id"], sorted_dur.iloc[mid]["video_id"], sorted_dur.iloc[-1]["video_id"]])

    remaining = [vid for vid in ok_df["video_id"].sample(frac=1, random_state=42).tolist() if vid not in selected]
    _pick(remaining)
    return set(selected)


def _compute_summary(df: pd.DataFrame) -> dict:
    total = len(df)
    ok_df = df[df["status"].isin(["ok", "asr_only"])]
    err_df = df[~df["status"].isin(["ok", "asr_only"])]

    numeric_cols = [
        "duration_min",
        "download_time_sec",
        "asr_time_sec",
        "llm_time_sec",
        "total_time_sec",
        "rtf",
        "time_per_10min_sec",
        "transcript_words",
        "words_per_min",
        "avg_logprob",
        "avg_no_speech_prob",
        "low_conf_ratio",
        "repetition_ratio",
        "caption_wer",
        "caption_rouge_l",
        "notes_words",
        "compression_ratio",
        "section_completeness",
        "grounding_rate",
        "summary_rouge_l",
        "task_count",
        "source_link_rate",
    ]

    agg: dict[str, dict] = {}
    for col in numeric_cols:
        if col not in ok_df.columns:
            continue
        series = pd.to_numeric(ok_df[col], errors="coerce").dropna()
        if series.empty:
            continue
        agg[col] = {
            "count": int(series.count()),
            "mean": round(float(series.mean()), 4),
            "median": round(float(series.median()), 4),
            "min": round(float(series.min()), 4),
            "max": round(float(series.max()), 4),
            "p95": round(float(series.quantile(0.95)), 4),
        }

    return {
        "total_videos": int(total),
        "succeeded": int(len(ok_df)),
        "failed": int(len(err_df)),
        "success_rate": round(len(ok_df) / total, 4) if total else 0.0,
        "languages": ok_df["language"].value_counts().to_dict() if "language" in ok_df else {},
        "devices_used": ok_df["device_used"].value_counts().to_dict() if "device_used" in ok_df else {},
        "llm_models_used": ok_df["model_used"].value_counts().to_dict() if "model_used" in ok_df else {},
        "metrics": agg,
    }


def _write_report(out_dir: Path, playlist_title: str, playlist_url: str, df: pd.DataFrame, summary: dict, manual_summary: dict | None = None) -> Path:
    m = summary.get("metrics", {})

    def _fmt(key: str, pct: bool = False) -> str:
        item = m.get(key)
        if not item:
            return "-"
        if pct:
            return f"ort: {item['mean']*100:.1f}% | med: {item['median']*100:.1f}% | p95: {item['p95']*100:.1f}%"
        return f"ort: {item['mean']:.3f} | med: {item['median']:.3f} | p95: {item['p95']:.3f}"

    lines = [
        f"# 📊 Playlist Toplu Test Raporu: {playlist_title}",
        "",
        f"- **Playlist URL:** {playlist_url}",
        f"- **Toplam Video:** {summary['total_videos']} | **Başarılı:** {summary['succeeded']} | **Hatalı:** {summary['failed']} (**Başarı Oranı:** %{summary['success_rate']*100:.1f})",
        f"- **Diller:** {summary.get('languages', {})}",
        f"- **ASR Cihazları:** {summary.get('devices_used', {})}",
        f"- **Kullanılan LLM Modelleri:** {summary.get('llm_models_used', {})}",
        "",
        "## 📈 Otomatik Metrik Özeti",
        "",
        "| Kategori | Metrik | Sonuç (Ort / Medyan / P95) |",
        "| :--- | :--- | :--- |",
        f"| **Hız** | RTF (ASR Süresi / Video Süresi) | {_fmt('rtf')} |",
        f"| **Hız** | 10 dk Video Başına ASR Süresi (sn) | {_fmt('time_per_10min_sec')} |",
        f"| **Hız** | LLM Yanıt Süresi (sn) | {_fmt('llm_time_sec')} |",
        f"| **ASR (Referanslı)** | Altyazıya Göre WER | {_fmt('caption_wer', pct=True)} |",
        f"| **ASR (Referanslı)** | Altyazıya Göre ROUGE-L | {_fmt('caption_rouge_l')} |",
        f"| **ASR (Referanssız)** | Ortalama Segment Log-Prob | {_fmt('avg_logprob')} |",
        f"| **ASR (Referanssız)** | Düşük Güvenli Segment Oranı | {_fmt('low_conf_ratio', pct=True)} |",
        f"| **ASR (Referanssız)** | Tekrar / Döngü Oranı | {_fmt('repetition_ratio', pct=True)} |",
        f"| **Ders Notu** | Bölüm Bütünlüğü (6 Bölüm) | {_fmt('section_completeness', pct=True)} |",
        f"| **Ders Notu** | Terim Dayalılık Oranı (Grounding) | {_fmt('grounding_rate', pct=True)} |",
        f"| **Ders Notu** | Özet ROUGE-L (Transkripte Göre) | {_fmt('summary_rouge_l')} |",
        f"| **Ders Notu** | Sıkıştırma Oranı (Not / Transkript) | {_fmt('compression_ratio')} |",
    ]

    if "source_link_rate" in m:
        lines.append(f"| **Görevler** | Kaynak Cümle Bağlantı Oranı | {_fmt('source_link_rate', pct=True)} |")

    ok_df = df[df["status"].isin(["ok", "asr_only"])].copy()
    if not ok_df.empty:
        lines.extend(["", "## 🔎 Dikkat Çeken Videolar (Uç Değerler)", ""])
        if "low_conf_ratio" in ok_df:
            worst_lc = ok_df.sort_values("low_conf_ratio", ascending=False).head(5)
            lines.append("**En Yüksek Düşük-Güvenli Segment Oranına Sahip 5 Video:**")
            for _, r in worst_lc.iterrows():
                lines.append(f"- `{r['video_id']}` ({r['title'][:55]}): low_conf={r['low_conf_ratio']*100:.1f}%, rep={r.get('repetition_ratio', 0)*100:.1f}%")
            lines.append("")
        if "grounding_rate" in ok_df and ok_df["grounding_rate"].notna().any():
            worst_gr = ok_df.dropna(subset=["grounding_rate"]).sort_values("grounding_rate", ascending=True).head(5)
            lines.append("**En Düşük Terim Dayalılık (Grounding) Oranına Sahip 5 Video:**")
            for _, r in worst_gr.iterrows():
                lines.append(f"- `{r['video_id']}` ({r['title'][:55]}): grounding={r['grounding_rate']*100:.1f}%, completeness={r.get('section_completeness', 0)*100:.0f}%")
            lines.append("")

    err_df = df[~df["status"].isin(["ok", "asr_only"])]
    if not err_df.empty:
        lines.extend(["## ❌ Hata Alan Videolar", ""])
        for _, r in err_df.iterrows():
            lines.append(f"- `{r['video_id']}` ({r.get('title', '')[:50]}): {r.get('error', '')}")

    if manual_summary:
        lines.extend([
            "",
            "## 🧑‍🏫 Elle Test (Manuel Değerlendirme) Sonuçları",
            "",
            f"- **İncelenen Video Sayısı:** {manual_summary['reviewed_count']}",
            f"- **Ortalama Transkript Puanı (1–5):** {manual_summary['mean_transcript_score']}",
            f"- **Ortalama Ders Notu Puanı (1–5):** {manual_summary['mean_notes_score']}",
            f"- **Halüsinasyon Görülen Oran:** %{manual_summary['hallucination_rate']*100:.1f}" if manual_summary["hallucination_rate"] is not None else "- **Halüsinasyon Görülen Oran:** -",
        ])
        if manual_summary.get("correlations"):
            lines.extend(["", "**Otomatik Metrikler ile Elle Puanların Korelasyonu (Pearson):**"])
            for k, v in manual_summary["correlations"].items():
                lines.append(f"- `{k}`: {v}")
    else:
        lines.extend([
            "",
            "## 📝 Elle Test Adımı",
            f"1. `{out_dir / 'manual_eval.csv'}` dosyasını açın (`sample_for_review == EVET` işaretli videolar önceliklidir).",
            "2. `human_transcript_score_1_5`, `human_notes_score_1_5`, `human_hallucination_0_1` (0=yok, 1=var), `human_term_errors`, `human_notes` sütunlarını doldurun.",
            f"3. Birleştirilmiş final rapor için çalıştırın:\n   `python src/playlist_eval.py finalize \"{out_dir}\"`",
        ])

    report_path = out_dir / ("FINAL_REPORT.md" if manual_summary else "REPORT.md")
    report_path.write_text("\n".join(lines), encoding="utf-8")
    return report_path


def run_playlist(args) -> None:
    playlist_id = _playlist_id_from_url(args.playlist_url)
    out_dir = Path(args.output_dir) if args.output_dir else (ROOT_DIR / "results" / f"playlist_{playlist_id}")
    outputs_dir = out_dir / "outputs"
    audio_dir = out_dir / "audio_cache"
    transcripts_dir = out_dir / "transcripts"
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs_dir.mkdir(parents=True, exist_ok=True)
    transcripts_dir.mkdir(parents=True, exist_ok=True)

    manifest_path = out_dir / "manifest.csv"
    run_meta_path = out_dir / "run_meta.json"

    print(f"\n📋 Playlist taranıyor: {args.playlist_url}")
    try:
        playlist_title, videos = fetch_playlist_videos(args.playlist_url, max_videos=args.limit)
        print(f"   ✅ Playlist: {playlist_title} | Bulunan Video: {len(videos)}")
        if args.max_duration_min > 0:
            before = len(videos)
            videos = [v for v in videos if v["duration_sec"] <= args.max_duration_min * 60 or v["duration_sec"] == 0]
            print(f"   ⏱️ Süre filtresi (<= {args.max_duration_min} dk): {before} -> {len(videos)} video")
        pd.DataFrame(videos).to_csv(manifest_path, index=False, encoding="utf-8-sig")
    except Exception as e:
        if not args.fresh and manifest_path.exists():
            logger.warning(f"Playlist taraması başarısız ({e}); mevcut manifest.csv kullanılıyor...")
            videos = pd.read_csv(manifest_path).to_dict(orient="records")
            if args.limit:
                videos = videos[:args.limit]
            meta_prev = json.loads(run_meta_path.read_text(encoding="utf-8")) if run_meta_path.exists() else {}
            playlist_title = meta_prev.get("playlist_title", playlist_id)
            print(f"   🔄 Önbellekten Playlist: {playlist_title} | Video: {len(videos)}")
        else:
            raise

    jsonl_path = out_dir / "records.jsonl"
    if args.fresh and jsonl_path.exists():
        jsonl_path.unlink()

    existing = _load_existing_records(jsonl_path)
    done_statuses = {"ok", "asr_only"} if args.asr_only else {"ok"}
    if existing:
        done_ok = sum(1 for r in existing.values() if r.get("status") in done_statuses)
        print(f"   🔄 Checkpoint bulundu: {done_ok} tamamlanmış video atlanacak.")

    # Whisper modelini döngüden önce 1 kez yükle
    print(f"\n🎧 Whisper modeli hazırlanıyor (model={args.whisper_model}, device={args.device})...")
    _, dev_used, ctype_used = get_whisper_model(model_size=args.whisper_model, device=args.device)
    print(f"   ✅ Model hazır: {args.whisper_model} ({dev_used.upper()} / {ctype_used})\n")

    meta_info = {
        "playlist_url": args.playlist_url,
        "playlist_title": playlist_title,
        "whisper_model": args.whisper_model,
        "device": dev_used,
        "limit": args.limit,
    }
    (out_dir / "run_meta.json").write_text(json.dumps(meta_info, ensure_ascii=False, indent=2), encoding="utf-8")

    for pos, v in enumerate(videos, start=1):
        vid = v["id"]
        if not vid or (existing.get(vid, {}).get("status") in done_statuses):
            print(f"[{pos}/{len(videos)}] ⏭️ Atlandı (tamamlanmış): {vid} - {v['title'][:50]}")
            continue

        print(f"\n[{pos}/{len(videos)}] ▶️ İşleniyor: {vid} | {v['title']}")
        t_video_start = time.time()
        record: dict = {
            "index": v["index"],
            "video_id": vid,
            "title": v["title"],
            "url": v["url"],
            "status": "error",
        }

        try:
            # 1 & 2 & 3. Transkript önbelleği varsa doğrudan oku, yoksa indir + Whisper çalıştır
            tx_cache_file = transcripts_dir / f"{vid}.json"

            if tx_cache_file.exists() and not args.fresh:
                tx_data = json.loads(tx_cache_file.read_text(encoding="utf-8"))
                title = tx_data.get("title") or v["title"]
                dur_sec = float(tx_data.get("duration_sec") or v.get("duration_sec") or 0)
                asr_lang = tx_data["language"]
                asr_lang_prob = float(tx_data.get("language_probability", 0.0))
                asr_dev = tx_data.get("device_used", dev_used)
                asr_segments = tx_data["segments"]
                asr_full_text = tx_data["full_transcript_text"]
                asr_time_sec = float(tx_data.get("asr_time_sec", 0.0))
                record["title"] = title
                record["download_time_sec"] = float(tx_data.get("download_time_sec", 0.0))
                audio_path = str(audio_dir / f"{vid}.mp3")
                logger.info(f"[Cache] Transkript önbellekten yüklendi: {vid}")
            else:
                t_dl = time.time()
                _, dl_title, dur_min, audio_path = download_audio(
                    v["url"],
                    output_dir=audio_dir,
                    cookies_from_browser=args.cookies_from_browser,
                    cookies_file=args.cookies,
                )
                dl_time = round(time.time() - t_dl, 2)
                title = dl_title if dl_title and dl_title != vid else v["title"]
                record["title"] = title
                record["download_time_sec"] = dl_time

                asr_res = transcribe_audio_detailed(
                    audio_path=audio_path,
                    model_size=args.whisper_model,
                    device=dev_used,
                    vad_filter=True,
                    video_id=vid,
                    title=title,
                )
                if asr_res.device_used != dev_used:
                    dev_used = asr_res.device_used
                dur_sec = asr_res.duration_sec or float(v.get("duration_sec") or 0)
                asr_lang = asr_res.language
                asr_lang_prob = asr_res.language_probability
                asr_dev = asr_res.device_used
                asr_segments = asr_res.segments
                asr_full_text = asr_res.full_transcript_text
                asr_time_sec = asr_res.asr_time_sec

                tx_cache_file.write_text(json.dumps({
                    "video_id": vid,
                    "title": title,
                    "duration_sec": dur_sec,
                    "download_time_sec": dl_time,
                    "language": asr_lang,
                    "language_probability": asr_lang_prob,
                    "device_used": asr_dev,
                    "asr_time_sec": asr_time_sec,
                    "segments": asr_segments,
                    "full_transcript_text": asr_full_text,
                }, ensure_ascii=False), encoding="utf-8")

            record["duration_sec"] = round(dur_sec, 1)
            record["duration_min"] = round(dur_sec / 60.0, 2)
            record["language"] = asr_lang
            record["language_probability"] = round(asr_lang_prob, 4)
            record["device_used"] = asr_dev

            asr_metrics = ev.asr_quality_metrics(asr_segments, dur_sec, asr_time_sec)
            record.update(asr_metrics)

            pref_langs = tuple(dict.fromkeys([asr_lang, "tr", "en"]))
            caption_info = None if args.no_captions else fetch_youtube_subtitles(
                v["url"],
                preferred_langs=pref_langs,
                cookies_from_browser=args.cookies_from_browser,
                cookies_file=args.cookies,
            )

            if caption_info:
                cap_metrics = ev.caption_comparison_metrics(caption_info["text"], asr_full_text)
                record["caption_lang"] = caption_info["lang"]
                record["caption_is_auto"] = caption_info["is_auto"]
                record.update(cap_metrics)
            else:
                record["caption_lang"] = None
                record["caption_wer"] = None
                record["caption_rouge_l"] = None

            # 4. Gemini Ders Notu Üretimi (opsiyonel --asr-only)
            if args.asr_only:
                notes_text = "_(--asr-only modu: LLM özetleme atlandı)_"
                llm_meta = {"model_used": "none", "llm_time_sec": 0.0, "chunk_count": 0, "attempts": 0}
                record.update(llm_meta)
            else:
                notes_text, llm_meta = generate_study_notes_with_meta(
                    transcript_text=asr_full_text,
                    video_title=title,
                    model_name=args.gemini_model,
                )
                record.update(llm_meta)
                notes_metrics = ev.notes_quality_metrics(asr_full_text, notes_text)
                record.update(notes_metrics)

            # 5. Opsiyonel Görev Çıkarımı
            tasks_section = ""
            if args.with_tasks:
                clean_tx = ev.strip_timestamps(asr_full_text)
                try:
                    tasks = llm_tasks(clean_tx, date.today(), [])
                except Exception:
                    tasks = rule_tasks(clean_tx, date.today(), [])
                record["task_count"] = len(tasks)
                record["source_link_rate"] = round(ev.source_link_rate(tasks), 4)
                tasks_section = "\n\n---\n\n# ✅ BÖLÜM 3: ÇIKARILAN GÖREVLER\n\n```json\n" + json.dumps(tasks, ensure_ascii=False, indent=2) + "\n```\n"

            # 6. Çıktı .md dosyasını kaydet
            out_name = f"{pos:02d}_{vid}_{_safe_filename(title)}.md"
            out_file = outputs_dir / out_name
            doc = f"""# 📚 {title}

> **Video ID:** {vid} | **URL:** {v['url']} | **Süre:** {record['duration_min']} dk

---

# 🎙️ BÖLÜM 1: VİDEONUN BİREBİR TAM TRANSKRİPTİ (Whisper AI)
> **Kaynak Dil:** {asr_lang.upper()} ({asr_lang_prob:.2f}) | **Toplam Segment:** {len(asr_segments)} | **Model:** Faster-Whisper ({args.whisper_model}/{asr_dev})

{asr_full_text}

---

# 🎓 BÖLÜM 2: YAPAY ZEKA DERS NOTLARI VE ANALİZ (Google Gemini - {llm_meta['model_used']})

{notes_text}{tasks_section}
"""
            out_file.write_text(doc, encoding="utf-8")
            try:
                record["output_file"] = str(out_file.relative_to(ROOT_DIR))
            except ValueError:
                record["output_file"] = str(out_file)
            record["total_time_sec"] = round(time.time() - t_video_start, 2)
            record["status"] = "asr_only" if args.asr_only else "ok"

            if not args.keep_audio:
                Path(audio_path).unlink(missing_ok=True)

            print(
                f"   ✅ Tamamlandı ({record['total_time_sec']}s) | Dil={asr_lang} | "
                f"RTF={record.get('rtf')} | WER(cc)={record.get('caption_wer')} | Grounding={record.get('grounding_rate')}"
            )
        except Exception as e:
            clean_err = re.sub(r"\x1b\[[0-9;]*m", "", str(e)).strip()
            record["error"] = clean_err
            record["total_time_sec"] = round(time.time() - t_video_start, 2)
            logger.error(f"   ❌ Hata ({vid}): {clean_err}")

        existing[vid] = record
        _append_record(jsonl_path, record)
        if args.sleep_sec > 0 and pos < len(videos):
            time.sleep(args.sleep_sec)

    # Sonuçları derle (her video ID için son kaydı kullan)
    final_records = list(_load_existing_records(jsonl_path).values())
    df = pd.DataFrame(final_records)
    if "index" in df.columns:
        df = df.sort_values("index").reset_index(drop=True)

    metrics_csv = out_dir / "metrics_table.csv"
    df.to_csv(metrics_csv, index=False, encoding="utf-8-sig")

    summary = _compute_summary(df)
    (out_dir / "summary_metrics.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    # Elle değerlendirme şablonu (manual_eval.csv)
    sample_ids = _build_stratified_sample_ids(df, args.sample_size)
    manual_cols = [
        "index", "video_id", "title", "duration_min", "language", "status",
        "output_file", "caption_wer", "low_conf_ratio", "repetition_ratio",
        "grounding_rate", "section_completeness",
    ]
    manual_df = df[[c for c in manual_cols if c in df.columns]].copy()
    manual_df["sample_for_review"] = manual_df["video_id"].apply(lambda x: "EVET" if x in sample_ids else "")
    manual_df["human_transcript_score_1_5"] = ""
    manual_df["human_notes_score_1_5"] = ""
    manual_df["human_hallucination_0_1"] = ""
    manual_df["human_term_errors"] = ""
    manual_df["human_notes"] = ""
    manual_csv = out_dir / "manual_eval.csv"
    manual_df.to_csv(manual_csv, index=False, encoding="utf-8-sig")

    report_path = _write_report(out_dir, playlist_title, args.playlist_url, df, summary)
    print("\n" + "=" * 70)
    print(f"  🎉 PLAYLIST TESTİ TAMAMLANDI: {summary['succeeded']}/{summary['total_videos']} başarılı")
    print(f"  📊 Metrik Tablosu : {metrics_csv}")
    print(f"  📝 Manuel Şablon  : {manual_csv} ({len(sample_ids)} video öncelikli işaretlendi)")
    print(f"  📄 Özet Rapor     : {report_path}")
    print("=" * 70 + "\n")


def finalize_manual_eval(args) -> None:
    out_dir = Path(args.playlist_dir)
    manual_csv = out_dir / "manual_eval.csv"
    metrics_csv = out_dir / "metrics_table.csv"
    meta_path = out_dir / "run_meta.json"

    if not manual_csv.exists() or not metrics_csv.exists():
        raise FileNotFoundError(f"{out_dir} içinde manual_eval.csv veya metrics_table.csv bulunamadı.")

    m_df = pd.read_csv(manual_csv)
    a_df = pd.read_csv(metrics_csv)
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}

    t_scores = pd.to_numeric(m_df["human_transcript_score_1_5"], errors="coerce")
    n_scores = pd.to_numeric(m_df["human_notes_score_1_5"], errors="coerce")
    h_flags = pd.to_numeric(m_df["human_hallucination_0_1"], errors="coerce")

    reviewed_mask = t_scores.notna() | n_scores.notna() | h_flags.notna()
    reviewed_count = int(reviewed_mask.sum())

    if reviewed_count == 0:
        print("⚠️ manual_eval.csv içinde henüz doldurulmuş elle puan bulunamadı.")
        return

    merged = a_df.merge(
        m_df[["video_id", "human_transcript_score_1_5", "human_notes_score_1_5", "human_hallucination_0_1"]],
        on="video_id",
        how="left",
    )
    for col in ("human_transcript_score_1_5", "human_notes_score_1_5", "human_hallucination_0_1"):
        merged[col] = pd.to_numeric(merged[col], errors="coerce")

    correlations = {}
    pairs = [
        ("human_transcript_score_1_5 vs caption_wer", "human_transcript_score_1_5", "caption_wer"),
        ("human_transcript_score_1_5 vs low_conf_ratio", "human_transcript_score_1_5", "low_conf_ratio"),
        ("human_notes_score_1_5 vs grounding_rate", "human_notes_score_1_5", "grounding_rate"),
        ("human_notes_score_1_5 vs summary_rouge_l", "human_notes_score_1_5", "summary_rouge_l"),
    ]
    for label, c1, c2 in pairs:
        if c1 in merged and c2 in merged:
            sub = merged[[c1, c2]].dropna()
            if len(sub) >= 3 and sub[c1].nunique() > 1 and sub[c2].nunique() > 1:
                correlations[label] = round(float(sub[c1].corr(sub[c2])), 4)

    manual_summary = {
        "reviewed_count": reviewed_count,
        "mean_transcript_score": round(float(t_scores.dropna().mean()), 2) if t_scores.notna().any() else None,
        "mean_notes_score": round(float(n_scores.dropna().mean()), 2) if n_scores.notna().any() else None,
        "hallucination_rate": round(float(h_flags.dropna().mean()), 4) if h_flags.notna().any() else None,
        "correlations": correlations,
    }

    summary = _compute_summary(a_df)
    summary["manual_evaluation"] = manual_summary
    (out_dir / "summary_metrics.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    report_path = _write_report(
        out_dir=out_dir,
        playlist_title=meta.get("playlist_title", out_dir.name),
        playlist_url=meta.get("playlist_url", ""),
        df=a_df,
        summary=summary,
        manual_summary=manual_summary,
    )
    print(f"\n✅ Final rapor oluşturuldu: {report_path}")
    print(json.dumps(manual_summary, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Playlist Toplu Çalıştırma ve Çift Yönlü (Metrik + Elle) Test Aracı")
    sub = parser.add_subparsers(dest="command", required=True)

    p_run = sub.add_parser("run", help="YouTube playlist üzerinde toplu transkript + ders notu + metrik testi çalıştır")
    p_run.add_argument("playlist_url", help="YouTube playlist URL'si")
    p_run.add_argument("--limit", type=int, default=50, help="Maksimum video sayısı (varsayılan: 50)")
    p_run.add_argument("--whisper-model", default=os.getenv("WHISPER_MODEL", "base"), help="Whisper model boyutu (varsayılan: base)")
    p_run.add_argument("--device", default="auto", choices=["auto", "cuda", "cpu"], help="ASR cihazı (varsayılan: auto)")
    p_run.add_argument("--gemini-model", default=None, help="Gemini model adı (varsayılan: .env)")
    p_run.add_argument("--max-duration-min", type=int, default=0, help="Bu dakikadan uzun videoları atla (0=sınırsız)")
    p_run.add_argument("--sample-size", type=int, default=15, help="Elle test için öncelikli işaretlenecek örnek sayısı")
    p_run.add_argument("--output-dir", default=None, help="Özel çıktı klasörü")
    p_run.add_argument("--keep-audio", action="store_true", help="İndirilen MP3 dosyalarını sakla")
    p_run.add_argument("--no-captions", action="store_true", help="YouTube altyazı karşılaştırmasını devre dışı bırak")
    p_run.add_argument("--with-tasks", action="store_true", help="Görev/aksiyon maddesi çıkarımını da çalıştır")
    p_run.add_argument("--asr-only", action="store_true", help="Sadece ses indirme + Whisper ASR + ASR metriklerini çalıştır (LLM atla)")
    p_run.add_argument("--cookies-from-browser", default=None, help="Tarayıcı çerezleri (örn: chrome, edge, firefox)")
    p_run.add_argument("--cookies", default=None, help="Netscape cookies.txt dosya yolu")
    p_run.add_argument("--sleep-sec", type=float, default=1.0, help="Videolar arası bekleme süresi sn (varsayılan: 1.0)")
    p_run.add_argument("--fresh", action="store_true", help="Önceki checkpoint kayıtlarını temizleyip baştan başlat")

    p_fin = sub.add_parser("finalize", help="Elle doldurulan manual_eval.csv puanlarını metriklerle birleştir")
    p_fin.add_argument("playlist_dir", help="Playlist sonuç klasörü (örn: results/playlist_PL...)")

    args = parser.parse_args()
    if args.command == "run":
        run_playlist(args)
    elif args.command == "finalize":
        finalize_manual_eval(args)


if __name__ == "__main__":
    main()
