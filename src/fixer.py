"""
fixer.py
--------
Alandan bağımsız, genel hata çözücü. Sözlük, terim listesi, benzerlik eşiği veya hata türüne özel kural içermez.
Transkript ve ders notu için aynı iki aşama çalışır:
1. Öneri: model, metni bölüm bölüm tarar; bütün metni ve kaynakları (başlık, açıklama, ekran içeriği, transkript)
   görerek hatalı satırların düzeltilmiş halini önerir.
2. Hakem: notta iki ayrı çağrı her öneriyi kaynaklara ve ekran karelerine bakarak değerlendirir; ikisi de kabul ederse uygulanır. Transkriptte karar sese
   dayanır ve her kelime farkı ayrı değerlendirilir:
   a. Whisper, eski ve yeni halin kayda uyma olasılığını yerelde hesaplar; sese belirgin biçimde uymayan elenir.
   b. Model kaydı kör dinler: hangisinin öneri olduğunu bilmeden iki halden birini, A/B sırası çevrilerek iki kez seçer.
      En az bir kez seçilen fark uygulanır.
Transkriptte ayrıca, atlanan sözler için ses farklı pencere sınırlarıyla ikinci kez dökülür; fazladan duyulan sözler
aynı kör dinlemeden geçer. Not, içerik denetiminden sonra aynı öneri/hakem aşamalarıyla bir de dil denetiminden geçer.
Kod yalnızca kabul edilen değişikliği yerine koyar; neyin hata olduğuna karar vermez.
"""

import difflib
import json
import logging
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from typing import Literal, NamedTuple

from google.genai import types
from pydantic import BaseModel

logger = logging.getLogger(__name__)

# Uzun metin tek geçişte yüzeysel taranıyor; her çağrı metnin yalnızca bir bölümünü denetler
LINES_PER_PASS = 30
PARALLEL_CALLS = 3
CLIPS_PER_CALL = 6
# Yeni halin toplam log-olasılığı eskisinden en çok bu kadar düşük olabilir. Whisper kendi yazdığını kayırdığı için
# doğru düzeltmeler de çoğu kez biraz eksi puan alır. Değer, dört videodaki 33 etiketli düzeltmeyle belirlendi.
MIN_ACOUSTIC_GAIN = -9.0
# Whisper 30 sn'lik pencerelerin sınırında söz atlayabiliyor; ikinci döküm yarım pencere kaydırılır
SECOND_PASS_SHIFT_SEC = 15
CONTEXT_WORDS = 10

TRANSCRIPT_TASK = """METİN, bir videonun otomatik konuşma tanıma çıktısıdır. Amaç, konuşmacının gerçekte söylediği sözleri elde etmektir.
Hata: konuşma tanımanın yanlış duyduğu veya yanlış yazdığı söz. Konunun bütünü, aynı sözün metindeki diğer geçişleri ve kaynaklar doğrusunu gösterir.
Hata değildir: konuşmacının kendi dil sürçmesi, bilgi yanlışı, tekrarı, günlük konuşma biçimi; noktalama, büyük/küçük harf ve sayıların yazım biçimi. Metni güzelleştirme, çevirme, kısaltma."""

NOTES_TASK = """METİN, KAYNAKLAR içindeki dersten yazılmış Türkçe ders notudur. Amaç, notu okuyan öğrencinin derste anlatılanı doğru ve eksiksiz öğrenmesidir.
Notu iddia iddia kaynaklarla karşılaştır. Hata: kaynakla çelişen, kaynakta dayanağı olmayan ya da öğrenciyi yanlış anlamaya götüren her ifade; derste anlatılıp ya da ekranda gösterilip notta bulunmayan önemli bilgi; yarım kalmış komut, kod veya değer; o alanda kullanılmayan veya başka bir kavramı anlatan Türkçe terim.
EKRAN KARELERİ verildiyse, EKRAN İÇERİĞİ onlardan otomatik okunmuştur ve yanlış okunmuş olabilir: formül, kod ve tabloda karede görünen esastır. Karede bir kısmı kapalı ya da kesik olan formülü kaynaklar tamamlamıyorsa görünen kısmı yaz.
Hata değildir: üslup tercihi, doğru bir ifadenin başka türlü söylenebilmesi, çalışma önerileri. Eksik bilgiyi eklerken ilgili satırın metnini koruyup ardına ekle."""

