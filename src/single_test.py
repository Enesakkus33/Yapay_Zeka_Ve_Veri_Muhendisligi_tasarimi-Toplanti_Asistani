"""
single_test.py
--------------
Tek bir videoyu genel hata çözücüyle (src/fixer.py) uçtan uca işler ve transkript düzeltmesini ölçer.
Aynı transkriptin üç hali insan altyazısına karşı karşılaştırılır: ham, kural tabanlı (src/terms.py), genel çözücü.

Kullanım: python src/single_test.py <VIDEO_URL> --output-dir results/genel_test
"""

import argparse
import json
import logging
import sys
import time
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
load_dotenv(ROOT_DIR / ".env")
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

import src.evaluate as ev
from src import summarizer
from src.extractor import DEFAULT_WHISPER_MODEL, download_audio, extract_video_id, fetch_description, fetch_video_captions_cached, transcribe_audio_detailed
from src.fixer import fix_transcript
from src.playlist_eval import _load_glossary
from src.slides import download_video, frames_of_items, read_slides, slides_to_text
from src.terms import correct

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")


def _cached(path: Path, make):
    """Pahalı ara sonuçları (ASR, slayt) saklar; düzeltme adımları her seferinde yeniden çalışır."""
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(make(), ensure_ascii=False, indent=1), encoding="utf-8")
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--output-dir", type=Path, default=ROOT_DIR / "results" / "genel_test")
    ap.add_argument("--glossary", default="", help="Yalnızca kural tabanlı karşılaştırma için terimler (; ile)")
    args = ap.parse_args()
    summarizer.PIN_MODEL = True
    vid, cache = extract_video_id(args.url), args.output_dir / "cache"
    cache.mkdir(parents=True, exist_ok=True)

    def asr():
        _, title, _, audio = download_audio(args.url, output_dir=cache)
        res = transcribe_audio_detailed(audio, model_size=DEFAULT_WHISPER_MODEL, hotwords=title)
        return {"title": title, "description": fetch_description(args.url),
                "transcript": res.full_transcript_text, "language": res.language, "asr_time_sec": res.asr_time_sec, "device": res.device_used}

    def slides():
        items, meta = read_slides(download_video(args.url, cache), base["title"])
        return {"ogeler": items, "meta": meta}

    base = _cached(args.output_dir / f"{vid}_asr.json", asr)
    items, frames, slides_status = [], [], "ok"
    try:
        items = _cached(args.output_dir / f"{vid}_slayt.json", slides)["ogeler"]
        frames = frames_of_items(download_video(args.url, cache), items) if items else []
    except Exception as e:
        slides_status = "hata"
        logging.warning(f"Ekran içeriği okunamadı, yalnızca konuşma kullanılacak: {e}")
    slides_text = slides_to_text(items)
    raw, title = base["transcript"], base["title"]
    glossary = _load_glossary(args.glossary)

    t0 = time.time()
    fixed, tr_meta = fix_transcript(raw, title, base["description"], slides_text, audio_path=str(cache / f"{vid}.mp3"), language=base["language"])
    notes, meta = summarizer.generate_study_notes_with_meta(fixed, title, slides_text=slides_text, general_fixer=True, frames=frames)
    llm_sec = round(time.time() - t0, 1)

    lang = base["language"]
    cap = fetch_video_captions_cached(args.url, cache_dir=args.output_dir / "captions", preferred_langs=(lang,))
    versions = {"ham": raw, "kural": "\n".join(correct(line, glossary) for line in raw.splitlines()), "genel": fixed}
    report = {
        "video_id": vid, "title": title, "language": lang, "llm_sec": llm_sec, "model": meta["model_used"], "slides_status": slides_status,
        "caption_is_auto": cap["is_auto"] if cap else None,
        "wer": {k: round(ev.wer(ev.strip_timestamps(cap["text"]), ev.strip_timestamps(v)), 4) for k, v in versions.items()} if cap else None,
        "transcript_fixes": tr_meta["fixes"], "notes_status": meta["verify_status"], "note_fixes": meta["verify_fixes"],
        "notes_metrics": ev.notes_quality_metrics(fixed, notes, transcript_lang=lang),
    }
    (args.output_dir / f"{vid}_rapor.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    (args.output_dir / f"{vid}_transkript.txt").write_text(fixed, encoding="utf-8")
    (args.output_dir / f"{vid}_not.md").write_text(f"# {title}\n\n{notes}\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "notes_metrics"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
