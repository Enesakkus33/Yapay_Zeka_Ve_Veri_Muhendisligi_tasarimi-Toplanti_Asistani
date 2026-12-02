"""Metrikler: WER, terim doğruluğu, ROUGE-L, görev F1, kaynak bağlama oranı,
ve ölçeklenebilir ASR / Ders Notu / Altyazı karşılaştırma metrikleri."""

import re
from collections import Counter
from difflib import SequenceMatcher

EXPECTED_NOTE_SECTIONS = [
    ("genel_ozet", r"##\s*[^\n]*genel\s+özet"),
    ("ana_basliklar", r"##\s*[^\n]*işlenen\s+ana\s+başlıklar"),
    ("kapsamli_notlar", r"##\s*[^\n]*kapsamlı\s+notlar"),
    ("anahtar_kavramlar", r"##\s*[^\n]*anahtar\s+kavramlar"),
    ("sinav_sorulari", r"##\s*[^\n]*(?:sınav|mülakat)\s+soruları"),
    ("sonraki_adimlar", r"##\s*[^\n]*sonraki\s+adımlar"),
]


def norm(t: str) -> list[str]:
    return re.sub(r"[^\w\s]", "", t.lower().replace("İ", "i").replace("I", "ı")).split()


def strip_timestamps(text: str) -> str:
    return re.sub(r"\[\d{1,2}:\d{2}(?::\d{2})?\]\s*", "", text)


def _levenshtein_2row(a: list[str], b: list[str]) -> int:
    """O(min(N, M)) bellek kullanan Levenshtein mesafesi."""
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        curr = [i] + [0] * len(b)
        for j, cb in enumerate(b, start=1):
            if ca == cb:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
        prev = curr
    return prev[-1]


def wer(ref: str, hyp: str) -> float:
    r_tokens = norm(ref)
    h_tokens = norm(hyp)
    if not r_tokens:
        return 0.0 if not h_tokens else 1.0

    try:
        import jiwer
        return float(jiwer.wer(" ".join(r_tokens), " ".join(h_tokens)))
    except ImportError:
        pass

    try:
        from rapidfuzz.distance import Levenshtein
        return float(Levenshtein.distance(r_tokens, h_tokens) / len(r_tokens))
    except Exception:
        pass

    # Çok uzun metinlerde saf Python DP'nin saniyelerce sürmesini önlemek için bloklu yaklaşım
    if len(r_tokens) * len(h_tokens) > 900_000:
        block = 300
        total_dist = 0
        ratio = len(h_tokens) / max(1, len(r_tokens))
        for start in range(0, len(r_tokens), block):
            r_blk = r_tokens[start:start + block]
            h_start = int(round(start * ratio))
            h_end = int(round((start + block) * ratio))
            h_blk = h_tokens[h_start:h_end]
            total_dist += _levenshtein_2row(r_blk, h_blk)
        return total_dist / len(r_tokens)

    return _levenshtein_2row(r_tokens, h_tokens) / len(r_tokens)


def term_accuracy(ref: str, hyp: str, glossary: list[str]) -> float | None:
    r, h = " ".join(norm(ref)), " ".join(norm(hyp))
    terms = [g.lower() for g in glossary if g.lower() in r]
    return sum(t in h for t in terms) / len(terms) if terms else None