LANGUAGE_TASK = """METİN, Türkçe bir ders notudur. İçeriği ayrıca denetlendi; amaç yalnızca dilinin ve biçiminin kusursuz olmasıdır.
Her satırı sözcük sözcük, harf harf oku. Hata: yanlış yazılmış ya da Türkçede bulunmayan sözcük; yanlış ek veya anlatım bozukluğu; araya karışmış başka dilden sözcük; yüklemi eksik ya da yarım kalmış cümle; çevrilmeden bırakılmış cümle parçası; nota ait olmayan etiket veya biçim kalıntısı.
Hata değildir: üslup tercihi, teknik terim ve özel adın özgün dilde yazılması, terimin parantez içindeki karşılığı, kod, komut ve ekrandan aynen alıntı. Bilgiyi değiştirme, ekleme veya çıkarma; anlamı belirsizse satıra dokunma."""

PROPOSE_PROMPT = """Sen, her alandan ders içeriğini denetleyen titiz bir editörsün. Metni baştan yazmaz, yalnızca gerçek hataları düzeltirsin.

{task}

METİN'de her satır "numara| satır metni" biçimindedir. Bütün metni bağlam olarak kullan, ama yalnızca istenen satır aralığını denetle. Aralıktaki her satırı tek tek oku; anlamı bağlama oturmayan her sözün üzerinde dur.
Hatalı her satır için:
- satir: satırın numarası.
- gerekce: neyin neden hatalı olduğu ve doğrusunun hangi kaynağa veya bağlama dayandığı.
- yeni_satir: satırın yalnızca hatası giderilmiş tam hali ("numara|" öneki hariç, biçim işaretleri dahil). Satırın geri kalanını aynen koru.
Doğrusunu bağlamdan çıkaramıyorsan satırı değiştirme. Hatasız satırları döndürme; hiç hata yoksa boş liste döndür."""

JUDGE_PROMPT = """Sen, bir editörün önerdiği düzeltmeleri bağımsız olarak değerlendiren hakemsin. Editör yanılmış olabilir.

{task}

Her öneri için önce KAYNAKLAR'a ve METİN'in bütününe bak, sonra eski_satir ile yeni_satir arasındaki farka bak; değişen sözcükler fark alanında harfi harfine verilmiştir.
kabul alanını yalnızca eski hal gerçekten hatalıysa, yeni hal doğruysa ve başka bir bilgiyi bozmuyor ya da silmiyorsa true yap. Eski hal de doğruysa ya da karar veremiyorsan false yap.
Her önerinin no değerini aynen kullanarak hepsi için karar döndür."""


LISTEN_PROMPT = """Bir videonun kısa ses kayıtları ve her kaydın iki yazıya dökümü (A ve B) verilecek. Dökümler yalnızca birkaç sözde ayrılır.
Her kayıt için önce ayrıldıkları yeri dinleyip duyulan alanına kayıtta tam olarak ne söylendiğini yaz. Sonra secim alanında duyulana uyan dökümü seç.
- Bilgi olarak doğru ya da daha düzgün görüneni değil, gerçekten söyleneni seç. Konuşmacı yanlış veya argo konuşmuş olabilir.
- İkisi de aynı okunuyorsa yazımı doğru olanı (özel adlar ve terimler dahil) seç.
- Ayırt edemiyorsan ya da ikisi de duyulana uymuyorsa "belirsiz" yaz.
Her kaydın no değerini aynen kullan."""


class Heard(BaseModel):
    no: int
    duyulan: str
    secim: Literal["A", "B", "belirsiz"]


class HeardList(BaseModel):
    kararlar: list[Heard]


class Edit(BaseModel):
    satir: int
    gerekce: str
    yeni_satir: str


class EditList(BaseModel):
    duzeltmeler: list[Edit]


class Verdict(BaseModel):
    no: int
    neden: str
    kabul: bool


