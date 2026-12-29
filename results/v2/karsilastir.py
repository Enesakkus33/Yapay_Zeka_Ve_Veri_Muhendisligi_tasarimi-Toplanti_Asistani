"""Eski (v1), yeni (v2) ve slayt okuyan (v3) sistemin aynı 16 videodaki sonuçlarını karşılaştırır.
v2 ile v3 aynı transkripti, istemi ve modeli kullanır; tek fark ekran içeriğidir.
Çalıştırma (proje kökünden): python results/v2/karsilastir.py
API çağrısı yapmaz; eski sonuç dosyalarını yalnızca okur."""
import itertools
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent))
from src.evaluate import topic_coverage  # noqa: E402

LISTS = {"İngilizce": "playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF", "Türkçe": "playlist_PLh9ECzBB8tJMNOyR5qTmsJpAQEylrPMHF"}


def perm_p(diff: np.ndarray) -> float:
    """Eşleştirilmiş kesin işaret değiştirme testi (iki yönlü)."""
    signs = np.array(list(itertools.product((1, -1), repeat=len(diff))))
    return float((np.abs(signs @ diff) >= abs(diff.sum()) - 1e-12).mean())


def notes_of(folder: Path, vid: str) -> str:
    text = next((folder / "outputs").glob(f"*_{vid}_*.md")).read_text(encoding="utf-8")
    return text.split("BÖLÜM 2:", 1)[1]


DIRS = {"v1": ROOT, "v2": ROOT / "v2", "v3": ROOT / "v3"}
PATTERNS = (r"yanıcı", r"standart sapma", r"standart hata", r"multidisipliner", r"CV\.GLMnet", r"cv\.glmnet",
            r"nörtleyip|yangılı|aşırı uy ", r"underscore", r"\\frac", r"```")

for name, pl in LISTS.items():
    T = {k: pd.read_csv(d / pl / "metrics_table.csv", encoding="utf-8-sig").set_index("video_id") for k, d in DIRS.items()}
    ids = T["v3"].index[T["v3"]["status"] == "ok"]
    T = {k: t.loc[ids].copy() for k, t in T.items()}
    for k, t in T.items():
        cov = [topic_coverage(notes_of(DIRS[k] / pl, v)) for v in ids]
        t["konu_kapsama"] = [c["topic_coverage"] for c in cov]
    manual = ~T["v1"]["caption_is_auto"].astype(str).eq("True")
    print(f"\n== {name} (n={len(ids)}; insan yazımı altyazılı {manual.sum()}) ==")
    print("not modeli:", {k: sorted(t["model_used"].unique()) for k, t in T.items()})
    for label, col in (("WER ham", "caption_wer_raw"), ("WER terim düzeltmeli", "caption_wer"), ("CER", "caption_cer"),
                       ("Bölüm bütünlüğü", "section_completeness"), ("Konu kapsama", "konu_kapsama"),
                       ("Not kelime sayısı", "notes_words"), ("Anlamsal benzerlik (not)", "semantic_sim_notes"),
                       ("ASR süresi/video süresi", "rtf"), ("Not üretim süresi sn", "llm_time_sec")):
        a = {k: t[col].astype(float).to_numpy() if col in t else np.full(len(t), np.nan) for k, t in T.items()}
        p = f"  p(v1-v2)={perm_p(a['v2'] - a['v1']):.4f} p(v2-v3)={perm_p(a['v3'] - a['v2']):.4f}" if len(ids) > 5 and not any(np.isnan(x).any() for x in a.values()) else ""
        print(f"{label:26}" + "".join(f" {k}={x.mean():.4f}" for k, x in a.items()) + p)
    for lab, mask in (("insan altyazılı", manual), ("otomatik altyazılı", ~manual)):
        if mask.any():
            print(f"WER ham, {lab} n={mask.sum()}:", {k: round(float(T[k].loc[mask, 'caption_wer_raw'].mean()), 4) for k in ("v1", "v2")})
    for tag in ("raw", "fixed"):
        for k in ("v1", "v2"):
            m, h, r = (T[k][c].sum() for c in (f"term_occ_matched_{tag}", f"term_occ_hyp_{tag}", "term_occ_ref"))
            print(f"terim {tag:5} {k}: duyarlılık {m / r:.3f} kesinlik {m / h if h else 0:.3f} F1 {2 * m / (r + h):.3f} ({m:.0f}/{r:.0f}/{h:.0f})")
    for k in ("v2", "v3"):
        print(f"denetim {k}: uygulanan {T[k]['verify_fixes_applied'].sum():.0f} reddedilen {T[k]['verify_fixes_rejected'].sum():.0f} durum {T[k]['verify_status'].unique()}")
    for pat in PATTERNS:
        print(f"  '{pat}':", {k: sum(len(re.findall(pat, notes_of(d / pl, v))) for v in ids) for k, d in DIRS.items()})
    print(pd.DataFrame({"başlık": T["v1"]["title"].str[:45], "v1_wer": T["v1"]["caption_wer_raw"], "v2_wer": T["v2"]["caption_wer_raw"],
                        **{f"konu_{k}": T[k]["konu_kapsama"] for k in DIRS}, "insan_altyazı": manual}).to_string(index=False))
