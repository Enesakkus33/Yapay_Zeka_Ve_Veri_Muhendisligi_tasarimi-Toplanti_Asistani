"""Sözlük tabanlı bulanık terim düzeltme (LLM'siz baseline)."""

import re

from rapidfuzz import fuzz, process

_ratio = fuzz.ratio


def _match(chunk: str, candidates: list[str], threshold: int):
    hit = process.extractOne(chunk.lower(), candidates, scorer=fuzz.ratio)
    return (hit[0], hit[1]) if hit and hit[1] >= threshold else None


_STOPWORDS = {
    "a", "an", "the", "in", "on", "at", "to", "of", "for", "by", "with", "as",
    "is", "are", "was", "were", "be", "and", "or", "if", "so", "it", "this",
    "that", "from", "into", "over", "under", "not",
    "ve", "ile", "bir", "bu", "şu", "o", "da", "de", "ki", "mi", "mı", "için",
}


def _squash(s: str) -> str:
    return re.sub(r"[\s-]", "", s)


def _stem(word: str) -> str:
    return re.sub(r"(?:ality|ing|ers|ed|er|es|s)$", "", re.sub(r"['’]s$", "", word))


def _is_false_match(chunk: str, term: str, vocab: frozenset[str] = frozenset()) -> bool:
    """Karakter benzerliği yüksek olsa da terimin yanlış yazımı olmayan dilimleri eler."""
    if _squash(chunk) == _squash(term):
        return False
    # Cümle sınırını aşan dilim terim olamaz: "regression. There"
    if re.search(r"[.!?]\s", chunk):
        return True
    c, t = re.split(r"[\s-]+", chunk), re.split(r"[\s-]+", term)
    # Çoğul biçim zaten doğrudur: "decision trees", "confusion matrices"
    if chunk in (term + "s", term + "es") or (term.endswith("ix") and chunk == term[:-2] + "ices"):
        return True
    # Terimin yalnızca bir parçası: "squared" / "R-squared", "transform" / "transformer"
    if len(c) < len(t) and (c == t[-len(c):] or c == t[:len(c)]):
        return True
    if len(c) == len(t) == 1 and term.startswith(chunk):
        return True
    # Terim zaten doğru yazılmış, yanındaki kelime yutulacak: "1-specificity", "cross-validation on"
    if len(c) > len(t) and (c[:len(t)] == t or c[-len(t):] == t):
        return True
    if len(c) == len(t):
        # Yalnızca çekim farkı var: "transformed" / "transformer", "embeddingden" / "embedding"
        if all(a == b or (len(_stem(a)) >= 4 and _stem(a) == _stem(b)) or
               (len(b) >= 4 and a.startswith(b) and len(a) - len(b) >= 2) for a, b in zip(c, t)):
            return True
        # Farklı bir sözlük terimi: "elastic regression" / "logistic regression"
        if any(a != b and a in vocab for a, b in zip(c, t)):
            return True
    # Kelimelerden biri hiç benzemiyor: "regression to" / "regression tree"
    return len(c) == len(t) and any(_ratio(a, b) < 60 for a, b in zip(c, t))


def correct(text: str, glossary: list[str], threshold: int = 85) -> str:
    if not glossary:
        return text

    words = text.split()
    if not words:
        return text

    # Sözlüğü kelime sayısına göre grupla (kısa fonksiyon kelimelerinin yutulmasını önler)
    by_len: dict[int, list[tuple[str, str]]] = {}
    compound_single: list[tuple[str, str]] = []
    seen = set()
    for g in glossary:
        g_clean = g.strip()
        g_low = g_clean.lower()
        if not g_low or g_low in seen:
            continue
        seen.add(g_low)
        wc = len(g_low.split())
        by_len.setdefault(wc, []).append((g_low, g_clean))
        if wc == 1 and len(g_low) >= 7:
            compound_single.append((g_low, g_clean))

    vocab = frozenset(w for g_low in seen for w in re.split(r"[\s-]+", g_low))
    n_max = max(by_len.keys(), default=1)
    if compound_single:
        n_max = max(n_max, 2)

    out: list[str] = []
    i = 0
    while i < len(words):
        replaced = False
        for n in range(n_max, 0, -1):
            if i + n > len(words):
                continue
            raw_slice = " ".join(words[i:i + n])
            m_trail = re.search(r"([.,!?;:)\"']+)$", raw_slice)
            trail = m_trail.group(1) if m_trail else ""
            body = raw_slice[:len(raw_slice) - len(trail)] if trail else raw_slice
            chunk = body.lstrip("\"'(")
            lead = body[:len(body) - len(chunk)]
            if not chunk:
                continue

            chunk_tokens = chunk.lower().split()
            # Çok kelimeli dilimde önce aynı kelime sayısındaki terimlere bak
            pool = list(by_len.get(n, []))
            # İki ayrı kelime olarak yazılmış bileşik terim ("stat quest" -> "StatQuest") için
            # yalnızca baş/son kelimeler stopword değilse tek kelimelik uzun terimleri de dene
            if n == 2 and compound_single and chunk_tokens[0] not in _STOPWORDS and chunk_tokens[-1] not in _STOPWORDS:
                pool.extend(compound_single)

            if not pool:
                continue

            cand_lows = [c[0] for c in pool]
            eff_thr = 95 if (n == 1 and len(chunk) <= 4) else threshold
            hit = _match(chunk, cand_lows, eff_thr)
            if hit and not _is_false_match(chunk.lower(), hit[0], vocab):
                idx = cand_lows.index(hit[0])
                canonical = pool[idx][1]
                should_case_fix = any(c.isupper() for c in canonical) and chunk != canonical
                if chunk.lower() != hit[0] or should_case_fix:
                    out.append(f"{lead}{canonical}{trail}")
                    i += n
                    replaced = True
                    break
        if not replaced:
            out.append(words[i])
            i += 1

    return " ".join(out)