class VerdictList(BaseModel):
    kararlar: list[Verdict]


class Change(NamedTuple):
    """Bir satırdaki tek kelime farkı: words[start:end] yerine yeni kelimeler."""
    line_no: int
    start: int
    end: int
    words: list[str]
    reason: str


def _restore_latex(line: str) -> str:
    """Model, JSON içinde LaTeX'in ters bölüsünü kaçırmazsa \\nu satır sonuna, \\frac sayfa sonuna dönüşür; tek satırlık alanda geri çevrilir."""
    return line.translate({8: r"\b", 9: r"\t", 10: r"\n", 12: r"\f", 13: r"\r"})


def _align(lines: list[str], line_no: int, new: str) -> int:
    """Model satır numarasını bir kaydırabiliyor; yeni hale en çok benzeyen komşu satırın numarasını döndürür."""
    near = [n for n in (line_no, line_no - 1, line_no + 1) if 1 <= n <= len(lines)]
    return max(near, key=lambda n: difflib.SequenceMatcher(None, lines[n - 1], new, autojunk=False).ratio())


def _keep_marker(old: str, new: str) -> str:
    """Model satır başındaki madde/başlık işaretini düşürebiliyor, "4. **Soru:**" gibi bir başlangıcı değiştirebiliyor; eskisini geri koyar."""
    label = r"\s*(?:[*+-]|\d+\.)\s+\*\*[^*]+:\*\*"
    old_label, new_label = re.match(label, old), re.match(label, new)
    if old_label and new_label:
        return old_label.group() + new[new_label.end():]
    marker = re.match(r"\s*(?:[*+-]|\d+\.|#+|>)\s+", old)
    return marker.group() + new.lstrip() if marker and not re.match(r"\s*(?:[*+-]|\d+\.|#+|>)\s", new) else new


def _split_stamps(text: str) -> tuple[list[str], list[str]]:
    """Zaman damgalarını satırlardan ayırır; model yalnızca söz kısmını düzenler."""
    lines, stamps = [], []
    for line in text.split("\n"):
        m = re.match(r"\[(?:\d+:)?\d+:\d\d\] ", line)
        stamps.append(m.group() if m else "")
        lines.append(line[len(stamps[-1]):])
    return lines, stamps


def _join(lines: list[str], stamps: list[str]) -> str:
    return "\n".join(stamp + line for stamp, line in zip(stamps, lines))


def _seconds(stamp: str) -> int:
    sec = 0
    for part in stamp.strip("[] ").split(":"):
        sec = sec * 60 + int(part)
    return sec


def _line_clip(audio_path: str, stamps: list[str], line_no: int) -> bytes:
    """Satırın söylendiği bölümü (iki yanında kısa payla) keser."""
    start = max(0, _seconds(stamps[line_no - 1]) - 1)
    end = _seconds(stamps[line_no]) + 2 if line_no < len(stamps) and stamps[line_no] else start + 30
    return _audio_clip(audio_path, start, end)


def _audio_clip(audio_path: str, start: float, end: float) -> bytes:
    return subprocess.run([
        "ffmpeg", "-v", "error", "-ss", str(start), "-t", str(min(end - start, 40)), "-i", str(audio_path),
        "-ac", "1", "-ar", "16000", "-b:a", "48k", "-f", "mp3", "-",
    ], check=True, capture_output=True).stdout


def apply_edits(text: str, edits: list[Edit], verdicts: dict[int, Verdict]) -> tuple[str, list[dict]]:
    """Hakemin kabul ettiği satırları yerine koyar. Döner: (yeni_metin, kayıt)"""
    lines, stamps = _split_stamps(text)
    log = []
    for no, edit in enumerate(edits):
        verdict = verdicts.get(no)
        old = lines[edit.satir - 1]
        if verdict is None:
            result = "karar_yok"
        elif not verdict.kabul:
            result = "reddedildi"
        else:
            lines[edit.satir - 1] = edit.yeni_satir
            result = "uygulandi"
        log.append({"satir": edit.satir, "eski": old, "yeni": edit.yeni_satir, "gerekce": edit.gerekce,
                    "sonuc": result, "hakem": verdict.neden if verdict else ""})
    return _join(lines, stamps), log


