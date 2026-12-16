"""Metrikler: WER, CER, terim doğruluğu, ROUGE-1/2/L, görev F1 (gevşek + sıkı),
önceliklendirme doğruluğu/F1, kaynak bağlama oranı, anlamsal benzerlik ve
ASR / Ders Notu / Altyazı karşılaştırma metrikleri."""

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

_STRUCTURAL_BOLD_LABELS = {
    "amaç", "sonuç", "not", "örnek", "giriş", "özet", "cevap",
    "soru", "tanım", "dikkat", "ipucu", "neden", "özellik",
}


def norm(t: str) -> list[str]:
    cleaned = t.replace("İ", "i").replace("I", "ı").lower()
    return re.sub(r"[^\w\s]", "", cleaned).split()


def strip_timestamps(text: str) -> str:
    return re.sub(r"\[\d{1,2}:\d{2}(?::\d{2})?\]\s*", "", text)


def _levenshtein_2row(a: list[str] | str, b: list[str] | str) -> int:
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


def cer(ref: str, hyp: str) -> float:
    """Karakter Hata Oranı (Character Error Rate)."""
    r_str = " ".join(norm(ref))
    h_str = " ".join(norm(hyp))
    if not r_str:
        return 0.0 if not h_str else 1.0

    try:
        import jiwer
        return float(jiwer.cer(r_str, h_str))
    except ImportError:
        pass

    try:
        from rapidfuzz.distance import Levenshtein
        return float(Levenshtein.distance(r_str, h_str) / len(r_str))
    except Exception:
        pass

    if len(r_str) * len(h_str) > 900_000:
        block = 1200
        total_dist = 0
        ratio = len(h_str) / max(1, len(r_str))
        for start in range(0, len(r_str), block):
            r_blk = r_str[start:start + block]
            h_blk = h_str[int(round(start * ratio)):int(round((start + block) * ratio))]
            total_dist += _levenshtein_2row(r_blk, h_blk)
        return total_dist / len(r_str)

    return _levenshtein_2row(r_str, h_str) / len(r_str)


def _contains_term(norm_text: str, term: str) -> bool:
    t_norm = " ".join(norm(term))
    if not t_norm:
        return False
    return bool(re.search(rf"(?<!\w){re.escape(t_norm)}(?!\w)", norm_text))


def term_accuracy_detail(ref: str, hyp: str, glossary: list[str]) -> dict:
    """Referansta geçen sözlük terimlerinin hipotezde doğru yakalanma oranı."""
    r_norm = " ".join(norm(ref))
    h_norm = " ".join(norm(hyp))

    seen = set()
    ref_terms = []
    for g in glossary:
        g_clean = g.strip()
        key = " ".join(norm(g_clean))
        if not key or key in seen:
            continue
        seen.add(key)
        if _contains_term(r_norm, g_clean):
            ref_terms.append(g_clean)

    if not ref_terms:
        return {"term_acc": None, "terms_total": 0, "terms_matched": 0, "missed_terms": []}

    matched = [t for t in ref_terms if _contains_term(h_norm, t)]
    missed = [t for t in ref_terms if t not in matched]
    return {
        "term_acc": round(len(matched) / len(ref_terms), 4),
        "terms_total": len(ref_terms),
        "terms_matched": len(matched),
        "missed_terms": missed,
    }


def term_accuracy(ref: str, hyp: str, glossary: list[str]) -> float | None:
    return term_accuracy_detail(ref, hyp, glossary)["term_acc"]


def rouge_l_components(ref: str, hyp: str) -> dict:
    a, b = norm(ref), norm(hyp)
    if not a or not b:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}

    if len(a) * len(b) > 900_000:
        lcs = sum(block.size for block in SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
    else:
        short, long_ = (a, b) if len(a) < len(b) else (b, a)
        prev = [0] * (len(short) + 1)
        for token in long_:
            curr = [0] * (len(short) + 1)
            for j, st in enumerate(short, start=1):
                curr[j] = prev[j - 1] + 1 if token == st else max(prev[j], curr[j - 1])
            prev = curr
        lcs = prev[-1]

    if lcs == 0:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}
    p, r = lcs / len(b), lcs / len(a)
    f1 = 2 * p * r / (p + r)
    return {"precision": round(p, 4), "recall": round(r, 4), "f1": round(f1, 4)}


def rouge_l(ref: str, hyp: str) -> float:
    return rouge_l_components(ref, hyp)["f1"]


def rouge_n(ref: str, hyp: str, n: int = 1) -> float:
    a, b = norm(ref), norm(hyp)
    if len(a) < n or len(b) < n:
        return 0.0
    ref_ng = Counter(tuple(a[i:i + n]) for i in range(len(a) - n + 1))
    hyp_ng = Counter(tuple(b[i:i + n]) for i in range(len(b) - n + 1))
    overlap = sum((ref_ng & hyp_ng).values())
    if overlap == 0:
        return 0.0
    p = overlap / sum(hyp_ng.values())
    r = overlap / sum(ref_ng.values())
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


