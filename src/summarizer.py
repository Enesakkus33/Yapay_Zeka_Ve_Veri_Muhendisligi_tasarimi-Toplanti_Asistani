"""
summarizer.py
-------------
Whisper'ın çıkardığı ham transkripti alıp Google Gemini ile
yapılandırılmış profesyonel Türkçe ders notu, özet ve kavramlar sözlüğüne dönüştürür.
Uzun videolarda chunk'lama (processor.py) ve hız sınırı (429/503) için
exponential backoff ile yeniden deneme uygular.
"""

import os
import time
import random
import logging
from google import genai
from google.genai import types

from src.processor import DEFAULT_MAX_WORDS_PER_CHUNK, split_text_into_chunks

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """Sen, konuşma transkriptlerini inceleyip bunlardan kapsamlı, profesyonel ders notları ve özetler çıkaran uzman bir akademisyensin.
Yalnızca verilen transkriptteki bilgilere dayan; transkriptte geçmeyen bilgi veya örnek uydurma.

Sana verilen transkripti baştan sona dikkatlice oku ve aşağıdaki yapıda Türkçe, akademik kalitede bir ders/toplantı notu üret:

## 🎯 Genel Özet
(Videonun/konuşmanın amacını ve ne anlattığını açıklayan 2-4 cümlelik net özet)

## 🗂️ İşlenen Ana Başlıklar
(Konuşmada anlatılan ana konuları kronolojik ve numaralı liste olarak yaz)

## 📖 Kapsamlı Notlar ve Açıklamalar
(Her ana başlığı alt başlık olarak aç. Önemli terimleri **kalın** yap.
 Anlatılan formülleri, teknik kavramları, metaforları ve örnekleri detaylıca açıkla.
 Varsa kod veya komut örneklerini ``` blokları içinde yaz.)

## ⚡ Anahtar Kavramlar Sözlüğü
(Konuşmada geçen kritik teknik terimlerin ve tanımlarının madde işaretli listesi)

## ❓ Olası Sınav / Mülakat Soruları
(Bu konudan gelebilecek, konuyu pekiştiren 3-5 adet soru ve cevapları)

## 🚀 Sonraki Adımlar ve Tavsiyeler
(Öğrencinin bu konuyu pekiştirmesi için öneriler)
"""

CHUNK_SYSTEM_PROMPT = """Sen, uzun bir ders veya toplantı transkriptinin bir bölümünü özetleyen uzman bir akademisyensin.
Yalnızca verilen parçadaki bilgilere sadık kal; teknik terimleri, tanımları, formülleri, örnekleri ve ana başlıkları eksiksiz ve Türkçe olarak çıkar."""

MERGE_SYSTEM_PROMPT = SYSTEM_PROMPT


def _get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        raise EnvironmentError("GEMINI_API_KEY bulunamadı. Lütfen .env dosyanızı kontrol edin.")
    return genai.Client(api_key=api_key)


def _is_transient_error(exc: Exception) -> bool:
    msg = str(exc).lower()
    if "404" in msg or "not_found" in msg:
        return False
    return any(tok in msg for tok in (
        "429", "503", "500", "resource_exhausted", "unavailable",
        "rate limit", "rate_limit", "too many requests", "timeout", "deadline",
    ))


def _call_gemini_with_retry(
    client: genai.Client,
    user_prompt: str,
    system_instruction: str,
    candidate_models: list[str],
    max_retries_per_model: int = 3,
    base_delay: float = 2.0,
) -> tuple[str, str, int]:
    """
    Aday modelleri ve geçici API hatalarını exponential backoff ile dener.
    Döner: (response_text, model_used, total_attempts)
    """
    last_error: Exception | None = None
    attempts = 0

    for target_model in candidate_models:
        for retry in range(max_retries_per_model):
            attempts += 1
            logger.info(
                f"[Gemini] Yanıt üretiliyor (Model: {target_model}, Deneme: {retry + 1}/{max_retries_per_model})..."
            )
            try:
                response = client.models.generate_content(
                    model=target_model,
                    contents=user_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        temperature=0.3,
                        max_output_tokens=8192,
                    ),
                )
                if response.text and response.text.strip():
                    logger.info(f"[Gemini] Başarılı (Model: {target_model})")
                    return response.text.strip(), target_model, attempts
                raise RuntimeError("Boş yanıt döndü")
            except Exception as e:
                last_error = e
                if _is_transient_error(e) and retry + 1 < max_retries_per_model:
                    wait_s = base_delay * (2 ** retry) + random.uniform(0.2, 1.0)
                    logger.warning(f"[Gemini] Geçici hata ({target_model}): {e}. {wait_s:.1f}s bekleniyor...")
                    time.sleep(wait_s)
                    continue
                logger.warning(f"[Gemini] {target_model} yanıt vermedi ({e}), sonraki modele geçiliyor...")
                time.sleep(1.0)
                break

    if last_error is not None:
        raise last_error
    raise RuntimeError("Gemini yanıt üretemedi.")