def _merge_verdicts(rounds: list[list[Verdict]]) -> dict[int, Verdict]:
    """Öneri ancak her turda kabul edildiyse kabul edilir; bir turda bile karar yoksa atlanır. Ret varsa gerekçesi tutulur."""
    votes = [{v.no: v for v in r} for r in rounds]
    common = set(votes[0]).intersection(*votes[1:])
    return {no: min((v[no] for v in votes), key=lambda v: v.kabul) for no in common}


def _word_changes(lines: list[str], edits: list[Edit]) -> list[Change]:
    """Satır düzeltmelerini birbirinden bağımsız kabul edilebilecek kelime farklarına ayırır."""
    changes = []
    for e in edits:
        old, new = lines[e.satir - 1].split(), e.yeni_satir.split()
        for tag, i, j, k, m in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
            if tag != "equal":
                changes.append(Change(e.satir, i, j, new[k:m], e.gerekce))
    return changes


def _word_diff(old: str, new: str) -> list[dict]:
    """Hakem tek harflik farkı satırın içinde göremeyebiliyor; değişen sözcükler ayrıca gösterilir."""
    a, b = old.split(), new.split()
    return [{"eski": " ".join(a[i:j]), "yeni": " ".join(b[k:m])}
            for tag, i, j, k, m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if tag != "equal"]


def _with_changes(line: str, changes: list[Change]) -> str:
    words = line.split()
    for c in sorted(changes, key=lambda c: c.start, reverse=True):
        words[c.start:c.end] = c.words
    return " ".join(words)


def _listen(ask, pairs: list[tuple[str, str, bytes]]) -> tuple[list[tuple[bool, str]], int]:
    """
    Hakem, hangi dökümün öneri olduğunu ve kaynakları görmeden yalnızca sese göre seçim yapar.
    pairs: (eski, yeni, mp3). Döner: her çift için (kabul, duyulan) ve deneme sayısı
    """
    def ask_batch(job: tuple[int, bool]) -> tuple[dict[int, tuple[bool, str]], int]:
        first, new_is_a = job
        batch = range(first, min(first + CLIPS_PER_CALL, len(pairs)))
        contents: list = []
        for no in batch:
            old, new, clip = pairs[no]
            a, b = (new, old) if new_is_a else (old, new)
            contents += [f"no={no}\nA: {a}\nB: {b}", types.Part.from_bytes(data=clip, mime_type="audio/mp3")]
        raw, _, attempts = ask(user_prompt=contents, system_instruction=LISTEN_PROMPT, response_schema=HeardList)
        return {h.no: (h.secim == ("A" if new_is_a else "B"), h.duyulan)
                for h in HeardList.model_validate_json(raw).kararlar if h.no in batch}, attempts

    jobs = [(first, flip) for flip in (False, True) for first in range(0, len(pairs), CLIPS_PER_CALL)]
    with ThreadPoolExecutor(PARALLEL_CALLS) as pool:
        answers = list(pool.map(ask_batch, jobs))
    result = []
    for no in range(len(pairs)):
        votes = [found[no] for found, _ in answers if no in found]
        result.append((any(ok for ok, _ in votes), votes[0][1] if votes else ""))
    return result, sum(a for _, a in answers)


def _acoustic_gains(lines: list[str], stamps: list[str], changes: list[Change], audio_path: str, language: str) -> list[float]:
    """Her farkın, satırın sese uyma log-olasılığını ne kadar değiştirdiği."""
    from faster_whisper.audio import decode_audio

    from src.extractor import acoustic_scores

    audio = decode_audio(str(audio_path))
    gains: dict[int, float] = {}
    for n in dict.fromkeys(c.line_no for c in changes):
        nos = [i for i, c in enumerate(changes) if c.line_no == n]
        start = _seconds(stamps[n - 1])
        end = _seconds(stamps[n]) + 1 if n < len(stamps) and stamps[n] else start + 30
        old, *new = acoustic_scores(audio, language, start - 0.3, end,
                                    [lines[n - 1]] + [_with_changes(lines[n - 1], [changes[i]]) for i in nos])
        gains.update({i: round(score - old, 2) for i, score in zip(nos, new)})
    return [gains[i] for i in range(len(changes))]