def priority_metrics(gold: list[dict], pred: list[dict], thr: float = 0.45) -> dict:
    """Eşleşen görevler üzerinde öncelik (Yüksek/Orta/Düşük) doğruluğu ve Macro-F1."""
    used = set()
    pairs: list[tuple[str, str]] = []
    for g in gold:
        if "priority" not in g or not g["priority"]:
            continue
        for k, p in enumerate(pred):
            if k in used:
                continue
            sim = SequenceMatcher(None, " ".join(norm(g["task"])), " ".join(norm(p["task"]))).ratio()
            ok = sim >= thr or set(norm(g["task"])) & set(norm(p["task"])) >= set(norm(g["task"]))
            if ok:
                used.add(k)
                pairs.append((str(g["priority"]).strip(), str(p.get("priority", "")).strip()))
                break

    if not pairs:
        return {"priority_acc": None, "priority_macro_f1": None, "priority_matched": 0}

    acc = sum(g == p for g, p in pairs) / len(pairs)
    labels = sorted({g for g, _ in pairs} | {p for _, p in pairs if p})
    f1s = []
    for lbl in labels:
        tp = sum(1 for g, p in pairs if g == lbl and p == lbl)
        fp = sum(1 for g, p in pairs if g != lbl and p == lbl)
        fn = sum(1 for g, p in pairs if g == lbl and p != lbl)
        if tp == 0:
            f1s.append(0.0)
        else:
            pr = tp / (tp + fp)
            rc = tp / (tp + fn)
            f1s.append(2 * pr * rc / (pr + rc))
    macro_f1 = sum(f1s) / len(f1s) if f1s else 0.0
    return {
        "priority_acc": round(acc, 4),
        "priority_macro_f1": round(macro_f1, 4),
        "priority_matched": len(pairs),
    }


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
    """Ölçeklenebilir referanssız ASR kalite ve hız metrikleri üretir."""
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


def extract_summary_section(notes_text: str) -> str:
    m = re.search(r"##\s*[^\n]*genel\s+özet\s*\n(.*?)(?=\n##\s|\Z)", notes_text, flags=re.I | re.S)
    return m.group(1).strip() if m else notes_text[:800]


def extract_notes_from_markdown(md_text: str) -> str:
    """Kaydedilmiş çıktı .md dosyasından Bölüm 2 (Ders Notları) kısmını ayıklar."""
    m = re.search(r"#\s*🎓\s*BÖLÜM\s*2:[^\n]*\n(.*?)(?=\n#\s*✅\s*BÖLÜM\s*3:|\Z)", md_text, flags=re.S)
    return m.group(1).strip() if m else md_text


def _split_term_alternatives(raw_term: str) -> list[list[str]]:
    """
    '**Machine Learning (Makine Öğrenmesi):**' gibi ifadeleri
    parantez içi alternatiflere ayırıp yapısal etiketleri eler.
    """
    cleaned = raw_term.strip().rstrip(":").strip()
    if not cleaned:
        return []
    m = re.match(r"^(.+?)\s*\(([^)]+)\)\s*$", cleaned)
    parts = [m.group(1).strip(), m.group(2).strip()] if m else [cleaned]
    alts = []
    for p in parts:
        # "Testing Data / Test Verisi" gibi "/" ayrımını da böl
        for sub in p.split("/"):
            toks = norm(sub)
            if not toks or len(toks) > 5:
                continue
            if len(toks) == 1 and toks[0] in _STRUCTURAL_BOLD_LABELS:
                continue
            if len(toks) == 2 and toks[0] in {"soru", "cevap"} and toks[1].isdigit():
                continue
            alts.append(toks)
    return alts


def _is_term_grounded(alts: list[list[str]], tx_norm_str: str, tx_word_set: set[str]) -> bool:
    for t_tokens in alts:
        phrase = " ".join(t_tokens)
        if phrase in tx_norm_str:
            return True
        matched_tokens = sum(
            1 for tok in t_tokens
            if tok in tx_word_set or (len(tok) >= 4 and any(w.startswith(tok[:4]) for w in tx_word_set))
        )
        if matched_tokens / len(t_tokens) >= 0.6:
            return True
    return False