def generate_study_notes_with_meta(
    transcript_text: str,
    video_title: str = "",
    model_name: str | None = None,
    max_words_per_chunk: int = DEFAULT_MAX_WORDS_PER_CHUNK,
    max_retries_per_model: int = 3,
) -> tuple[str, dict]:
    """
    Whisper transkriptini Gemini'ye göndererek ders notu ve çağrı meta verisini döndürür.
    Uzun videolarda transkripti chunk'lara bölüp map-reduce şeklinde birleştirir.
    """
    if model_name is None:
        model_name = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

    client = _get_client()

    candidate_models = list(dict.fromkeys([
        model_name,
        "gemini-3.5-flash-lite",
        "gemini-3.6-flash",
        "gemini-3.7-flash",
        "gemini-3.8-flash",
        "gemini-3.5-flash",
        "gemini-3.1-flash-lite",
    ]))

    t0 = time.time()
    chunks = split_text_into_chunks(transcript_text, max_words=max_words_per_chunk)
    total_attempts = 0
    model_used = model_name

    if len(chunks) == 1:
        user_prompt = (
            f"Video / Toplantı Başlığı: {video_title}\n\n"
            f"Aşağıda konuşmanın Whisper tarafından çıkarılmış tam transkripti bulunmaktadır:\n"
            f"----------------------------------------\n"
            f"{chunks[0]}\n"
            f"----------------------------------------\n\n"
            f"Lütfen yukarıdaki transkripti analiz ederek yönergeye uygun Türkçe ders notunu oluştur."
        )
        notes_text, model_used, total_attempts = _call_gemini_with_retry(
            client=client,
            user_prompt=user_prompt,
            system_instruction=SYSTEM_PROMPT,
            candidate_models=candidate_models,
            max_retries_per_model=max_retries_per_model,
        )
    else:
        logger.info(f"[Gemini] Uzun transkript tespit edildi ({len(chunks)} parça). Aşamalı özetleme başlatılıyor...")
        partial_notes: list[str] = []
        for idx, chunk in enumerate(chunks, start=1):
            chunk_prompt = (
                f"Video / Toplantı Başlığı: {video_title}\n"
                f"Bölüm: {idx}/{len(chunks)}\n\n"
                f"Transkript Parçası:\n"
                f"----------------------------------------\n"
                f"{chunk}\n"
                f"----------------------------------------\n\n"
                f"Bu bölümdeki tüm ana fikirleri, teknik terimleri, formülleri ve örnekleri detaylı madde başlıkları halinde özetle."
            )
            part_text, model_used, part_attempts = _call_gemini_with_retry(
                client=client,
                user_prompt=chunk_prompt,
                system_instruction=CHUNK_SYSTEM_PROMPT,
                candidate_models=candidate_models,
                max_retries_per_model=max_retries_per_model,
            )
            total_attempts += part_attempts
            partial_notes.append(f"### Bölüm {idx}\n{part_text}")

        merge_prompt = (
            f"Video / Toplantı Başlığı: {video_title}\n\n"
            f"Aşağıda {len(chunks)} bölümden çıkarılmış detaylı ara ders notları bulunmaktadır:\n"
            f"----------------------------------------\n"
            + "\n\n".join(partial_notes)
            + "\n----------------------------------------\n\n"
            f"Lütfen bu ara notları tekrarlardan arındırarak bütünleşik, yönergeye uygun tek bir Türkçe ders notu haline getir."
        )
        notes_text, model_used, merge_attempts = _call_gemini_with_retry(
            client=client,
            user_prompt=merge_prompt,
            system_instruction=MERGE_SYSTEM_PROMPT,
            candidate_models=candidate_models,
            max_retries_per_model=max_retries_per_model,
        )
        total_attempts += merge_attempts

    meta = {
        "model_used": model_used,
        "llm_time_sec": round(time.time() - t0, 2),
        "chunk_count": len(chunks),
        "attempts": total_attempts,
    }
    return notes_text, meta


def generate_study_notes(
    transcript_text: str,
    video_title: str = "",
    model_name: str | None = None,
) -> str:
    """Geriye dönük uyumlu arayüz: yalnızca üretilen ders notu metnini döndürür."""
    notes_text, _ = generate_study_notes_with_meta(
        transcript_text=transcript_text,
        video_title=video_title,
        model_name=model_name,
    )
    return notes_text
