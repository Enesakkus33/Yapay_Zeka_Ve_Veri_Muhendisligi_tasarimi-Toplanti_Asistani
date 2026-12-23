"""Not-transkript benzerliğini, yanlış eşleştirilmiş çiftlerle (taban) birlikte ölçer; Gemini API kullanır.
Çalıştırma (proje kökünden): python results/makale_analizi/gomme.py"""
import json, os, sys, time
from pathlib import Path
import numpy as np
from dotenv import load_dotenv
from google import genai
sys.path.insert(0, ".")
import src.evaluate as ev
load_dotenv(".env")
P = Path("results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF")
recs = [json.loads(l) for l in open(P / "records.jsonl", encoding="utf-8")]
ok = [r for r in recs if r["status"] == "ok"]
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"], http_options={"timeout": 30000})
def embed(texts):
    out = []
    for i in range(0, len(texts), 4):
        for attempt in range(6):
            try:
                out += [e.values for e in client.models.embed_content(model="gemini-embedding-001", contents=texts[i:i + 4]).embeddings]; break
            except Exception as e:
                print("yeniden deneme", i, str(e)[:160], flush=True)
                if attempt == 5: raise
                time.sleep(10 * (attempt + 1))
        print(len(out), end=" ", flush=True)
    a = np.array(out); assert len(a) == len(texts); return a / np.linalg.norm(a, axis=1, keepdims=True)
tx, sm, nt = [], [], []
for r in ok:
    notes = ev.extract_notes_from_markdown(Path(r["output_file"].replace("\\", "/")).read_text(encoding="utf-8"))
    t = json.load(open(P / f"transcripts/{r['video_id']}.json", encoding="utf-8"))["full_transcript_text"]
    for l, x in ((tx, t), (sm, ev.extract_summary_section(notes)), (nt, notes)): l.append(ev.strip_timestamps(x).strip()[:8000])
E = embed(tx); res = {}
for name, key, texts in (("ozet", "semantic_sim_summary", sm), ("not", "semantic_sim_notes", nt)):
    M = E @ embed(texts).T; d = np.diag(M); off = M[~np.eye(len(M), dtype=bool)]
    old = [(r.get(key), x) for r, x in zip(ok, d)]
    print("eski-yeni en buyuk fark", max(abs(a - b) for a, b in old if a is not None))
    rank = (M >= d[None, :]).sum(0)  # her not icin dogru transkriptin sirasi
    res[name] = dict(n=len(d), dogru_ort=d.mean(), dogru_med=np.median(d), dogru_min=d.min(), dogru_p95=np.percentile(d, 95), yanlis_ort=off.mean(), yanlis_p95=np.percentile(off, 95), yanlis_maks=off.max(), ilk_sira=int((rank == 1).sum()), ilk_uc=int((rank <= 3).sum()), en_kotu_sira=int(rank.max()))
    for r, x in zip(ok, d): r[key] = round(float(x), 4)
res = {k: {a: round(float(b), 4) for a, b in v.items()} for k, v in res.items()}
print(json.dumps(res, indent=1)); (Path(__file__).parent / "gomme_sonuc.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
(P / "records.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in recs), encoding="utf-8")
