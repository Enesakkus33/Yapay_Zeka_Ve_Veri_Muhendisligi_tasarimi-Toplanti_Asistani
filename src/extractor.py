"""
extractor.py
------------
1. yt-dlp ile YouTube videosunun (veya oynatma listesinin) sesini (MP3),
   meta verilerini ve varsa referans altyazılarını indirir.
2. Yerel Whisper (Faster-Whisper) modeliyle videonun baştan sona
   birebir zaman damgalı tam transkriptini (segment güven skorlarıyla) çıkarır.
"""

import os
import re
import json
import time
import logging
import math
from pathlib import Path
from dataclasses import dataclass, field
from typing import Any

logger = logging.getLogger(__name__)

# --- MONKEYPATCH: PyAV metadata_errors hatasını engelle ---
try:
    import av
    _original_av_open = av.open

    def _safe_av_open(*args, **kwargs):
        kwargs.pop("metadata_errors", None)
        return _original_av_open(*args, **kwargs)

    av.open = _safe_av_open
except Exception:
    pass
# -----------------------------------------------------------

# pip ile kurulan nvidia-cublas-cu12 kütüphanesini Windows'ta CTranslate2'nin bulabileceği yere ekle
if os.name == "nt":
    import sysconfig
    _cublas_dir = Path(sysconfig.get_paths()["purelib"]) / "nvidia" / "cublas" / "bin"
    if _cublas_dir.is_dir():
        os.add_dll_directory(str(_cublas_dir))
        os.environ["PATH"] = f"{_cublas_dir}{os.pathsep}{os.environ.get('PATH', '')}"

DEFAULT_WHISPER_MODEL = "large-v3-turbo"

_MODEL_CACHE: dict[tuple[str, str, str], Any] = {}
_CUDA_RUNTIME_BROKEN: bool = False


@dataclass
class TranscribeResult:
    video_id: str
    title: str
    audio_path: str
    duration_min: int
    language: str
    full_transcript_text: str
    segments: list[dict]  # [{"start", "end", "text", "avg_logprob", "no_speech_prob", "low_conf"}]
    duration_sec: float = 0.0
    language_probability: float = 0.0
    asr_time_sec: float = 0.0
    device_used: str = "cpu"
    source: str = "whisper"


# Geriye dönük uyumluluk için takma ad
TranscriptResult = TranscribeResult


def extract_video_id(url: str) -> str:
    patterns = [
        r"(?:v=)([a-zA-Z0-9_-]{11})",
        r"(?:youtu\.be/)([a-zA-Z0-9_-]{11})",
        r"(?:shorts/)([a-zA-Z0-9_-]{11})",
        r"(?:embed/)([a-zA-Z0-9_-]{11})",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    raise ValueError(f"Geçerli bir YouTube URL'si bulunamadı: {url}")


def _meta_path_for(audio_file: Path) -> Path:
    return audio_file.with_suffix(".meta.json")


def _read_meta(meta_file: Path) -> dict | None:
    if not meta_file.exists():
        return None
    try:
        return json.loads(meta_file.read_text(encoding="utf-8"))
    except Exception:
        return None


def _write_meta(meta_file: Path, data: dict) -> None:
    try:
        meta_file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception as e:
        logger.debug(f"[Extractor] Meta dosyası yazılamadı: {e}")


def fetch_playlist_videos(playlist_url: str, max_videos: int | None = None) -> tuple[str, list[dict]]:
    """
    YouTube oynatma listesindeki videoları indirime başlamadan listeler.
    Döner: (playlist_title, [{"index", "id", "title", "url", "duration_sec"}, ...])
    """
    import yt_dlp

    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": True,
        "ignoreerrors": True,
    }
    if max_videos is not None and max_videos > 0:
        ydl_opts["playlistend"] = max_videos

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(playlist_url, download=False)

    if not info:
        raise ValueError(f"Playlist bilgisi alınamadı: {playlist_url}")

    playlist_title = info.get("title") or info.get("id") or "playlist"
    entries = info.get("entries") or []

    videos: list[dict] = []
    for idx, entry in enumerate(entries, start=1):
        if not entry:
            continue
        vid = entry.get("id")
        title = entry.get("title") or vid or ""
        if not vid or title in ("[Deleted video]", "[Private video]"):
            continue
        url = entry.get("url") or f"https://www.youtube.com/watch?v={vid}"
        if not str(url).startswith("http"):
            url = f"https://www.youtube.com/watch?v={vid}"
        videos.append({
            "index": idx,
            "id": vid,
            "title": title,
            "url": url,
            "duration_sec": float(entry.get("duration") or 0),
        })
        if max_videos and len(videos) >= max_videos:
            break

    return playlist_title, videos


