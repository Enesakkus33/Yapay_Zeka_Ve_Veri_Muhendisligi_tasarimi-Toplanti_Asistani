"""
processor.py
------------
Ham transkripti temizleme ve LLM'e gönderilmek üzere anlamlı parçalara (chunk) bölme.

Neden chunk'lama?
  - Kısa videolarda (<30dk) tüm transkript tek LLM çağrısına sığar.
  - Uzun videolarda (>30dk) tek seferde gönderme context limit'i aşabilir.
    Bu durumda satır/cümle sınırlarına saygılı kelime bazlı chunk'lama devreye girer.
"""

import re
import logging
from dataclasses import dataclass
from src.extractor import TranscribeResult

logger = logging.getLogger(__name__)

# Chunk başına maksimum kelime sayısı (Gemini Flash için güvenli sınır)
DEFAULT_MAX_WORDS_PER_CHUNK = 12_000


@dataclass
class ProcessedTranscript:
    video_id: str
    language: str
    source: str
    full_text: str            # Tüm transkript (referans için)
    chunks: list[str]         # LLM'e gönderilecek parçalar
    is_chunked: bool          # True ise birden fazla chunk var


def _clean_text(text: str, preserve_timestamps: bool = True) -> str:
    """
    Transkript metnini temizler:
    - [müzik], [alkış] gibi ses etiketlerini kaldırır (preserve_timestamps=True ise [00:00] zaman damgalarını korur)
    - Tekrarlayan boşlukları/satır sonlarını birleştirir
    """
    if preserve_timestamps:
        # [00:00] veya [01:23:45] dışındaki köşeli parantez etiketlerini kaldır
        text = re.sub(r"\[(?!\d{1,2}:\d{2}(?::\d{2})?\])[^\]]*\]", "", text)
    else:
        text = re.sub(r"\[.*?\]", "", text)
    text = re.sub(r"\(.*?\)", "", text)

    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def _segments_to_text(segments: list[dict], include_timestamps: bool = True) -> str:
    """Segment listesini okunabilir metin bloğuna dönüştürür."""
    lines = []
    for seg in segments:
        text = seg["text"].strip()
        if not text:
            continue
        if include_timestamps:
            start_sec = int(seg["start"])
            minutes, seconds = divmod(start_sec, 60)
            timestamp = f"[{minutes:02d}:{seconds:02d}]"
            lines.append(f"{timestamp} {text}")
        else:
            lines.append(text)
    return "\n".join(lines)


def split_text_into_chunks(text: str, max_words: int = DEFAULT_MAX_WORDS_PER_CHUNK) -> list[str]:
    """
    Metni satır sınırlarını koruyarak maks. `max_words` kelimelik parçalara böler.
    Tek bir satır tek başına `max_words`'u aşarsa kelime sınırından böler.
    """
    if len(text.split()) <= max_words:
        return [text]

    lines = text.splitlines()
    chunks: list[str] = []
    current_lines: list[str] = []
    current_words = 0

    for line in lines:
        line_words = len(line.split())
        if line_words > max_words:
            if current_lines:
                chunks.append("\n".join(current_lines))
                current_lines = []
                current_words = 0
            words = line.split()
            for i in range(0, len(words), max_words):
                chunks.append(" ".join(words[i:i + max_words]))
            continue

        if current_words + line_words > max_words and current_lines:
            chunks.append("\n".join(current_lines))
            current_lines = [line]
            current_words = line_words
        else:
            current_lines.append(line)
            current_words += line_words

    if current_lines:
        chunks.append("\n".join(current_lines))

    logger.info(f"[Processor] Metin {len(chunks)} chunk'a bölündü (maks {max_words} kelime/chunk)")
    return chunks


def _split_into_chunks(text: str, max_words: int) -> list[str]:
    return split_text_into_chunks(text, max_words=max_words)


def process(
    transcript: TranscribeResult,
    max_words_per_chunk: int = DEFAULT_MAX_WORDS_PER_CHUNK,
    include_timestamps: bool = True,
) -> ProcessedTranscript:
    """TranscribeResult'ı alır, temizler ve chunk'lara böler."""
    logger.info(f"[Processor] İşleniyor | kaynak: {transcript.source} | {len(transcript.segments)} segment")

    raw_text = _segments_to_text(transcript.segments, include_timestamps=include_timestamps)
    clean_text = _clean_text(raw_text, preserve_timestamps=include_timestamps)

    word_count = len(clean_text.split())
    logger.info(f"[Processor] Toplam kelime sayısı: {word_count:,}")

    chunks = split_text_into_chunks(clean_text, max_words=max_words_per_chunk)

    return ProcessedTranscript(
        video_id=transcript.video_id,
        language=transcript.language,
        source=transcript.source,
        full_text=clean_text,
        chunks=chunks,
        is_chunked=len(chunks) > 1,
    )
