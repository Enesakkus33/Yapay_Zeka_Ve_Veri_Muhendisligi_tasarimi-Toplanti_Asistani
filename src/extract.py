"""Görev çıkarımı + özet + önceliklendirme (kural tabanlı, yalnızca LLM ve melez).
Varsayılan: kural tabanlı (çevrimdışı). GEMINI_API_KEY veya GROQ_API_KEY varsa --llm ile LLM kullanılır."""
import os
import re
import json
import time
from datetime import date
from difflib import SequenceMatcher

try:
    from src.dates import resolve
except ImportError:
    from dates import resolve

try:
    from src.evaluate import norm as _norm_tokens
except ImportError:
    from evaluate import norm as _norm_tokens

ACTION = re.compile(
    r"(acak|ecek|acağım|eceğim|malı|meli|halledecek|hazırlayacak|tamamlayacak|bitirecek|düzeltmemiz|"
    r"will|shall|must|should|need to|prepare|complete|deploy|finish|fix|resolve|set up)",
    re.I,
)
URGENT = re.compile(
    r"(acil|hemen|kritik|bugün|öncelikli|urgent|critical|today|asap|immediately|priority)",
    re.I,
)
SPLIT = re.compile(r"(?<=[.!?])\s+")

_PRIORITY_RANK = {"Düşük": 0, "Orta": 1, "Yüksek": 2}
_RANK_TO_PRIORITY = {0: "Düşük", 1: "Orta", 2: "Yüksek"}


def sentences(text: str) -> list[str]:
    return [s.strip() for s in SPLIT.split(text) if s.strip()]


def _rule_priority(source_text: str, due_iso: str | None, meeting: date) -> str:
    if URGENT.search(source_text):
        return "Yüksek"
    if due_iso:
        try:
            delta_days = (date.fromisoformat(due_iso) - meeting).days
            if delta_days <= 0:
                return "Yüksek"
        except Exception:
            pass
        return "Orta"
    return "Düşük"


def _normalize_priority_label(raw: str | None) -> str:
    if not raw:
        return "Düşük"
    low = str(raw).strip().lower()
    if any(k in low for k in ("yüksek", "high", "kritik", "acil")):
        return "Yüksek"
    if any(k in low for k in ("orta", "medium", "normal")):
        return "Orta"
    return "Düşük"


def _hybrid_priority(llm_pri: str | None, source_text: str, due_iso: str | None, meeting: date) -> str:
    """Kural tabanlı aciliyet/tarih sinyali ile LLM önceliğini birleştirir."""
    rule_p = _rule_priority(source_text, due_iso, meeting)
    llm_p = _normalize_priority_label(llm_pri)
    if URGENT.search(source_text):
        return "Yüksek"
    combined = int((_PRIORITY_RANK[rule_p] + _PRIORITY_RANK[llm_p]) / 2.0)
    return _RANK_TO_PRIORITY[min(2, max(0, combined))]


def _verify_and_ground_source(source: str, text: str) -> tuple[bool, str]:
    """
    LLM'in döndürdüğü kaynak cümleyi transkriptle doğrular.
    Küçük noktalama/büyük-küçük harf farklarına toleranslıdır; halüsinasyonu yakalar.
    """
    src = (source or "").strip()
    if not src:
        return False, ""
    if src in text:
        return True, src

    src_norm = " ".join(_norm_tokens(src))
    text_norm = " ".join(_norm_tokens(text))
    if src_norm and len(src_norm.split()) >= 3 and src_norm in text_norm:
        return True, src

    best_sent, best_ratio = src, 0.0
    for sent in sentences(text):
        r = SequenceMatcher(None, src_norm, " ".join(_norm_tokens(sent))).ratio()
        if r > best_ratio:
            best_ratio = r
            best_sent = sent
    if best_ratio >= 0.80:
        return True, best_sent
    return False, src