def _parse_vtt_text(vtt_content: str) -> str:
    """VTT/SRT altyazısından zaman damgalarını, etiketleri ve tekrar eden kayan satırları temizler."""
    lines: list[str] = []
    seen_prev = ""
    for raw_line in vtt_content.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE", "STYLE")):
            continue
        if "-->" in line or line.isdigit():
            continue
        # <00:00:01.000><c> kelime</c> gibi etiketleri temizle
        clean = re.sub(r"<[^>]+>", "", line)
        clean = re.sub(r"&nbsp;|&amp;|&lt;|&gt;", " ", clean)
        clean = re.sub(r"\s+", " ", clean).strip()
        if not clean or clean == seen_prev:
            continue
        lines.append(clean)
        seen_prev = clean
    return " ".join(lines)


def _parse_json3_text(raw_json3: str) -> str:
    data = json.loads(raw_json3)
    parts = [
        seg.get("utf8", "")
        for ev in data.get("events", [])
        for seg in ev.get("segs", [])
    ]
    return re.sub(r"\s+", " ", " ".join(parts)).strip()


def _apply_cookie_opts(
    ydl_opts: dict,
    cookies_from_browser: str | None = None,
    cookies_file: str | None = None,
) -> dict:
    if cookies_from_browser:
        ydl_opts["cookiesfrombrowser"] = (cookies_from_browser,)
    if cookies_file:
        ydl_opts["cookiefile"] = cookies_file
    return ydl_opts


def download_with_retry(url: str, ydl_opts: dict, tries: int = 3, wait_sec: float = 5.0) -> tuple[dict, str]:
    """
    İndirme bağlantısı geçici olarak reddedilirse (HTTP 403 gibi) bekleyip bağlantıyı baştan alarak yeniden dener.
    Gizli veya silinmiş video gibi kalıcı hatalar hemen yükseltilir. Döner: (video bilgisi, dosya yolu)
    """
    import yt_dlp

    for attempt in range(1, tries + 1):
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True) or {}
                return info, ydl.prepare_filename(info) if info else ""
        except yt_dlp.utils.DownloadError as e:
            transient = re.search(r"HTTP Error (403|408|429|5\d\d)|timed out|connection|getaddrinfo|incomplete", str(e), re.IGNORECASE)
            if not transient or attempt == tries:
                raise
            logger.warning(f"[Extractor] İndirme başarısız ({attempt}/{tries}), {wait_sec * attempt:.0f} sn sonra yeniden denenecek: {e}")
            time.sleep(wait_sec * attempt)
    raise RuntimeError("İndirme yapılamadı")