def notes_quality_metrics(transcript_text: str, notes_text: str, transcript_lang: str = "tr") -> dict:
    """
    Üretilen ders notunun yapısal bütünlüğünü, sıkıştırma oranını,
    özet kapsamasını ve transkripte dayalılık (grounding) oranını hesaplar.
    Not: transcript_lang != 'tr' iken özet Türkçe olduğu için sözlüksel ROUGE-L
    ve sözlüksel grounding çapraz-dilli (cross-lingual) olacaktır.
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

    candidates = re.findall(r"\*\*([^*]{2,80})\*\*|`([^`]{2,80})`", notes_text)
    term_groups: list[list[list[str]]] = []
    seen = set()
    for a, b in candidates:
        raw = (a or b).strip()
        alts = _split_term_alternatives(raw)
        if not alts:
            continue
        key = "|".join(" ".join(t) for t in alts)
        if key not in seen:
            seen.add(key)
            term_groups.append(alts)

    grounded = sum(1 for alts in term_groups if _is_term_grounded(alts, tx_norm_str, tx_word_set))
    grounding_rate = (grounded / len(term_groups)) if term_groups else None

    summary_section = extract_summary_section(notes_text)
    rl_comp = rouge_l_components(clean_tx, summary_section) if clean_tx and summary_section else {"precision": 0.0, "recall": 0.0, "f1": 0.0}

    return {
        "notes_words": notes_words,
        "compression_ratio": round(notes_words / max(1, tx_words), 4),
        "section_completeness": round(section_completeness, 4),
        "missing_sections": missing,
        "key_terms_checked": len(term_groups),
        "grounding_rate": round(grounding_rate, 4) if grounding_rate is not None else None,
        "summary_rouge_l": rl_comp["f1"],
        "summary_rouge_l_precision": rl_comp["precision"],
        "is_cross_lingual": (transcript_lang.lower() != "tr"),
    }


def caption_comparison_metrics(
    caption_text: str,
    transcript_text: str,
    glossary: list[str] | None = None,
    apply_term_fix: bool = True,
) -> dict:
    """
    YouTube altyazısı mevcutsa Whisper transkripti ile WER, CER, ROUGE-L ve
    (sözlük verilmişse) ham/düzeltilmiş Terim Doğruluğu karşılaştırması yapar.
    """
    clean_hyp = strip_timestamps(transcript_text)
    fixed_hyp = clean_hyp
    if apply_term_fix and glossary:
        try:
            from src.terms import correct
        except ImportError:
            from terms import correct
        fixed_hyp = correct(clean_hyp, glossary)

    cap_words = len(norm(caption_text))
    hyp_words = len(norm(fixed_hyp))
    wer_raw = wer(caption_text, clean_hyp)
    wer_fixed = wer(caption_text, fixed_hyp)
    cer_fixed = cer(caption_text, fixed_hyp)

    res: dict = {
        "caption_words": cap_words,
        "caption_wer_raw": round(wer_raw, 4),
        "caption_wer": round(wer_fixed, 4),
        "caption_cer": round(cer_fixed, 4),
        "caption_rouge_l": round(rouge_l(caption_text, fixed_hyp), 4),
        "caption_word_ratio": round(hyp_words / max(1, cap_words), 4),
    }

    if glossary:
        raw_t = term_accuracy_detail(caption_text, clean_hyp, glossary)
        fix_t = term_accuracy_detail(caption_text, fixed_hyp, glossary)
        res["term_acc_raw"] = raw_t["term_acc"]
        res["term_acc_fixed"] = fix_t["term_acc"]
        res["terms_total"] = fix_t["terms_total"]
        res["terms_matched_fixed"] = fix_t["terms_matched"]
        res["missed_terms"] = fix_t["missed_terms"]

    return res


def semantic_similarity(
    text_a: str,
    text_b: str,
    client=None,
    model: str = "gemini-embedding-001",
    max_chars: int = 8000,
) -> float | None:
    """
    Çok dilli Gemini embedding (cosine similarity) ile anlamsal örtüşmeyi ölçer.
    İngilizce transkript <-> Türkçe özet gibi çapraz dilli çiftlerde geçerli ölçüm sağlar.
    """
    a = strip_timestamps(text_a).strip()[:max_chars]
    b = strip_timestamps(text_b).strip()[:max_chars]
    if not a or not b:
        return None
    if client is None:
        import os
        from google import genai
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            return None
        client = genai.Client(api_key=api_key)

    import time
    for attempt in range(4):
        try:
            resp = client.models.embed_content(model=model, contents=[a, b])
            v1, v2 = resp.embeddings[0].values, resp.embeddings[1].values
            dot = sum(x * y for x, y in zip(v1, v2))
            n1 = sum(x * x for x in v1) ** 0.5
            n2 = sum(y * y for y in v2) ** 0.5
            if n1 == 0 or n2 == 0:
                return None
            return round(dot / (n1 * n2), 4)
        except Exception as e:
            if "429" in str(e) and attempt < 3:
                time.sleep(2.5 * (attempt + 1))
                continue
            raise
