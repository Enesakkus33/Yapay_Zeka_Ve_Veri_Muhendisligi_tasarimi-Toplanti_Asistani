"""Metrikler: WER, CER, terim doğruluğu, ROUGE-1/2/L, görev F1 (gevşek + sıkı),
önceliklendirme doğruluğu/F1, kaynak bağlama oranı, anlamsal benzerlik ve
ASR / Ders Notu / Altyazı karşılaştırma metrikleri."""

import re
from collections import Counter
from difflib import SequenceMatcher

from rapidfuzz import fuzz
from rapidfuzz.distance import LCSseq, Levenshtein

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
    # shortcut: ı/i ayrımı yok sayılır (İngilizce "In" ile "in" eşleşsin diye); Türkçe ı/i hataları ayrıca ölçülecekse dil parametresi ekle
    cleaned = t.replace("İ", "i").lower().replace("ı", "i")
    # Tire boşluk sayılır ("p-value" == "p value"), diğer noktalama silinir
    return re.sub(r"[^\w\s]", "", re.sub(r"[-–—]", " ", cleaned)).split()


def strip_timestamps(text: str) -> str:
    return re.sub(r"\[\d{1,2}:\d{2}(?::\d{2})?\]\s*", "", text)


def _error_rate(ref, hyp) -> float:
    if not ref:
        return 0.0 if not hyp else 1.0
    return Levenshtein.distance(ref, hyp) / len(ref)


def wer(ref: str, hyp: str) -> float:
    return _error_rate(norm(ref), norm(hyp))


def cer(ref: str, hyp: str) -> float:
    """Karakter Hata Oranı (Character Error Rate)."""
    return _error_rate(" ".join(norm(ref)), " ".join(norm(hyp)))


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


def term_occurrence_counts(ref: str, hyp: str, glossary: list[str]) -> dict:
    """Terim geçiş sayıları. term_accuracy hatalı eklemeleri görmez; kesinlik bu sayılardan hesaplanır."""
    r_norm, h_norm = " ".join(norm(ref)), " ".join(norm(hyp))
    matched = in_ref = in_hyp = 0
    for key in {" ".join(norm(g)) for g in glossary} - {""}:
        pat = re.compile(rf"(?<!\w){re.escape(key)}(?!\w)")
        r, h = len(pat.findall(r_norm)), len(pat.findall(h_norm))
        matched, in_ref, in_hyp = matched + min(r, h), in_ref + r, in_hyp + h
    return {"matched": matched, "ref": in_ref, "hyp": in_hyp}


def term_accuracy(ref: str, hyp: str, glossary: list[str]) -> float | None:
    return term_accuracy_detail(ref, hyp, glossary)["term_acc"]


def rouge_l_components(ref: str, hyp: str) -> dict:
    a, b = norm(ref), norm(hyp)
    if not a or not b:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}

    lcs = LCSseq.similarity(a, b)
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


def topic_coverage(notes_text: str, min_words: int = 15) -> dict:
    """
    "İşlenen Ana Başlıklar" listesindeki her konunun "Kapsamlı Notlar" altında en az min_words kelimelik
    bir bölümde işlenip işlenmediğini ölçer. Eşleşme sözcükseldir: listeye hiç alınmayan konuyu göremez,
    bambaşka sözcüklerle anlatılan konuyu eksik sayabilir.
    """
    def section(name: str) -> str:
        m = re.search(rf"^##\s[^\n]*{name}[^\n]*\n(.*?)(?=^##\s|\Z)", notes_text, flags=re.I | re.S | re.M)
        return m.group(1) if m else ""

    topics = [" ".join(norm(t)) for t in re.findall(r"^(?:\d+[.)]|[-*])\s+(.+)$", section("işlenen ana başlıklar"), flags=re.M)]
    parts = re.split(r"^#{3,4}\s+(.+)$", section("kapsamlı notlar"), flags=re.M)
    bodies = [(" ".join(norm(h)), norm(b)) for h, b in zip(parts[1::2], parts[2::2]) if len(norm(b)) >= min_words]

    def covered(topic: str) -> bool:
        # Türkçe ekler nedeniyle sözcükler ilk 5 harfleriyle karşılaştırılır
        stems = {w[:5] for w in topic.split() if len(w) >= 4}
        return any(
            fuzz.token_set_ratio(topic, h) >= 70
            or (stems and len(stems & {w[:5] for w in h.split() + b}) / len(stems) >= 0.75)
            for h, b in bodies
        )

    missing = [t for t in topics if not covered(t)]
    return {
        "topics_listed": len(topics),
        "topic_coverage": round(1 - len(missing) / len(topics), 4) if topics else None,
        "missing_topics": missing,
    }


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
        **topic_coverage(notes_text),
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
        for tag, hyp in (("raw", clean_hyp), ("fixed", fixed_hyp)):
            c = term_occurrence_counts(caption_text, hyp, glossary)
            res[f"term_occ_matched_{tag}"], res[f"term_occ_hyp_{tag}"] = c["matched"], c["hyp"]
            res["term_occ_ref"] = c["ref"]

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