def _extract_subtitles_from_info(
    ydl,
    info: dict,
    preferred_langs: tuple[str, ...] = ("tr", "en"),
) -> dict | None:
    """Mevcut yt-dlp info sözlüğünden manuel veya otomatik altyazıyı indirir."""
    manual_subs = info.get("subtitles") or {}
    auto_subs = info.get("automatic_captions") or {}

    chosen_tracks = None
    chosen_lang = None
    is_auto = False

    for is_a, sub_dict in ((False, manual_subs), (True, auto_subs)):
        for lang in preferred_langs:
            matched_key = next(
                (k for k in sub_dict if k == lang or k.startswith(f"{lang}-")),
                None,
            )
            if matched_key and sub_dict[matched_key]:
                chosen_tracks = sub_dict[matched_key]
                chosen_lang = matched_key
                is_auto = is_a
                break
        if chosen_tracks:
            break

    if not chosen_tracks:
        return None

    for ext in ("json3", "vtt"):
        track = next((t for t in chosen_tracks if t.get("ext") == ext and t.get("url")), None)
        if not track:
            continue
        with ydl.urlopen(track["url"]) as resp:
            raw_text = resp.read().decode("utf-8", errors="replace")
        clean_text = _parse_json3_text(raw_text) if ext == "json3" else _parse_vtt_text(raw_text)
        if clean_text:
            return {"lang": chosen_lang, "is_auto": is_auto, "text": clean_text}

    return None


def fetch_youtube_subtitles(
    url: str,
    preferred_langs: tuple[str, ...] = ("tr", "en"),
    cookies_from_browser: str | None = None,
    cookies_file: str | None = None,
) -> dict | None:
    """
    Videonun manuel veya otomatik YouTube altyazısını (ses indirmeden) bellek içinde çeker.
    Döner: {"lang": str, "is_auto": bool, "text": str} veya None
    """
    import yt_dlp

    ydl_opts = _apply_cookie_opts({
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "ignore_no_formats_error": True,
        "color": "no_color",
        "extractor_args": {"youtube": {"player_client": ["android"]}},
    }, cookies_from_browser=cookies_from_browser, cookies_file=cookies_file)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            if not info:
                return None
            return _extract_subtitles_from_info(ydl, info, preferred_langs=preferred_langs)
    except Exception as e:
        logger.debug(f"[Extractor] Altyazı alınamadı ({url}): {e}")
        return None


def fetch_video_captions_cached(
    url: str,
    cache_dir: Path,
    preferred_langs: tuple[str, ...] = ("en", "tr"),
    cookies_from_browser: str | None = None,
    cookies_file: str | None = None,
    sleep_on_429: float = 3.0,
) -> dict | None:
    """
    Altyazıyı önbellekli olarak çeker; varsa yerelden okur, yoksa indirip kaydeder.
    Ayrıca varsa videonun aynı dildeki manuel ve otomatik altyazı ayrımını saklar.
    """
    import yt_dlp

    vid = extract_video_id(url)
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache_file = cache_dir / f"{vid}.json"
    if cache_file.exists():
        try:
            data = json.loads(cache_file.read_text(encoding="utf-8"))
            if data.get("text"):
                cached_lang = str(data.get("lang", ""))
                if any(cached_lang == p or cached_lang.startswith(f"{p}-") for p in preferred_langs):
                    return data
            elif data.get("no_captions"):
                return None
        except Exception:
            pass

    ydl_opts = _apply_cookie_opts({
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "ignore_no_formats_error": True,
        "color": "no_color",
        "extractor_args": {"youtube": {"player_client": ["android"]}},
    }, cookies_from_browser=cookies_from_browser, cookies_file=cookies_file)

    for attempt in range(3):
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                if not info:
                    return None
                res = _extract_subtitles_from_info(ydl, info, preferred_langs=preferred_langs)
                if res:
                    res["video_id"] = vid
                    res["title"] = info.get("title", vid)
                    res["description"] = (info.get("description") or "")[:2000]
                    cache_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
                    return res
                cache_file.write_text(json.dumps({"video_id": vid, "no_captions": True}), encoding="utf-8")
                return None
        except Exception as e:
            if "429" in str(e) and attempt < 2:
                time.sleep(sleep_on_429 * (attempt + 1))
                continue
            logger.debug(f"[Extractor] Önbellekli altyazı alınamadı ({vid}): {e}")
            return None
    return None


