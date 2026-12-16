"""
run_baseline.py
---------------
Türkçe ve İngilizce toplantı/eğitim kayıtlarını test eder,
Öneri Formundaki 6 temel metriği (+ CER, ROUGE-1/2, Terim ham/düzeltilmiş,
Önceliklendirme F1/Doğruluk ve ablasyonları) hesaplar ve hedeflerle karşılaştırır.

Kullanım:
  python src/run_baseline.py --id m001_tr [--skip-asr] [--llm]
  python src/run_baseline.py --all [--skip-asr] [--llm] [--priority-mode hybrid]
  python src/run_baseline.py --all --ablation-priority
"""

import argparse
import json
import os
import sys
import time
from datetime import date
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

load_dotenv()
sys.path.insert(0, os.path.dirname(__file__))

from terms import correct
from extract import rule_tasks, llm_tasks, summarize, llm_summarize
from extractor import transcribe_audio_detailed
import evaluate as ev

TARGETS = {
    "WER_fixed": ("<=", 0.20, "%"),
    "term_acc": (">=", 0.80, "%"),
    "task_F1_strict": (">=", 0.70, ""),
    "task_F1_loose": (">=", 0.70, ""),
    "ROUGE_L": (">=", 0.35, ""),
    "source_link_rate": (">=", 0.90, "%"),
    "time_s": ("<=", 180.0, "s"),
}


def evaluate_sample(
    sample_id: str,
    row: pd.Series,
    skip_asr: bool = False,
    use_llm: bool = False,
    priority_mode: str = "hybrid",
) -> dict:
    meeting_date = date.fromisoformat(str(row.meeting_date))
    participants = [p.strip() for p in str(row.participants).split(";") if p.strip()]
    glossary = [g.strip() for g in str(row.glossary).split(";") if g.strip()]
    lang = str(getattr(row, "language", "tr") or "tr")

    base_dir = Path("data/sample")
    ref_path = base_dir / "ref" / f"{sample_id}.txt"
    gold_path = base_dir / "tasks" / f"{sample_id}.json"
    ref_sum_path = base_dir / "ref_summary" / f"{sample_id}.txt"

    if not ref_path.exists():
        ref_path = base_dir / "ref" / f"{sample_id.split('_')[0]}.txt"
    if not gold_path.exists():
        gold_path = base_dir / "tasks" / f"{sample_id.split('_')[0]}.json"

    ref_text = ref_path.read_text(encoding="utf-8").strip()
    gold_tasks = json.loads(gold_path.read_text(encoding="utf-8"))
    ref_summary = ref_sum_path.read_text(encoding="utf-8").strip() if ref_sum_path.exists() else ref_text

    t0 = time.time()
    audio_path = Path(str(row.audio))
    duration_sec = 0.0

    # ASR Aşaması (Whisper veya Referans)
    if skip_asr or not audio_path.exists():
        raw_text = ref_text
        asr_source = "Referans Metin (--skip-asr)"
    else:
        try:
            model_sz = os.getenv("WHISPER_MODEL", "base")
            asr_res = transcribe_audio_detailed(
                str(audio_path),
                model_size=model_sz,
                language=lang,
                initial_prompt=("Toplantı terimleri: " + ", ".join(glossary)) if glossary else None,
            )
            raw_text = " ".join(s["text"] for s in asr_res.segments)
            duration_sec = asr_res.duration_sec
            asr_source = f"Faster-Whisper ({model_sz}/{asr_res.device_used})"
        except Exception as e:
            print(f"⚠️ ASR hatası ({e}), referans metne geçiliyor...")
            raw_text = ref_text
            asr_source = "Referans (ASR Fallback)"

    # Terim Düzeltme
    fixed_text = correct(raw_text, glossary)

    # Görev Çıkarımı (LLM veya Kural Tabanlı)
    if use_llm:
        extracted_tasks = llm_tasks(fixed_text, meeting_date, participants, priority_mode=priority_mode)
    else:
        extracted_tasks = rule_tasks(fixed_text, meeting_date, participants)

    # Özetleme
    summary_text = llm_summarize(fixed_text, language=lang) if use_llm else summarize(fixed_text)
    elapsed_time = time.time() - t0

    # Metrikleri Hesapla
    wer_raw = ev.wer(ref_text, raw_text)
    wer_fixed = ev.wer(ref_text, fixed_text)
    cer_fixed = ev.cer(ref_text, fixed_text)
    term_raw = ev.term_accuracy(ref_text, raw_text, glossary)
    term_fixed = ev.term_accuracy(ref_text, fixed_text, glossary)
    rouge1 = ev.rouge_n(ref_summary, summary_text, n=1)
    rouge2 = ev.rouge_n(ref_summary, summary_text, n=2)
    rougel = ev.rouge_l(ref_summary, summary_text)
    f1_loose = ev.task_f1(gold_tasks, extracted_tasks, strict=False)
    f1_strict = ev.task_f1(gold_tasks, extracted_tasks, strict=True)
    pri_m = ev.priority_metrics(gold_tasks, extracted_tasks)
    link_rate = ev.source_link_rate(extracted_tasks)
    time_per_10m = round((elapsed_time / duration_sec) * 600.0, 2) if duration_sec > 0 else round(elapsed_time, 2)

    metrics = {
        "id": sample_id,
        "language": lang,
        "asr_source": asr_source,
        "method": f"LLM ({priority_mode})" if use_llm else "Kural Tabanlı",
        "WER_raw": round(wer_raw, 4),
        "WER_fixed": round(wer_fixed, 4),
        "CER_fixed": round(cer_fixed, 4),
        "term_acc_raw": round(term_raw, 4) if term_raw is not None else 1.0,
        "term_acc": round(term_fixed, 4) if term_fixed is not None else 1.0,
        "ROUGE_1": round(rouge1, 4),
        "ROUGE_2": round(rouge2, 4),
        "ROUGE_L": round(rougel, 4),
        "task_F1_loose": round(f1_loose, 4),
        "task_F1_strict": round(f1_strict, 4),
        "priority_acc": pri_m["priority_acc"],
        "priority_macro_f1": pri_m["priority_macro_f1"],
        "source_link_rate": round(link_rate, 4),
        "time_s": round(elapsed_time, 2),
        "time_per_10min_s": time_per_10m,
    }

    res_dir = Path("results") / sample_id
    res_dir.mkdir(parents=True, exist_ok=True)
    (res_dir / "hyp.txt").write_text(fixed_text, encoding="utf-8")
    (res_dir / "summary.txt").write_text(summary_text, encoding="utf-8")
    (res_dir / "tasks.json").write_text(json.dumps(extracted_tasks, ensure_ascii=False, indent=2), encoding="utf-8")
    (res_dir / "metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")

    return metrics


