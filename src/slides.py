"""
slides.py
---------
Konuşmada sözle okunmayan ekran içeriğini (formül, kod, tablo) çıkarır:
1. Video düşük çözünürlükte indirilir ve her zaman diliminden en dolu kare seçilir.
2. Kareler Gemini'ye gönderilir; yalnızca okunabilen içerik zaman damgasıyla metne dökülür.
"""

import logging
import subprocess
import tempfile
from pathlib import Path
from typing import Literal

import numpy as np
from google.genai import types
from pydantic import BaseModel

logger = logging.getLogger(__name__)

SAMPLE_EVERY_SEC = 3
WINDOW_SEC = 15
MAX_FRAMES = 60
_W, _H = 160, 90  # Kare karşılaştırması için küçük gri görüntü

SLIDE_PROMPT = """Sana bir ders videosundan zaman damgalı kareler veriliyor. Ekranda görünen formül, kod, tablo, sayısal sonuç, karar ağacı ve karşılaştırma listelerini metne dök.
- Yalnızca karede gerçekten okunan içeriği yaz. Okunmayan kısmı tahmin etme, eksik satırı tamamlama, hesap yapma.
- Kodu satır satır, büyük/küçük harfiyle aynen yaz. Formülü LaTeX olarak yaz; kesrin payında veya paydasında ayrıca bölme varsa parantezleri koru. Tabloyu satırlar halinde yaz.
- Aynı içerik karelerde adım adım tamamlanıyorsa yalnızca en tam halini bir kez yaz.
- Süsleme, logo, abone ol çağrısı, konuşmacı görüntüsü ve yalnızca başlıktan oluşan kareleri atla.
- zaman alanına içeriğin göründüğü karenin damgasını MM:SS olarak yaz. Uygun içerik yoksa boş liste döndür."""


class SlideItem(BaseModel):
    zaman: str
    tur: Literal["formul", "kod", "tablo", "sonuc", "liste"]
    icerik: str


class SlideContent(BaseModel):
    ogeler: list[SlideItem]


def download_video(url: str, output_dir: Path, cookies_from_browser: str | None = None, cookies_file: str | None = None) -> Path:
    """Videonun 480p'yi aşmayan görüntüsünü (sessiz) indirir; önbellekte varsa onu döndürür."""
    import yt_dlp

    from src.extractor import _apply_cookie_opts, extract_video_id

    vid = extract_video_id(url)
    output_dir.mkdir(parents=True, exist_ok=True)
    cached = [p for p in output_dir.glob(f"{vid}.*") if p.suffix in {".mkv", ".mp4", ".webm"}]
    if cached:
        return cached[0]
    opts = _apply_cookie_opts({
        "format": "bv[height<=480]/b[height<=480]",
        "outtmpl": str(output_dir / f"{vid}.%(ext)s"),
        "quiet": True, "no_warnings": True, "color": "no_color",
    }, cookies_from_browser=cookies_from_browser, cookies_file=cookies_file)
    with yt_dlp.YoutubeDL(opts) as ydl:
        return Path(ydl.prepare_filename(ydl.extract_info(url, download=True)))


def pick_frames(gray: np.ndarray, sample_sec: float = SAMPLE_EVERY_SEC) -> list[int]:
    """
    Videoyu eşit zaman dilimlerine böler, her dilimden kenar yoğunluğu en yüksek (en çok yazı/çizim içeren)
    kareyi seçer ve bir öncekiyle neredeyse aynı olanları eler. gray: (kare, yükseklik, genişlik)
    """
    if len(gray) == 0:
        return []
    g = gray.astype(np.int16)
    ink = (np.abs(np.diff(g, axis=2)) > 25).mean(axis=(1, 2)) + (np.abs(np.diff(g, axis=1)) > 25).mean(axis=(1, 2))
    windows = max(1, min(MAX_FRAMES, round(len(g) * sample_sec / WINDOW_SEC)))
    picked: list[int] = []
    for part in np.array_split(np.arange(len(g)), windows):
        if len(part) == 0:
            continue
        best = int(part[np.argmax(ink[part])])
        if picked and (np.abs(g[best] - g[picked[-1]]) > 25).mean() < 0.005:
            continue
        picked.append(best)
    return picked


def extract_key_frames(video_path: Path) -> list[tuple[int, bytes]]:
    """Döner: [(saniye, jpeg), ...]"""
    with tempfile.TemporaryDirectory() as tmp:
        fps = f"fps=1/{SAMPLE_EVERY_SEC}:start_time=0:round=up"
        subprocess.run([
            "ffmpeg", "-v", "error", "-y", "-i", str(video_path), "-an",
            "-filter_complex", f"[0:v]{fps},split[a][b];[b]scale={_W}:{_H},format=gray[s]",
            "-map", "[a]", "-q:v", "3", f"{tmp}/%05d.jpg",
            "-map", "[s]", "-f", "rawvideo", f"{tmp}/gray.raw",
        ], check=True, capture_output=True)
        gray = np.fromfile(f"{tmp}/gray.raw", dtype=np.uint8).reshape(-1, _H, _W)
        return [(i * SAMPLE_EVERY_SEC, Path(f"{tmp}/{i + 1:05d}.jpg").read_bytes()) for i in pick_frames(gray)]


def frames_of_items(video_path: Path, items: list[dict]) -> list[tuple[int, bytes]]:
    """Ekran öğelerinin okunduğu kareler; not denetiminde okumanın doğruluğuna bakmak için."""
    stamps = {i["zaman"] for i in items}
    return [(sec, jpeg) for sec, jpeg in extract_key_frames(video_path) if f"{sec // 60:02d}:{sec % 60:02d}" in stamps]


def drop_repeats(items: list[dict]) -> list[dict]:
    """Birden çok karede görünen aynı içeriğin yalnızca ilkini tutar."""
    seen: set[str] = set()
    out = []
    for item in items:
        key = "".join(item["icerik"].split())
        if key and key not in seen:
            seen.add(key)
            out.append(item)
    return out


def read_slides(video_path: Path, title: str = "", model_name: str | None = None) -> tuple[list[dict], dict]:
    """Videodaki ekran içeriğini çıkarır. Döner: (öğeler, meta)"""
    from src.summarizer import _call_gemini_with_retry, _get_client, candidate_models_for

    frames = extract_key_frames(video_path)
    contents: list = [f"Video başlığı: {title}"]
    for sec, jpeg in frames:
        contents += [f"[{sec // 60:02d}:{sec % 60:02d}]", types.Part.from_bytes(data=jpeg, mime_type="image/jpeg")]
    raw, model, attempts = _call_gemini_with_retry(
        client=_get_client(), user_prompt=contents, system_instruction=SLIDE_PROMPT,
        candidate_models=candidate_models_for(model_name), response_schema=SlideContent,
    )
    items = drop_repeats([i.model_dump() for i in SlideContent.model_validate_json(raw).ogeler])
    logger.info(f"[Slayt] {len(frames)} kareden {len(items)} öğe çıkarıldı ({model})")
    return items, {"slide_frames": len(frames), "slide_items": len(items), "slide_model": model, "slide_attempts": attempts}


def slides_to_text(items: list[dict]) -> str:
    return "\n".join(f"[{i['zaman']}] ({i['tur']}) {i['icerik']}" for i in items)