def fetch_description(url: str) -> str:
    """Videonun açıklama metni; alınamazsa boş metin."""
    import yt_dlp

    try:
        with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "skip_download": True, "color": "no_color"}) as ydl:
            return (ydl.extract_info(url, download=False) or {}).get("description") or ""
    except Exception as e:
        logger.warning(f"[Extractor] Video açıklaması alınamadı: {e}")
        return ""


def download_audio(
    url: str,
    output_dir: Path | None = None,
    cookies_from_browser: str | None = None,
    cookies_file: str | None = None,
) -> tuple[str, str, int, str]:
    """
    YouTube videosundan sesi indirir (önbellekte varsa meta veriyi korur).
    Döner: (video_id, title, duration_min, audio_path)
    """
    import yt_dlp

    video_id = extract_video_id(url)
    logger.info(f"[Extractor] Video ID: {video_id}")

    target_dir = output_dir if output_dir is not None else (Path(__file__).parent.parent / "temp_audio")
    target_dir.mkdir(parents=True, exist_ok=True)
    audio_file = target_dir / f"{video_id}.mp3"
    meta_file = _meta_path_for(audio_file)

    # Eğer ses zaten inmişse meta veriyi .meta.json veya yt-dlp'den oku
    if audio_file.exists() and audio_file.stat().st_size > 10_000:
        meta = _read_meta(meta_file)
        if meta and meta.get("title"):
            title = str(meta["title"])
            duration = int(meta.get("duration_min", 0))
            logger.info(f"[Extractor] Ses önceden indirilmiş: {audio_file.name} ({title})")
            return video_id, title, duration, str(audio_file)

        title = video_id
        duration = 0
        try:
            meta_opts = _apply_cookie_opts({
                "quiet": True,
                "no_warnings": True,
                "color": "no_color",
                "extractor_args": {"youtube": {"player_client": ["android"]}},
            }, cookies_from_browser=cookies_from_browser, cookies_file=cookies_file)
            with yt_dlp.YoutubeDL(meta_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                if info:
                    title = info.get("title", video_id)
                    duration_sec = float(info.get("duration") or 0)
                    duration = int(duration_sec // 60)
                    _write_meta(meta_file, {
                        "video_id": video_id,
                        "title": title,
                        "duration_sec": duration_sec,
                        "duration_min": duration,
                        "url": url,
                    })
        except Exception:
            pass
        logger.info(f"[Extractor] Ses önceden indirilmiş: {audio_file.name}")
        return video_id, title, duration, str(audio_file)

    logger.info(f"[Extractor] Ses indiriliyor -> {url}")
    ydl_opts = _apply_cookie_opts({
        "format": "ba[abr<=128]/ba/b",
        "outtmpl": str(audio_file.with_suffix("")),
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "96",
        }],
        "quiet": True,
        "no_warnings": True,
        "color": "no_color",
        "extractor_args": {
            "youtube": {
                "player_client": ["android"],
            }
        },
    }, cookies_from_browser=cookies_from_browser, cookies_file=cookies_file)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
    except yt_dlp.utils.DownloadError as e:
        # android istemcisi bazı videolarda ses biçimi vermiyor
        logger.warning(f"[Extractor] android istemcisi başarısız, varsayılan istemci deneniyor: {e}")
        ydl_opts.pop("extractor_args")
        info, _ = download_with_retry(url, ydl_opts)
    title = (info or {}).get("title", video_id)
    duration_sec = float((info or {}).get("duration") or 0)
    duration = int(duration_sec // 60)

    _write_meta(meta_file, {
        "video_id": video_id,
        "title": title,
        "duration_sec": duration_sec,
        "duration_min": duration,
        "url": url,
    })

    logger.info(f"[Extractor] Ses indirildi: {audio_file.name} ({duration} dk)")
    return video_id, title, duration, str(audio_file)


def get_whisper_model(model_size: str = "base", device: str = "auto") -> tuple[Any, str, str]:
    """
    Faster-Whisper modelini önbellekli olarak yükler.
    device='auto' ise CUDA varsa float16 ile dener, hata durumunda CPU int8'e düşer.
    """
    from faster_whisper import WhisperModel

    model_dir = Path(__file__).parent.parent / "models" / model_size
    model_target = str(model_dir) if model_dir.exists() and (model_dir / "model.bin").exists() else model_size

    candidates: list[tuple[str, str]] = []
    if device == "auto":
        has_cuda = False
        if not _CUDA_RUNTIME_BROKEN:
            try:
                import ctranslate2
                has_cuda = ctranslate2.get_cuda_device_count() > 0
            except Exception:
                has_cuda = False
        if has_cuda:
            candidates.append(("cuda", "float16"))
        candidates.append(("cpu", "int8"))
    elif device == "cuda":
        candidates = [("cuda", "float16"), ("cpu", "int8")]
    else:
        candidates = [("cpu", "int8")]

    last_err = None
    for dev, ctype in candidates:
        cache_key = (model_target, dev, ctype)
        if cache_key in _MODEL_CACHE:
            return _MODEL_CACHE[cache_key], dev, ctype
        try:
            logger.info(f"[Whisper] Model yükleniyor ({model_size} | {dev.upper()} | {ctype})...")
            model = WhisperModel(model_target, device=dev, compute_type=ctype)
            _MODEL_CACHE[cache_key] = model
            return model, dev, ctype
        except Exception as e:
            last_err = e
            logger.warning(f"[Whisper] {dev} ({ctype}) yüklenemedi ({e}), sonraki seçeneğe geçiliyor...")

    raise last_err


def transcribe_audio_detailed(
    audio_path: str,
    model_size: str = "base",
    device: str = "auto",
    language: str | None = None,
    vad_filter: bool = True,
    initial_prompt: str | None = None,
    hotwords: str | None = None,
    video_id: str = "",
    title: str = "",
) -> TranscribeResult:
    """
    Faster-Whisper ile sesi metne döker ve segment güven skorlarıyla TranscribeResult döndürür.
    CUDA çalışma zamanı hatası olursa otomatik CPU int8 ile tekrar dener.
    """
    model, dev_used, _ = get_whisper_model(model_size=model_size, device=device)

    def _run_transcribe(target_model):
        t0 = time.time()
        kwargs: dict[str, Any] = {
            "beam_size": 5,
            "vad_filter": vad_filter,
            "condition_on_previous_text": False,
        }
        if language:
            kwargs["language"] = language
        if initial_prompt:
            kwargs["initial_prompt"] = initial_prompt
        if hotwords:
            # initial_prompt yalnızca ilk pencereyi etkiler; hotwords her pencerede ipucu verir
            kwargs["hotwords"] = hotwords

        segments_iter, info = target_model.transcribe(audio_path, **kwargs)
        segs: list[dict] = []
        lines: list[str] = []
        for seg in segments_iter:
            m, s = int(seg.start // 60), int(seg.start % 60)
            timestamp = f"[{m:02d}:{s:02d}]"
            clean_text = seg.text.strip()
            if not clean_text:
                continue
            avg_lp = float(getattr(seg, "avg_logprob", 0.0))
            no_sp = float(getattr(seg, "no_speech_prob", 0.0))
            low_conf = avg_lp < -1.0 or no_sp > 0.6
            segs.append({
                "start": float(seg.start),
                "end": float(seg.end),
                "text": clean_text,
                "avg_logprob": round(avg_lp, 4),
                "no_speech_prob": round(no_sp, 4),
                "low_conf": low_conf,
            })
            lines.append(f"{timestamp} {clean_text}")
        return info, segs, "\n".join(lines), time.time() - t0

    logger.info(f"[Whisper] Ses metne dökülüyor ({Path(audio_path).name} | {dev_used.upper()})...")
    try:
        info, segments, full_text, elapsed = _run_transcribe(model)
    except Exception as e:
        if dev_used == "cuda":
            global _CUDA_RUNTIME_BROKEN
            _CUDA_RUNTIME_BROKEN = True
            logger.warning(f"[Whisper] CUDA çalışma hatası ({e}), CPU int8 ile tekrar deneniyor...")
            model, dev_used, _ = get_whisper_model(model_size=model_size, device="cpu")
            info, segments, full_text, elapsed = _run_transcribe(model)
        else:
            raise

    dur_sec = float(getattr(info, "duration", 0.0) or 0.0)
    lang = str(getattr(info, "language", "unknown") or "unknown")
    lang_prob = float(getattr(info, "language_probability", 0.0) or 0.0)

    logger.info(
        f"[Whisper] Tamamlandı | Dil: {lang.upper()} ({lang_prob:.2f}) | "
        f"{len(segments)} segment | Süre: {elapsed:.2f} sn | Cihaz: {dev_used}"
    )

    return TranscribeResult(
        video_id=video_id or Path(audio_path).stem,
        title=title or Path(audio_path).stem,
        audio_path=audio_path,
        duration_min=int(dur_sec // 60),
        language=lang,
        full_transcript_text=full_text,
        segments=segments,
        duration_sec=dur_sec,
        language_probability=lang_prob,
        asr_time_sec=elapsed,
        device_used=dev_used,
        source=f"faster-whisper ({model_size}/{dev_used})",
    )


def hear_words(audio_path: str, language: str, shift_sec: float, hotwords: str = "", model_size: str = DEFAULT_WHISPER_MODEL) -> list[tuple[str, float, float]]:
    """Sesi shift_sec sonrasından başlayarak, yani farklı pencere sınırlarıyla döker. Döner: [(sözcük, başlangıç, bitiş)]"""
    from faster_whisper.audio import decode_audio

    model, _, _ = get_whisper_model(model_size)
    segments, _ = model.transcribe(decode_audio(str(audio_path))[int(shift_sec * 16000):], language=language, beam_size=5, vad_filter=True,
                                   condition_on_previous_text=False, hotwords=hotwords or None, word_timestamps=True)
    return [(token, w.start + shift_sec, w.end + shift_sec) for s in segments for w in s.words for token in w.word.split()]


def acoustic_scores(audio, language: str, start: float, end: float, texts: list[str], model_size: str = DEFAULT_WHISPER_MODEL) -> list[float]:
    """
    Her metnin, sesin [start, end] bölümüne uyma log-olasılığını (toplam) Whisper ile hesaplar; yüksek olan daha uyumludur.
    audio: faster_whisper.audio.decode_audio çıktısı (16 kHz). En çok 30 sn'lik bölüm kullanılır.
    """
    from faster_whisper.audio import pad_or_trim
    from faster_whisper.tokenizer import Tokenizer

    model, _, _ = get_whisper_model(model_size)
    clip = audio[int(max(0.0, start) * 16000):int(min(end, start + 30) * 16000)]
    encoded = model.encode(pad_or_trim(model.feature_extractor(clip), 3000))
    tokenizer = Tokenizer(model.hf_tokenizer, True, task="transcribe", language=language)
    frames = min(3000, len(clip) // 160)
    scores = []
    for text in texts:
        aligned = model.model.align(encoded, tokenizer.sot_sequence, [tokenizer.encode(" " + text.strip())], frames)[0]
        scores.append(sum(math.log(max(p, 1e-10)) for p in aligned.text_token_probs))
    return scores


def transcribe_audio_with_whisper(
    audio_path: str,
    model_size: str = "base",
    device: str = "auto",
    hotwords: str | None = None,
) -> tuple[str, str, list[dict]]:
    """
    Geriye dönük uyumlu arayüz.
    Döner: (language, full_transcript_text, segments_list)
    """
    res = transcribe_audio_detailed(audio_path=audio_path, model_size=model_size, device=device, hotwords=hotwords)
    return res.language, res.full_transcript_text, res.segments
