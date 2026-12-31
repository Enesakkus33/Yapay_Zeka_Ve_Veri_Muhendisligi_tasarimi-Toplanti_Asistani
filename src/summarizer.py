"""
summarizer.py
-------------
Whisper'ın çıkardığı ham transkripti alıp Google Gemini ile
yapılandırılmış profesyonel Türkçe ders notu, özet ve kavramlar sözlüğüne dönüştürür.
Uzun videolarda chunk'lama (processor.py) ve hız sınırı (429/503) için
exponential backoff ile yeniden deneme uygular.
Taslak not, ikinci bir çağrıyla transkripte karşı denetlenir (verify_notes).
"""

import os
import re
import time
import random
import logging
from typing import Literal

from google import genai
from google.genai import types
from pydantic import BaseModel
from rapidfuzz import fuzz

from src.processor import DEFAULT_MAX_WORDS_PER_CHUNK, split_text_into_chunks
from src.tr_terms import TR_TERMS

logger = logging.getLogger(__name__)

MAX_OUTPUT_TOKENS = 16384
# True ise yedek modele geçilmez, aynı model daha uzun süre denenir (karşılaştırmalı değerlendirme için)
PIN_MODEL = False

TERM_RULES = """
Terim kuralları:
- Teknik terimi ilk geçtiği yerde Türkçe karşılığı ve parantez içinde özgün adıyla yaz; örnek: **standart hata (standard error)**.
- Zorunlu karşılıklar listesindeki terimlerde yalnızca verilen karşılığı kullan. Listede olmayan bir terimin yerleşik Türkçe karşılığından emin değilsen özgün adını koru, kendin karşılık türetme.
- Kısaltmaların açılımını yalnızca transkriptte geçiyorsa ya da kesin biliyorsan yaz.
- Fonksiyon, paket, parametre ve değişken adlarını doğru büyük/küçük harfle aynen yaz (örnek: `train_test_split()`), çevirme.
- Transkript otomatik konuşma tanımayla üretildi. Yanlış yazılmış bir terimi bağlamdan kesin olarak anlıyorsan doğrusunu yaz; anlayamıyorsan tahmin etme.
- Videonun başlığındaki yazım güvenilirdir; transkriptte farklı yazılmış aynı terimi başlıktaki gibi yaz.
- Sesli okunan işaretleri sembol olarak yaz: "train underscore rows" değil `train_rows`, "x dot train" değil `x.train`.
"""


def term_list_for(transcript: str) -> str:
    """Terim listesini yalnızca transkriptte geçen terimlerle sınırlar; kısa liste daha iyi uygulanır."""
    text = _norm_quote(transcript)
    found = [f"{en} = {tr}" for en, tr in TR_TERMS.items() if re.search(rf"\b{re.escape(_norm_quote(en))}s?\b", text)]
    return "\nBu transkriptte geçen terimlerin zorunlu karşılıkları: " + "; ".join(found) + "\n" if found else ""

COVERAGE_RULES = """
Kapsam ve doğruluk kuralları:
- Konuşmacının işleyeceğini duyurduğu veya sıraladığı her konuyu nota al; hiçbirini atlama.
- "İşlenen Ana Başlıklar" listesindeki her madde için "Kapsamlı Notlar ve Açıklamalar" altında aynı numara ve aynı adla bir `###` alt başlığı aç ve içini doldur.
- Her örneğin sonucunu yaz: hangi seçeneğin kazandığı, elde edilen sayı, eşik ve yaprak değerleri, varılan karar.
- Sayıları, eşikleri ve karşılaştırmaların yönünü transkriptte geçtiği gibi aktar.
- Konuşmacının söylemediği bir üstünlük, sakınca, neden veya örnek ekleme.
- Yalnızca ekranda gösterildiği anlaşılan ama sözle okunmayan formül, kod veya tabloyu tahminle doldurma.
- Kaynakta "EKRAN İÇERİĞİ" bölümü varsa oradaki formül, kod ve sonuçları ilgili konunun altına aynen aktar; kodu ``` bloğunda ver. Ekran içeriği ek kaynaktır: konuşmada anlatılan hiçbir örneğin, sayının veya açıklamanın yerine geçmez, onları kısaltma. Ekran içeriği konuşmayla çelişirse konuşmayı esas al.
"""

SYSTEM_PROMPT = """Sen, konuşma transkriptlerini inceleyip bunlardan kapsamlı, profesyonel ders notları ve özetler çıkaran uzman bir akademisyensin.
Yalnızca verilen transkriptteki bilgilere dayan; transkriptte geçmeyen bilgi veya örnek uydurma.

Sana verilen transkripti baştan sona dikkatlice oku ve aşağıdaki yapıda Türkçe, akademik kalitede bir ders notu üret:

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
""" + COVERAGE_RULES + TERM_RULES