def _apply_heard(lines: list[str], stamps: list[str], changes: list[Change], heard: list[tuple[bool, str]]) -> tuple[str, list[dict]]:
    log = [{"satir": c.line_no, "eski": " ".join(lines[c.line_no - 1].split()[c.start:c.end]), "yeni": " ".join(c.words),
            "gerekce": c.reason, "sonuc": "uygulandi" if ok else "reddedildi", "hakem": f"duyulan: {text}"}
           for c, (ok, text) in zip(changes, heard)]
    accepted = [c for c, (ok, _) in zip(changes, heard) if ok]
    fixed = [_with_changes(line, [c for c in accepted if c.line_no == n]) if any(c.line_no == n for c in accepted) else line
             for n, line in enumerate(lines, start=1)]
    return _join(fixed, stamps), log


def _missing_words(lines: list[str], heard: list[tuple[str, float, float]]) -> list[tuple[Change, str, str, float, float]]:
    """
    İkinci dökümde fazladan sözcük bulunan yerler. heard: [(sözcük, başlangıç, bitiş)].
    Döner: [(fark, eski parça, yeni parça, başlangıç, bitiş)]; parçalar farkın çevresindeki sözcükleri de içerir.
    """
    def norm(word: str) -> str:
        return re.sub(r"\W", "", word).lower()

    # Whisper "2.4" sözcüğünü "2" ve ".4" diye bölebiliyor
    merged: list[tuple[str, float, float]] = []
    for word, start_sec, end_sec in heard:
        if merged and re.match(r"[.,]\d", word) and merged[-1][0][-1:].isdigit():
            merged[-1] = (merged[-1][0] + word, merged[-1][1], end_sec)
        else:
            merged.append((word, start_sec, end_sec))
    heard = merged

    flat = [(n, i, w) for n, line in enumerate(lines, start=1) for i, w in enumerate(line.split())]
    old, new = [norm(w) for _, _, w in flat], [norm(w) for w, _, _ in heard]
    found = []
    for tag, i, j, k, m in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        # Baştaki fark kaydırmadan gelir; bitişik/ayrı yazım farkı ve satır aşan değişiklik söz eksikliği sayılmaz
        if tag == "equal" or m - k <= j - i or i == 0 or "".join(old[i:j]) == "".join(new[k:m]):
            continue
        # Hemen yanında zaten yazılı olan söz eksik değildir; iki dökümün satır sınırında yinelenmiştir
        if i == j and new[k:m] in (old[i - (m - k):i], old[j:j + m - k]):
            continue
        line_no, pos, _ = flat[i - 1] if i == j else flat[i]
        start = pos + 1 if i == j else pos
        if i < j and flat[j - 1][0] != line_no:
            continue
        words = [w for w, _, _ in heard[k:m]]
        before, after = [w for _, _, w in flat[max(0, i - CONTEXT_WORDS):i]], [w for _, _, w in flat[j:j + CONTEXT_WORDS]]
        a, b = max(0, k - CONTEXT_WORDS), min(len(heard), m + CONTEXT_WORDS)
        found.append((Change(line_no, start, start + j - i, words, "Ses farklı pencerelerle yeniden döküldüğünde bu söz de duyuldu."),
                      " ".join(before + [w for _, _, w in flat[i:j]] + after), " ".join(before + words + after),
                      heard[a][1], heard[b - 1][2]))
    return found


def _recover_missing(ask, text: str, audio_path: str, language: str, title: str) -> tuple[str, list[dict], int]:
    """Konuşma tanımanın atladığı sözleri bulup kör dinlemeyle doğrulayarak ekler. Döner: (metin, kayıt, deneme sayısı)"""
    from src.extractor import hear_words

    lines, stamps = _split_stamps(text)
    found = _missing_words(lines, hear_words(audio_path, language, SECOND_PASS_SHIFT_SEC, title))
    if not found:
        return text, [], 0
    votes, attempts = _listen(ask, [(old, new, _audio_clip(audio_path, max(0, t0 - 1), t1 + 1)) for _, old, new, t0, t1 in found])
    fixed, log = _apply_heard(lines, stamps, [f[0] for f in found], votes)
    return fixed, log, attempts