def _call_llm_text(prompt: str) -> str:
    if os.getenv("GEMINI_API_KEY"):
        from google import genai
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        models = list(dict.fromkeys([
            os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
            "gemini-3.5-flash-lite",
            "gemini-3.6-flash",
            "gemini-3.7-flash",
            "gemini-3.5-flash",
        ]))
        last_err = None
        for m in models:
            for retry in range(2):
                try:
                    resp = client.models.generate_content(model=m, contents=prompt)
                    if resp.text and resp.text.strip():
                        return resp.text.strip()
                except Exception as e:
                    last_err = e
                    time.sleep(1.5 * (retry + 1))
        raise last_err or RuntimeError("Gemini yanıt üretemedi")

    if os.getenv("GROQ_API_KEY"):
        import requests
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}"},
            json={
                "model": os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
                "temperature": 0,
                "messages": [{"role": "user", "content": prompt}],
            },
            timeout=60,
        )
        if r.status_code != 200:
            raise RuntimeError(f"Groq hatası {r.status_code}: {r.text}")
        return r.json()["choices"][0]["message"]["content"]

    raise EnvironmentError("GEMINI_API_KEY veya GROQ_API_KEY bulunamadı.")


def rule_tasks(text: str, meeting: date, participants: list[str]):
    sents, tasks = sentences(text), []
    for s in sents:
        if not ACTION.search(s):
            continue
        own = next((p for p in participants if p.lower() in s.lower()), None)
        if own is None:
            own = "atanmadı"
        due = resolve(s, meeting)
        due_iso = due.isoformat() if due else None
        pri = _rule_priority(s, due_iso, meeting)
        tasks.append({
            "task": s,
            "assignee": own,
            "due": due_iso,
            "priority": pri,
            "source": s,
            "verified": True,
        })
    return tasks


def llm_tasks(
    text: str,
    meeting: date,
    participants: list[str],
    priority_mode: str = "hybrid",
):
    """
    priority_mode: 'hybrid' (varsayılan, melez), 'llm' (yalnızca LLM), 'rule' (yalnızca kural).
    """
    prompt = (
        f"Toplantı tarihi: {meeting}. Katılımcılar: {', '.join(participants) if participants else 'Belirtilmedi'}.\n"
        "Transkriptten yalnızca açıkça geçen aksiyon/görev maddelerini JSON dizisi olarak çıkar. Her öğe şu alanları içersin:\n"
        "- task: kısa ve net görev tanımı\n"
        "- assignee: sorumlu kişi adı (açıkça söylenmemişse 'atanmadı')\n"
        "- due: YYYY-MM-DD formatında tarih veya null\n"
        "- priority: 'Yüksek', 'Orta' veya 'Düşük'\n"
        "- source: transkriptten BİREBİR kopyalanmış kaynak cümle\n"
        "Sadece geçerli bir JSON dizisi döndür.\n\n" + text
    )

    try:
        raw = _call_llm_text(prompt)
    except EnvironmentError:
        return rule_tasks(text, meeting, participants)

    clean_json = re.sub(r"^```json|^```|```$", "", raw.strip(), flags=re.MULTILINE).strip()
    try:
        tasks = json.loads(clean_json)
        if not isinstance(tasks, list):
            raise ValueError("JSON list değil")
    except Exception:
        return rule_tasks(text, meeting, participants)

    for t in tasks:
        verified, grounded_src = _verify_and_ground_source(t.get("source", ""), text)
        t["verified"] = verified
        if grounded_src:
            t["source"] = grounded_src
        d = resolve(t.get("source", ""), meeting)
        if d:
            t["due"] = d.isoformat()
        if priority_mode == "llm":
            t["priority"] = _normalize_priority_label(t.get("priority"))
        elif priority_mode == "rule":
            t["priority"] = _rule_priority(t.get("source", ""), t.get("due"), meeting)
        else:
            t["priority"] = _hybrid_priority(t.get("priority"), t.get("source", ""), t.get("due"), meeting)
    return tasks


def summarize(text: str, n: int = 3) -> str:
    """Baseline özet: ilk n görev/karar içeren cümle (extractive)."""
    s = [x for x in sentences(text) if ACTION.search(x)]
    return " ".join(s[:n]) if s else " ".join(sentences(text)[:n])


def llm_summarize(text: str, language: str = "tr") -> str:
    """Toplantı/konuşma transkriptinden kısa ve özlü tek-dilli özet üretir."""
    if language == "en":
        prompt = (
            "Summarize the following transcript concisely in 3-5 sentences in English, "
            "preserving key technical terms, decisions, assignees, and deadlines.\n\n" + text
        )
    else:
        prompt = (
            "Aşağıdaki toplantı/konuşma transkriptini yalnızca metindeki bilgilere sadık kalarak "
            "Türkçe 3-5 cümlelik net bir özet halinde yaz; alınan kararları, sorumluları ve tarihleri koru.\n\n" + text
        )
    try:
        return _call_llm_text(prompt)
    except Exception:
        return summarize(text)