CHUNK_SYSTEM_PROMPT = """Sen, uzun bir ders transkriptinin bir bölümünü özetleyen uzman bir akademisyensin.
Yalnızca verilen parçadaki bilgilere sadık kal; teknik terimleri, tanımları, formülleri, örnekleri ve ana başlıkları eksiksiz ve Türkçe olarak çıkar.
""" + COVERAGE_RULES + TERM_RULES

MERGE_SYSTEM_PROMPT = SYSTEM_PROMPT

VERIFY_SYSTEM_PROMPT = """Sen, bir ders notunu kaynağı olan transkripte karşı denetleyen titiz bir editörsün.
Notu baştan yazma; yalnızca gerçek hataları düzeltme listesi olarak döndür. Hata yoksa boş liste döndür. Üslup, büyük/küçük harf veya sözcük sırası düzeltmesi yapma; doğru yazılmış kod adlarına dokunma.

Aranacak hata türleri:
- celiski: transkriptle çelişen ifade, yanlış sayı, ters çevrilmiş karşılaştırma veya neden-sonuç.
- dayanaksiz: konuşmacının söylediği gibi sunulan ama transkriptte bulunmayan bilgi. "Sonraki Adımlar ve Tavsiyeler" bölümündeki öneriler bu türe girmez.
- eksik: konuşmacının duyurduğu ama notta hiç işlenmeyen konu veya bir örneğin yazılmamış nihai sonucu.
- terim: zorunlu listeye aykırı ya da anlamca yanlış terim karşılığı (örnek: başka bir kavramın adıyla çevrilmiş terim), yanlış kısaltma açılımı veya yanlış yazılmış fonksiyon adı.

Her düzeltme için:
- eski_metin: nottan harfi harfine kopyalanmış, notta yalnızca bir kez geçen kısa parça (biçim işaretleri dahil).
- yeni_metin: bu parçanın yerine geçecek metin. "eksik" türünde eski_metin'i aynen tekrarla ve ardına eklenecek metni yaz. "dayanaksiz" türünde boş olabilir.
- kanit: transkriptten, transkriptin kendi dilinde harfi harfine alıntı. "dayanaksiz" ve "terim" türlerinde boş bırakılabilir.
""" + TERM_RULES


class NoteFix(BaseModel):
    tur: Literal["celiski", "dayanaksiz", "eksik", "terim"]
    eski_metin: str
    yeni_metin: str
    kanit: str


class NoteReview(BaseModel):
    duzeltmeler: list[NoteFix]


REQUEST_TIMEOUT_MS = 180_000


def _get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        raise EnvironmentError("GEMINI_API_KEY bulunamadı. Lütfen .env dosyanızı kontrol edin.")
    # Zaman aşımı olmadan yanıt vermeyen bir istek programı süresiz bekletebiliyor
    return genai.Client(api_key=api_key, http_options=types.HttpOptions(timeout=REQUEST_TIMEOUT_MS))


def _is_transient_error(exc: Exception) -> bool:
    msg = str(exc).lower()
    if "404" in msg or "not_found" in msg:
        return False
    # Günlük kota beklemekle dolmaz; doğrudan sonraki modele geçilir
    if "perday" in msg:
        return False
    return any(tok in msg for tok in (
        "429", "503", "500", "resource_exhausted", "unavailable",
        "rate limit", "rate_limit", "too many requests", "timeout", "deadline",
    ))


def _call_gemini_with_retry(
    client: genai.Client,
    user_prompt: str | list,
    system_instruction: str,
    candidate_models: list[str],
    max_retries_per_model: int = 3,
    base_delay: float = 2.0,
    response_schema: type[BaseModel] | None = None,
) -> tuple[str, str, int]:
    """
    Aday modelleri ve geçici API hatalarını exponential backoff ile dener.
    Döner: (response_text, model_used, total_attempts)
    """
    last_error: Exception | None = None
    if PIN_MODEL:
        max_retries_per_model = max(max_retries_per_model, 10)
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
                        temperature=0.3 if response_schema is None else 0.0,
                        max_output_tokens=MAX_OUTPUT_TOKENS,
                        response_mime_type="application/json" if response_schema else None,
                        response_schema=response_schema,
                    ),
                )
                if response.candidates and response.candidates[0].finish_reason == types.FinishReason.MAX_TOKENS:
                    logger.warning(f"[Gemini] Yanıt {MAX_OUTPUT_TOKENS} token sınırında kesildi ({target_model}).")
                if response.text and response.text.strip():
                    logger.info(f"[Gemini] Başarılı (Model: {target_model})")
                    return response.text.strip(), target_model, attempts
                raise RuntimeError("Boş yanıt döndü")
            except Exception as e:
                last_error = e
                if _is_transient_error(e) and retry + 1 < max_retries_per_model:
                    wait_s = min(base_delay * (2 ** retry), 30.0) + random.uniform(0.2, 1.0)
                    logger.warning(f"[Gemini] Geçici hata ({target_model}): {e}. {wait_s:.1f}s bekleniyor...")
                    time.sleep(wait_s)
                    continue
                logger.warning(f"[Gemini] {target_model} yanıt vermedi ({e}), sonraki modele geçiliyor...")
                time.sleep(1.0)
                break

    if last_error is not None:
        raise last_error
    raise RuntimeError("Gemini yanıt üretemedi.")