def rouge_l(ref: str, hyp: str) -> float:
    a, b = norm(ref), norm(hyp)
    if not a or not b:
        return 0.0

    # Çok uzun çiftlerde SequenceMatcher blok eşleştirme hızı korur
    if len(a) * len(b) > 900_000:
        lcs = sum(block.size for block in SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
    else:
        if len(a) < len(b):
            short, long_ = a, b
        else:
            short, long_ = b, a
        prev = [0] * (len(short) + 1)
        for token in long_:
            curr = [0] * (len(short) + 1)
            for j, st in enumerate(short, start=1):
                curr[j] = prev[j - 1] + 1 if token == st else max(prev[j], curr[j - 1])
            prev = curr
        lcs = prev[-1]

    if lcs == 0:
        return 0.0
    p, r = lcs / len(b), lcs / len(a)
    return 2 * p * r / (p + r)


def task_f1(gold: list[dict], pred: list[dict], strict: bool = False, thr: float = 0.45):
    used, tp = set(), 0
    for g in gold:
        for k, p in enumerate(pred):
            if k in used:
                continue
            sim = SequenceMatcher(None, " ".join(norm(g["task"])), " ".join(norm(p["task"]))).ratio()
            ok = sim >= thr or set(norm(g["task"])) & set(norm(p["task"])) >= set(norm(g["task"]))
            if ok and strict:
                ok = g["assignee"] == p["assignee"] and g["due"] == p["due"]
            if ok:
                used.add(k)
                tp += 1
                break
    prec = tp / len(pred) if pred else 0
    rec = tp / len(gold) if gold else 0
    return 0 if tp == 0 else 2 * prec * rec / (prec + rec)


def source_link_rate(pred: list[dict]) -> float:
    return sum(bool(t.get("source")) and t.get("verified", False) for t in pred) / len(pred) if pred else 0.0


def repetition_ratio(segments: list[dict], full_text: str = "") -> float:
    """
    Whisper halüsinasyon döngülerini tespit etmek için ardışık segment tekrarlarını
    ve 4-gram tekrar yoğunluğunu ölçer (0.0 = tekrar yok, 1.0 = tamamen tekrar).
    """
    texts = [" ".join(norm(s.get("text", ""))) for s in segments if s.get("text", "").strip()]
    if len(texts) >= 2:
        consec_dups = sum(1 for i in range(1, len(texts)) if texts[i] == texts[i - 1] and len(texts[i]) > 3)
        seg_dup_rate = consec_dups / (len(texts) - 1)
    else:
        seg_dup_rate = 0.0

    tokens = norm(strip_timestamps(full_text)) if full_text else [w for t in texts for w in t.split()]
    if len(tokens) >= 12:
        ngrams = [tuple(tokens[i:i + 4]) for i in range(len(tokens) - 3)]
        counts = Counter(ngrams)
        excess = sum(c - 1 for c in counts.values() if c >= 3)
        ngram_rep_rate = excess / max(1, len(ngrams))
    else:
        ngram_rep_rate = 0.0

    return round(max(seg_dup_rate, ngram_rep_rate), 4)


def asr_quality_metrics(segments: list[dict], duration_sec: float, asr_time_sec: float) -> dict:
    """50+ video ölçeğinde referanssız ASR kalite ve hız metrikleri üretir."""
    clean_words = sum(len(norm(s.get("text", ""))) for s in segments)
    dur_min = duration_sec / 60.0 if duration_sec > 0 else 0.0
    words_per_min = (clean_words / dur_min) if dur_min > 0 else 0.0

    logprobs = [s["avg_logprob"] for s in segments if "avg_logprob" in s]
    no_speeches = [s["no_speech_prob"] for s in segments if "no_speech_prob" in s]
    low_confs = [s.get("low_conf", False) for s in segments]

    rtf = (asr_time_sec / duration_sec) if duration_sec > 0 else None
    time_per_10min = (rtf * 600.0) if rtf is not None else None

    return {
        "segment_count": len(segments),
        "transcript_words": clean_words,
        "words_per_min": round(words_per_min, 1),
        "avg_logprob": round(sum(logprobs) / len(logprobs), 4) if logprobs else None,
        "avg_no_speech_prob": round(sum(no_speeches) / len(no_speeches), 4) if no_speeches else None,
        "low_conf_ratio": round(sum(bool(x) for x in low_confs) / len(low_confs), 4) if low_confs else 0.0,
        "repetition_ratio": repetition_ratio(segments),
        "asr_time_sec": round(asr_time_sec, 2),
        "rtf": round(rtf, 4) if rtf is not None else None,
        "time_per_10min_sec": round(time_per_10min, 2) if time_per_10min is not None else None,
    }


def _extract_summary_section(notes_text: str) -> str:
    m = re.search(r"##\s*[^\n]*genel\s+özet\s*\n(.*?)(?=\n##\s|\Z)", notes_text, flags=re.I | re.S)
    return m.group(1).strip() if m else notes_text[:800]


def notes_quality_metrics(transcript_text: str, notes_text: str) -> dict:
    """
    Üretilen ders notunun yapısal bütünlüğünü, sıkıştırma oranını,
    özet kapsamasını ve transkripte dayalılık (grounding) oranını hesaplar.
    """
    clean_tx = strip_timestamps(transcript_text)
    tx_norm_str = " ".join(norm(clean_tx))
    tx_word_set = set(tx_norm_str.split())
    tx_words = len(tx_norm_str.split())
    notes_words = len(norm(notes_text))

    present = []
    missing = []
    for name, pat in EXPECTED_NOTE_SECTIONS:
        if re.search(pat, notes_text, flags=re.I):
            present.append(name)
        else:
            missing.append(name)

    section_completeness = len(present) / len(EXPECTED_NOTE_SECTIONS)

    # Notlardaki kalın (**terim**) veya kod (`terim`) ifadelerinin transkriptte doğrulanması
    candidates = re.findall(r"\*\*([^*]{2,60})\*\*|`([^`]{2,60})`", notes_text)
    extracted_terms = []
    for a, b in candidates:
        term = (a or b).strip()
        tokens = norm(term)
        if 1 <= len(tokens) <= 5:
            extracted_terms.append(tokens)

    # Tekrar eden terimleri birleştir
    unique_terms = []
    seen = set()
    for t in extracted_terms:
        key = " ".join(t)
        if key and key not in seen:
            seen.add(key)
            unique_terms.append(t)

    grounded = 0
    for t_tokens in unique_terms:
        phrase = " ".join(t_tokens)
        if phrase in tx_norm_str:
            grounded += 1
        else:
            # Türkçe eklerden dolayı kök/önek eşleşmesi veya token örtüşmesi kontrolü
            matched_tokens = sum(
                1 for tok in t_tokens
                if tok in tx_word_set or (len(tok) >= 4 and any(w.startswith(tok[:4]) for w in tx_word_set))
            )
            if matched_tokens / len(t_tokens) >= 0.6:
                grounded += 1

    grounding_rate = (grounded / len(unique_terms)) if unique_terms else None
    summary_section = _extract_summary_section(notes_text)
    # Özet ROUGE-L (özet ile transkript arası kelime örtüşmesi)
    summary_rouge_l = rouge_l(clean_tx, summary_section) if clean_tx and summary_section else 0.0

    return {
        "notes_words": notes_words,
        "compression_ratio": round(notes_words / max(1, tx_words), 4),
        "section_completeness": round(section_completeness, 4),
        "missing_sections": missing,
        "key_terms_checked": len(unique_terms),
        "grounding_rate": round(grounding_rate, 4) if grounding_rate is not None else None,
        "summary_rouge_l": round(summary_rouge_l, 4),
    }


def caption_comparison_metrics(
    caption_text: str,
    transcript_text: str,
    glossary: list[str] | None = None,
) -> dict:
    """YouTube altyazısı mevcutsa Whisper transkripti ile WER ve ROUGE-L karşılaştırması yapar."""
    clean_hyp = strip_timestamps(transcript_text)
    cap_words = len(norm(caption_text))
    hyp_words = len(norm(clean_hyp))
    res = {
        "caption_words": cap_words,
        "caption_wer": round(wer(caption_text, clean_hyp), 4),
        "caption_rouge_l": round(rouge_l(caption_text, clean_hyp), 4),
        "caption_word_ratio": round(hyp_words / max(1, cap_words), 4),
    }
    if glossary:
        acc = term_accuracy(caption_text, clean_hyp, glossary)
        res["caption_term_acc"] = round(acc, 4) if acc is not None else None
    return res
