"""Makaledeki ASR ve terim düzeltme sayılarını üretir.
Çalıştırma (proje kökünden): python results/makale_analizi/analiz.py"""
import csv, importlib.util, inspect, json, re, sys
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.stats import wilcoxon
from rapidfuzz.distance import Levenshtein as L
HERE = Path(__file__).resolve().parent
sys.path.insert(0, ".")
import src.terms as v3
from src.evaluate import cer, norm, strip_timestamps, term_accuracy, term_occurrence_counts, wer
from src.playlist_eval import DEFAULT_TECH_GLOSSARY as G
def load(n):
    s = importlib.util.spec_from_file_location(n, HERE / f"{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
v1, v2 = load("terms_v1"), load("terms_v2")
P = Path("results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF")
def tracer(mod):
    c = inspect.getsource(mod.correct).replace("def correct(", "def traced(").replace("out: list[str] = []", "out: list[str] = []; log = []")
    c = c.replace('out.append(f"{lead}{canonical}{trail}")', 'out.append(f"{lead}{canonical}{trail}"); log.append((i, n, raw_slice, f"{lead}{canonical}{trail}"))').replace('return " ".join(out)', 'return " ".join(out), log')
    ns = dict(vars(mod)); exec(c, ns); return ns["traced"]
sq = lambda x: re.sub(r"[\W_]", "", x.lower())
def cat(a, b):
    x, y = sq(a), sq(b)
    if x == y: return "yazim"
    if x == "squared": return "squared"
    if x == y + "s" or x == re.sub("ix$", "ices", y): return "cogul"
    return "diger"
rows = []
R = [r for r in csv.DictReader(open(P / "metrics_table.csv", encoding="utf-8-sig")) if r["status"] == "ok"]
T = {k: tracer(m) for k, m in (("v2", v2), ("v3", v3))}
for r in R:
    v = r["video_id"]
    cap = json.load(open(P / f"captions/{v}.json", encoding="utf-8"))["text"]
    raw = strip_timestamps(json.load(open(P / f"transcripts/{v}.json", encoding="utf-8"))["full_transcript_text"])
    o = {"v": v, "auto": r["caption_is_auto"] == "True", "log": {}}
    w, ref = raw.split(), norm(cap); base = L.distance(ref, norm(raw))
    for k, x in {"raw": raw, "v1": v1.correct(raw, G), "v2": v2.correct(raw, G), "v3": v3.correct(raw, G)}.items():
        o[k] = {"wer": wer(cap, x), "cer": cer(cap, x), "ta": term_accuracy(cap, x, G), **term_occurrence_counts(cap, x, G)}
    for k, t in T.items():
        o["log"][k] = [(a, b, L.distance(ref, norm(" ".join(w[:i] + [b] + w[i + n:]))) - base) for i, n, a, b in t(raw, G)[1]]
    rows.append(o)
rng = np.random.default_rng(0)
for g, s in (("insan", [o for o in rows if not o["auto"]]), ("otomatik", [o for o in rows if o["auto"]]), ("tumu", rows)):
    print("==", g, len(s))
    A = {k: np.array([o[k]["wer"] for o in s]) for k in ("raw", "v1", "v2", "v3")}
    for k, a in A.items():
        ci = np.percentile(rng.choice(a, (10000, len(a))).mean(1), [2.5, 97.5]); m, rf, h = (sum(o[k][c] for o in s) for c in ("matched", "ref", "hyp"))
        print(f"{k:4} WER {a.mean():.4f} GA {ci[0]:.4f}-{ci[1]:.4f} med {np.median(a):.4f} min {a.min():.4f} max {a.max():.4f} p95 {np.percentile(a,95):.4f} CER {np.mean([o[k]['cer'] for o in s]):.4f} TA {np.mean([o[k]['ta'] for o in s]):.4f} R {m/rf:.4f} P {m/h:.4f} F1 {2*m/(rf+h):.4f} ({m}/{rf}/{h})")
    for a, b in (("raw", "v2"), ("raw", "v3"), ("v2", "v3"), ("v1", "v2")):
        print(f"  {a}->{b}: azalan {(A[b]<A[a]).sum()} artan {(A[b]>A[a]).sum()} esit {(A[b]==A[a]).sum()} p={wilcoxon(A[a],A[b]).pvalue:.3g}")
for k in T:
    X = [x for o in rows for x in o["log"][k]]; c = Counter((cat(a, b), "iyi" if d < 0 else "kotu" if d else "etkisiz") for a, b, d in X)
    print(k, len(X), Counter("iyi" if d < 0 else "kotu" if d else "etkisiz" for *_, d in X)); [print("   ", q, n) for q, n in sorted(c.items())]
    print("    kotu:", Counter((a.lower(), b) for a, b, d in X if d > 0).most_common(25))
    print("    diger iyi:", Counter((a.lower(), b) for a, b, d in X if d < 0 and cat(a, b) == "diger").most_common(12))