def fix_text(text: str, sources: dict[str, str], task: str, model_name: str | None = None, audio_path: str | None = None, language: str = "en", frames: list[tuple[int, bytes]] | None = None) -> tuple[str, dict]:
    """
    Metni kaynaklara göre düzeltir. frames: ekran kareleri [(saniye, jpeg)]; öneri ve hakem aşaması bunları görür.
    Döner: (yeni_metin, {"fixes", "model", "attempts"})
    """
    from src.summarizer import _call_gemini_with_retry, _get_client, candidate_models_for

    client, models = _get_client(), candidate_models_for(model_name)
    lines, stamps = _split_stamps(text)
    context = "=== KAYNAKLAR ===\n" + "\n\n".join(
        f"--- {name} ---\n{body}" for name, body in sources.items() if body and body.strip()
    ) + "\n\n=== METİN ===\n" + "\n".join(f"{i}| {line}" for i, line in enumerate(lines, start=1))

    images: list = ["=== EKRAN KARELERİ ==="] if frames else []
    for sec, jpeg in frames or []:
        images += [f"[{sec // 60:02d}:{sec % 60:02d}]", types.Part.from_bytes(data=jpeg, mime_type="image/jpeg")]

    def propose(start: int) -> tuple[list[Edit], str, int]:
        end = min(start + LINES_PER_PASS - 1, len(lines))
        raw, model, attempts = _call_gemini_with_retry(
            client=client, user_prompt=images + [f"{context}\n\nDenetlenecek satır aralığı: {start}-{end}"],
            system_instruction=PROPOSE_PROMPT.format(task=task), candidate_models=models, response_schema=EditList,
        )
        found = []
        for e in EditList.model_validate_json(raw).duzeltmeler:
            # Model satırın gösterim önekini geri yazabiliyor
            e.yeni_satir = _restore_latex(re.sub(rf"^{e.satir}\| ?", "", e.yeni_satir))
            if start <= e.satir <= end:
                e.satir = _align(lines, e.satir, e.yeni_satir)
                e.yeni_satir = _keep_marker(lines[e.satir - 1], e.yeni_satir)
                if e.yeni_satir != lines[e.satir - 1]:
                    found.append(e)
        return found, model, attempts

    with ThreadPoolExecutor(PARALLEL_CALLS) as pool:
        parts = list(pool.map(propose, range(1, len(lines) + 1, LINES_PER_PASS)))
    # Aynı satır iki kez önerildiyse sonuncusu geçerlidir
    edits = list({e.satir: e for found, _, _ in parts for e in found}.values())
    model, attempts = parts[0][1], sum(a for _, _, a in parts)
    if not edits:
        return text, {"fixes": [], "model": model, "attempts": attempts}

    ask = partial(_call_gemini_with_retry, client=client, candidate_models=models)
    if audio_path:
        changes = _word_changes(lines, edits)
        gains = _acoustic_gains(lines, stamps, changes, audio_path, language)
        plausible = [i for i, gain in enumerate(gains) if gain >= MIN_ACOUSTIC_GAIN]
        clips = {n: _line_clip(audio_path, stamps, n) for n in {changes[i].line_no for i in plausible}}
        votes, judge_attempts = _listen(ask, [
            (lines[c.line_no - 1], _with_changes(lines[c.line_no - 1], [c]), clips[c.line_no]) for c in (changes[i] for i in plausible)])
        heard = [(False, "sese uymuyor")] * len(changes)
        for i, vote in zip(plausible, votes):
            heard[i] = vote
        fixed, log = _apply_heard(lines, stamps, changes, heard)
        for entry, gain in zip(log, gains):
            entry["akustik"] = gain
    else:
        proposals = [
            {"no": i, "satir": e.satir, "eski_satir": lines[e.satir - 1], "yeni_satir": e.yeni_satir,
             "fark": _word_diff(lines[e.satir - 1], e.yeni_satir), "gerekce": e.gerekce}
            for i, e in enumerate(edits)
        ]
        # Ekran karesi ve terim yorumunda hakem çağrıdan çağrıya değişebiliyor; değişiklik için iki bağımsız kabul gerekir
        with ThreadPoolExecutor(PARALLEL_CALLS) as pool:
            replies = list(pool.map(lambda order: ask(
                user_prompt=images + [f"{context}\n\n=== ÖNERİLER ===\n{json.dumps(order, ensure_ascii=False, indent=1)}"],
                system_instruction=JUDGE_PROMPT.format(task=task), response_schema=VerdictList,
            ), (proposals, proposals[::-1])))
        judge_attempts = sum(a for _, _, a in replies)
        verdicts = _merge_verdicts([VerdictList.model_validate_json(raw).kararlar for raw, _, _ in replies])
        fixed, log = apply_edits(text, edits, verdicts)
    logger.info(f"[Çözücü] {len(log)} öneri, {sum(f['sonuc'] == 'uygulandi' for f in log)} uygulandı")
    return fixed, {"fixes": log, "model": model, "attempts": attempts + judge_attempts}