def _norm_quote(text: str) -> str:
    text = re.sub(r"\[\d{1,2}:\d{2}(?::\d{2})?\]", " ", text)
    return " ".join(re.sub(r"[^\w\s]", " ", text.lower()).split())


def apply_note_fixes(notes: str, fixes: list[NoteFix], transcript: str) -> tuple[str, list[dict]]:
    """
    Denetim düzeltmelerini nota uygular. Yalnızca notta tek yerde bulunan parçalar değiştirilir;
    çelişki ve eksik türlerinde kanıtın transkriptte gerçekten geçmesi şarttır.
    Döner: (yeni_not, her düzeltmenin sonucu)
    """
    source = _norm_quote(transcript)
    log: list[dict] = []
    for fix in fixes:
        quote = _norm_quote(fix.kanit)
        if not fix.eski_metin.strip() or _norm_quote(fix.eski_metin) == _norm_quote(fix.yeni_metin):
            result = "degisiklik_yok"
        elif notes.count(fix.eski_metin) != 1:
            result = "metin_bulunamadi"
        elif re.search(r"^## ", fix.eski_metin, flags=re.M) and not fix.yeni_metin.startswith(fix.eski_metin):
            result = "bolum_basligi_korundu"
        elif re.search(r"\b(?:underscore|dot)\b", fix.yeni_metin) and not re.search(r"\b(?:underscore|dot)\b", fix.eski_metin):
            result = "sesli_okunus"
        elif fix.tur == "eksik" and not fix.yeni_metin.startswith(fix.eski_metin):
            result = "ekleme_degil"
        elif fix.tur in ("celiski", "eksik") and (
            len(quote) < 10 or fuzz.partial_ratio(quote, source) < 85
        ):
            result = "kanit_yok"
        else:
            notes = notes.replace(fix.eski_metin, fix.yeni_metin)
            result = "uygulandi"
        log.append({**fix.model_dump(), "sonuc": result})
    return notes, log


def verify_notes(
    client: genai.Client,
    notes: str,
    transcript_text: str,
    video_title: str,
    candidate_models: list[str],
    max_retries_per_model: int = 3,
) -> tuple[str, list[dict], int, str]:
    """Notu transkripte karşı denetler. Döner: (düzeltilmiş_not, düzeltme_kaydı, deneme_sayısı, model)"""
    raw, verify_model, attempts = _call_gemini_with_retry(
        client=client,
        user_prompt=(
            f"Video Başlığı: {video_title}\n\n"
            f"=== TRANSKRİPT ===\n{transcript_text}\n\n"
            f"=== DERS NOTU ===\n{notes}\n\n"
            f"Ders notunu transkripte karşı denetle ve düzeltme listesini döndür."
        ),
        system_instruction=VERIFY_SYSTEM_PROMPT + term_list_for(transcript_text),
        candidate_models=candidate_models,
        max_retries_per_model=max_retries_per_model,
        response_schema=NoteReview,
    )
    fixed, log = apply_note_fixes(notes, NoteReview.model_validate_json(raw).duzeltmeler, transcript_text)
    return fixed, log, attempts, verify_model


def with_slides(transcript: str, slides_text: str) -> str:
    """Kaynağa, konuşmada geçmeyebilecek ekran içeriğini ekler."""
    return f"{transcript}\n\n=== EKRAN İÇERİĞİ ===\n{slides_text}" if slides_text.strip() else transcript


