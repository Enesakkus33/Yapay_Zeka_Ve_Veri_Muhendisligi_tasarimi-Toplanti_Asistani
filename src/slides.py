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

SAMPLE_EVERY_SEC = 1
WINDOW_SEC = 15
MAX_FRAMES = 60
MIN_CHANGE = 0.003  # Yeni ya da silinmiş içerik sayılacak kenar oranı
_W, _H = 320, 180  # Kare karşılaştırması için küçük gri görüntü

SLIDE_PROMPT = """Sana bir ders videosundan zaman damgalı kareler veriliyor. Ekranda görünen formül, kod, komut, tablo, sayısal sonuç, karar ağacı, karşılaştırma listesi ve şemaları metne dök.
- Şemada bilgi taşıyan yazıları (adım adları, değerler, adresler, sayı aralıkları, işaretlenmiş seçenekler) neyi gösterdikleriyle birlikte yaz.
- Yalnızca karede gerçekten okunan içeriği yaz. Okunmayan kısmı tahmin etme, eksik satırı tamamlama, hesap yapma.
- Kodu satır satır, büyük/küçük harfiyle aynen yaz. Formülü LaTeX olarak yaz; kesrin payında veya paydasında ayrıca bölme varsa parantezleri koru. Tabloyu satırlar halinde yaz.
- Aynı içerik karelerde adım adım tamamlanıyorsa yalnızca en tam halini bir kez yaz.
- Süsleme, logo, abone ol çağrısı, konuşmacı görüntüsü ve yalnızca başlıktan oluşan kareleri atla.
- zaman alanına içeriğin göründüğü karenin damgasını MM:SS olarak yaz. Uygun içerik yoksa boş liste döndür."""


class SlideItem(BaseModel):
    zaman: str
    tur: Literal["formul", "kod", "tablo", "sonuc", "liste", "sema"]
    icerik: str


class SlideContent(BaseModel):
    ogeler: list[SlideItem]


def download_video(url: str, output_dir: Path, cookies_from_browser: str | None = None, cookies_file: str | None = None) -> Path:
    """Videonun 480p'yi aşmayan görüntüsünü (sessiz) indirir; önbellekte varsa onu döndürür."""
    from src.extractor import _apply_cookie_opts, download_with_retry, extract_video_id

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
    return Path(download_with_retry(url, opts)[1])


def _edges(gray: np.ndarray) -> np.ndarray:
    """Yazı ve çizim kenarlarının maskesi."""
    g = gray.astype(np.int16)
    out = np.zeros(g.shape, bool)
    out[..., :, :-1] |= np.abs(np.diff(g, axis=-1)) > 25
    out[..., :-1, :] |= np.abs(np.diff(g, axis=-2)) > 25
    return out


def pick_frames(gray: np.ndarray, sample_sec: float = SAMPLE_EVERY_SEC) -> list[int]:
    """
    İki tür kare seçer: her eşit zaman diliminin en dolu karesi ve ekrandan içerik silinmeden hemen önceki kareler
    (yazılan komut veya formül en tam haliyle oradadır). İçeriği komşu seçimde zaten bulunan kareler elenir.
    gray: (kare, yükseklik, genişlik)
    """
    if len(gray) == 0:
        return []
    ink, erased = np.zeros(len(gray)), np.zeros(len(gray))  # Kenar oranı ve sonraki karede silinen kenar oranı
    prev = None
    for i, frame in enumerate(gray):
        now = _edges(frame)
        ink[i] = now.mean()
        if prev is not None:
            erased[i - 1] = (prev & ~now).mean()
        prev = now
    windows = max(1, min(MAX_FRAMES, round(len(gray) * sample_sec / WINDOW_SEC)))
    fullest = {int(p[np.argmax(ink[p])]) for p in np.array_split(np.arange(len(gray)), windows) if len(p)}
    erasing = [int(i) for i in np.argsort(-erased, kind="stable") if erased[i] > MIN_CHANGE and int(i) not in fullest]
    picked: list[int] = []
    for i in sorted(fullest.union(erasing[:min(windows, MAX_FRAMES - windows)])):
        if picked:
            last, now = _edges(gray[picked[-1]]), _edges(gray[i])
            if (now & ~last).mean() < MIN_CHANGE:
                continue
            if (last & ~now).mean() < MIN_CHANGE:
                picked.pop()
        picked.append(i)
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