def _tagged(fixes: list[dict], stage: str) -> list[dict]:
    return [{"asama": stage, **f} for f in fixes]


def fix_transcript(transcript: str, title: str = "", description: str = "", slides_text: str = "", model_name: str | None = None, audio_path: str | None = None, language: str = "en") -> tuple[str, dict]:
    sources = {"VİDEO BAŞLIĞI": title, "VİDEO AÇIKLAMASI": description, "EKRAN İÇERİĞİ": slides_text}
    recovered, extra = [], 0
    if audio_path:
        from src.summarizer import _call_gemini_with_retry, _get_client, candidate_models_for

        ask = partial(_call_gemini_with_retry, client=_get_client(), candidate_models=candidate_models_for(model_name))
        try:
            transcript, recovered, extra = _recover_missing(ask, transcript, audio_path, language, title)
        except Exception as e:
            # Ek geçiş başarısız olursa asıl düzeltme yine yapılır
            logger.warning(f"[Çözücü] Atlanan sözler aranamadı: {e}")
    fixed, meta = fix_text(transcript, sources, TRANSCRIPT_TASK, model_name, audio_path, language)
    return fixed, {**meta, "fixes": _tagged(recovered, "eksik_soz") + _tagged(meta["fixes"], "tanima"), "attempts": meta["attempts"] + extra}


def fix_notes(notes: str, transcript: str, title: str = "", slides_text: str = "", model_name: str | None = None, frames: list[tuple[int, bytes]] | None = None) -> tuple[str, dict]:
    sources = {"VİDEO BAŞLIĞI": title, "TRANSKRİPT": transcript, "EKRAN İÇERİĞİ": slides_text}
    checked, meta = fix_text(notes, sources, NOTES_TASK, model_name, frames=frames)
    try:
        # Tek geçiş aynı bozuk sözcüğün bir geçtiği yeri düzeltip ötekini bırakabiliyor
        fixed, lang_meta = fix_text(checked, {"VİDEO BAŞLIĞI": title}, LANGUAGE_TASK, model_name)
        fixed, again = fix_text(fixed, {"VİDEO BAŞLIĞI": title}, LANGUAGE_TASK, model_name)
        lang_meta = {**lang_meta, "fixes": lang_meta["fixes"] + again["fixes"], "attempts": lang_meta["attempts"] + again["attempts"]}
    except Exception as e:
        # Dil denetimi başarısız olursa içerik düzeltmeleri korunur
        logger.warning(f"[Çözücü] Dil denetimi yapılamadı: {e}")
        return checked, {**meta, "fixes": _tagged(meta["fixes"], "icerik"), "language_status": "hata"}
    return fixed, {**meta, "fixes": _tagged(meta["fixes"], "icerik") + _tagged(lang_meta["fixes"], "dil"),
                   "attempts": meta["attempts"] + lang_meta["attempts"], "language_status": "ok"}