def candidate_models_for(model_name: str | None = None) -> list[str]:
    if PIN_MODEL:
        return [model_name or os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")]
    return list(dict.fromkeys([
        model_name or os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        "gemini-3.5-flash-lite",
        "gemini-3.6-flash",
        "gemini-3.7-flash",
        "gemini-3.8-flash",
        "gemini-3.5-flash",
        "gemini-3.1-flash-lite",
    ]))


def generate_study_notes_with_meta(
    transcript_text: str,
    video_title: str = "",
    model_name: str | None = None,
    max_words_per_chunk: int = DEFAULT_MAX_WORDS_PER_CHUNK,
    max_retries_per_model: int = 3,
    verify: bool = True,
    slides_text: str = "",
    general_fixer: bool = False,
    frames: list[tuple[int, bytes]] | None = None,
) -> tuple[str, dict]:
    """
    Whisper transkriptini Gemini'ye göndererek ders notu ve çağrı meta verisini döndürür.
    Uzun videolarda transkripti chunk'lara bölüp map-reduce şeklinde birleştirir.
    general_fixer: terim listesi kullanılmaz, not src/fixer.py ile denetlenir.
    frames: general_fixer denetiminin bakacağı ekran kareleri [(saniye, jpeg)].
    """
    term_list = (lambda _: "") if general_fixer else term_list_for
    if model_name is None:
        model_name = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

    client = _get_client()

    candidate_models = candidate_models_for(model_name)

    t0 = time.time()
    chunks = split_text_into_chunks(transcript_text, max_words=max_words_per_chunk)
    total_attempts = 0
    model_used = model_name

    if len(chunks) == 1:
        user_prompt = (
            f"Video / Toplantı Başlığı: {video_title}\n\n"
            f"Aşağıda konuşmanın Whisper tarafından çıkarılmış tam transkripti bulunmaktadır:\n"
            f"----------------------------------------\n"
            f"{with_slides(chunks[0], slides_text)}\n"
            f"----------------------------------------\n\n"
            f"Lütfen yukarıdaki transkripti analiz ederek yönergeye uygun Türkçe ders notunu oluştur."
        )
        notes_text, model_used, total_attempts = _call_gemini_with_retry(
            client=client,
            user_prompt=user_prompt,
            system_instruction=SYSTEM_PROMPT + term_list(transcript_text),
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
                system_instruction=CHUNK_SYSTEM_PROMPT + term_list(chunk),
                candidate_models=candidate_models,
                max_retries_per_model=max_retries_per_model,
            )
            total_attempts += part_attempts
            partial_notes.append(f"### Bölüm {idx}\n{part_text}")

        merge_prompt = (
            f"Video / Toplantı Başlığı: {video_title}\n\n"
            f"Aşağıda {len(chunks)} bölümden çıkarılmış detaylı ara ders notları bulunmaktadır:\n"
            f"----------------------------------------\n"
            + with_slides("\n\n".join(partial_notes), slides_text)
            + "\n----------------------------------------\n\n"
            f"Lütfen bu ara notları tekrarlardan arındırarak bütünleşik, yönergeye uygun tek bir Türkçe ders notu haline getir."
        )
        notes_text, model_used, merge_attempts = _call_gemini_with_retry(
            client=client,
            user_prompt=merge_prompt,
            system_instruction=MERGE_SYSTEM_PROMPT + term_list(transcript_text),
            candidate_models=candidate_models,
            max_retries_per_model=max_retries_per_model,
        )
        total_attempts += merge_attempts

    fixes: list[dict] = []
    verify_status = "kapali"
    verify_model = None
    if verify:
        try:
            if general_fixer:
                from src.fixer import fix_notes

                notes_text, fix_meta = fix_notes(notes_text, transcript_text, video_title, slides_text, model_name, frames)
                fixes, verify_attempts, verify_model = fix_meta["fixes"], fix_meta["attempts"], fix_meta["model"]
            else:
                notes_text, fixes, verify_attempts, verify_model = verify_notes(
                    client, notes_text, with_slides(transcript_text, slides_text), video_title, candidate_models, max_retries_per_model,
                )
            total_attempts += verify_attempts
            # Not denetlendi ama dil geçişi yapılamadıysa rapor bunu göstersin
            verify_status = "dil_hata" if general_fixer and fix_meta["language_status"] == "hata" else "ok"
        except Exception as e:
            # Denetim başarısız olursa taslak not korunur
            verify_status = "hata"
            logger.warning(f"[Gemini] Not denetimi yapılamadı, taslak korunuyor: {e}")

    meta = {
        "verify_status": verify_status,
        "verify_model": verify_model,
        "verify_fixes": fixes,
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
    slides_text: str = "",
    general_fixer: bool = False,
    frames: list[tuple[int, bytes]] | None = None,
) -> str:
    """Geriye dönük uyumlu arayüz: yalnızca üretilen ders notu metnini döndürür."""
    notes_text, _ = generate_study_notes_with_meta(
        transcript_text=transcript_text,
        video_title=video_title,
        model_name=model_name,
        slides_text=slides_text,
        general_fixer=general_fixer,
        frames=frames,
    )
    return notes_text