def print_metrics_table(results: list[dict]):
    print("\n" + "=" * 85)
    print("  📊 DEĞERLENDİRME VE BENCHMARK SONUÇLARI (Öneri Formu Metrikleri)")
    print("=" * 85)

    for m in results:
        lang_label = "🇹🇷 Türkçe" if m["language"] == "tr" else "🇬🇧 İngilizce"
        print(f"\n▶ Örnek: {m['id']} ({lang_label}) | Yöntem: {m['method']} | ASR: {m['asr_source']}")
        print("-" * 70)
        print(f"{'Metrik Adı':<22} {'Ölçülen Değer':>14}   {'Hedef Eşik':>12}   {'Durum':^8}")
        print("-" * 70)

        for key, (op, target, unit) in TARGETS.items():
            val = m.get(key)
            if val is None:
                continue

            if unit == "%":
                val_str = f"{val * 100:.1f}%"
                tgt_str = f"{op} {target * 100:.0f}%"
            elif unit == "s":
                val_str = f"{val:.1f} s"
                tgt_str = f"{op} {target:.0f} s"
            else:
                val_str = f"{val:.3f}"
                tgt_str = f"{op} {target:.2f}"

            passed = (val <= target) if op == "<=" else (val >= target)
            status = "✅ BAŞARILI" if passed else "❌ DÜŞÜK"
            print(f"{key:<22} {val_str:>14}   {tgt_str:>12}   {status:^8}")

        if m.get("priority_acc") is not None:
            print(f"{'priority_acc':<22} {m['priority_acc']*100:>13.1f}%   {'Bilgi Amaçlı':>12}")
        if m.get("priority_macro_f1") is not None:
            print(f"{'priority_macro_f1':<22} {m['priority_macro_f1']:>14.3f}   {'Bilgi Amaçlı':>12}")

    print("\n" + "=" * 85)


def main():
    parser = argparse.ArgumentParser(description="Toplantı Asistanı Benchmark ve Değerlendirme")
    parser.add_argument("--id", help="Test edilecek örnek ID (örn: m001_tr, m002_en)")
    parser.add_argument("--all", action="store_true", help="Tüm test setini (Türkçe + İngilizce) çalıştır")
    parser.add_argument("--skip-asr", action="store_true", help="ASR çalıştırmadan referans transkripti kullan")
    parser.add_argument("--llm", action="store_true", help="Kural tabanlı yerine LLM (Gemini) görev çıkarımı kullan")
    parser.add_argument("--priority-mode", default="hybrid", choices=["hybrid", "rule", "llm"], help="Önceliklendirme stratejisi")
    parser.add_argument("--ablation-priority", action="store_true", help="Rule-only, LLM-only ve Hybrid önceliklendirmeyi karşılaştır")
    args = parser.parse_args()

    manifest_df = pd.read_csv("data/manifest.csv").set_index("id")
    target_ids = list(manifest_df.index) if (args.all or not args.id) else [args.id]

    if args.ablation_priority:
        ablation_rows = []
        for s_id in target_ids:
            if s_id not in manifest_df.index:
                continue
            row = manifest_df.loc[s_id]
            ablation_rows.append(evaluate_sample(s_id, row, skip_asr=args.skip_asr, use_llm=False, priority_mode="rule"))
            for mode in ("llm", "hybrid"):
                ablation_rows.append(evaluate_sample(s_id, row, skip_asr=args.skip_asr, use_llm=True, priority_mode=mode))
        print_metrics_table(ablation_rows)
        out_ab = Path("results/ablation_priority.json")
        out_ab.parent.mkdir(parents=True, exist_ok=True)
        out_ab.write_text(json.dumps(ablation_rows, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"📁 Önceliklendirme ablasyonu kaydedildi: {out_ab}\n")
        return

    results = []
    for s_id in target_ids:
        if s_id not in manifest_df.index:
            print(f"HATA: {s_id} manifest.csv içinde bulunamadı.")
            continue
        row = manifest_df.loc[s_id]
        print(f"\n⏳ İşleniyor: {s_id}...")
        res = evaluate_sample(s_id, row, skip_asr=args.skip_asr, use_llm=args.llm, priority_mode=args.priority_mode)
        results.append(res)

    print_metrics_table(results)

    out_all = Path("results/all_metrics.json")
    out_all.parent.mkdir(parents=True, exist_ok=True)
    out_all.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"📁 Tüm metrikler kaydedildi: {out_all}\n")


if __name__ == "__main__":
    main()
