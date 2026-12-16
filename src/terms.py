"""Sözlük tabanlı bulanık terim düzeltme (LLM'siz baseline)."""

import re

try:
    from rapidfuzz import fuzz, process

    def _match(chunk: str, candidates: list[str], threshold: int):
        hit = process.extractOne(chunk.lower(), candidates, scorer=fuzz.ratio)
        return (hit[0], hit[1]) if hit and hit[1] >= threshold else None
except ImportError:
    from difflib import SequenceMatcher

    def _match(chunk: str, candidates: list[str], threshold: int):
        best_cand, best_score = None, 0.0
        low = chunk.lower()
        for c in candidates:
            score = SequenceMatcher(None, low, c).ratio() * 100
            if score > best_score:
                best_cand, best_score = c, score
        return (best_cand, best_score) if best_score >= threshold else None

_STOPWORDS = {
    "a", "an", "the", "in", "on", "at", "to", "of", "for", "by", "with", "as",
    "is", "are", "was", "were", "be", "and", "or", "if", "so", "it", "this",
    "that", "from", "into", "over", "under", "not",
    "ve", "ile", "bir", "bu", "şu", "o", "da", "de", "ki", "mi", "mı", "için",
}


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
            if hit:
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
