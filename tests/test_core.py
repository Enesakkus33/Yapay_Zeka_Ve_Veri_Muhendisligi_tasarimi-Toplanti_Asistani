"""Çalıştırma: python tests/test_core.py"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.dates import resolve
from src.evaluate import cer, rouge_l, term_occurrence_counts, topic_coverage, wer
from src.terms import correct

G = ["StatQuest", "sensitivity", "R-squared", "p-value", "regression tree", "decision tree",
     "confusion matrix", "loss function", "naive bayes", "transformer", "k-nearest neighbors"]


def test_metrics():
    assert wer("In the end, it is a p-value.", "in the end It is a p value") == 0
    assert wer("a b c d", "a x c") == 0.5
    assert cer("abcd", "abxd") == 0.25
    # Uzun metinde baştaki tek silme, sonraki kelimelere yayılmamalı (eski bloklu hesap yayıyordu)
    words = [f"w{i}" for i in range(2000)]
    assert wer(" ".join(words), " ".join(words[1:])) == 1 / 2000
    assert rouge_l("a b c", "a b c") == 1
    assert term_occurrence_counts("bias here", "bias bias", ["bias"]) == {"matched": 1, "ref": 1, "hyp": 2}


def test_terms_fix_misspellings():
    assert correct("welcome to stat quest.", G) == "welcome to StatQuest."
    assert correct("naive bays works", G) == "naive bayes works"


def test_terms_keep_correct_words():
    for s in ("sensitivity is high", "the squared residuals", "regression to the mean", "decision trees",
              "confusion matrices", "the log function", "transform the data", "a z-value"):
        assert correct(s, G) == s, (s, correct(s, G))
    extra = G + ["specificity", "logistic regression", "elastic net", "dimensionality", "embedding", "cross validation"]
    for s in ("1-specificity on the x-axis", "elastic regression", "a new dimension", "it is transformed",
              "embeddingden sonra", "use cross-validation on the data",
              "linear regression. There is"):
        assert correct(s, extra) == s, (s, correct(s, extra))


def test_note_fixes():
    from src.summarizer import NoteFix, apply_note_fixes, term_list_for
    tx = "[00:01] within one standard error\n[00:03] of the smallest lambda, alpha equals one wins"
    notes = "## Özet\nEn küçük lambdanın bir standart sapması içinde. `train_rows` kullanılır."

    def run(tur, eski, yeni, kanit=""):
        out, log = apply_note_fixes(notes, [NoteFix(tur=tur, eski_metin=eski, yeni_metin=yeni, kanit=kanit)], tx)
        return out, log[0]["sonuc"]

    out, res = run("celiski", "standart sapması", "standart hatası", "one standard error of the smallest lambda")
    assert res == "uygulandi" and "standart hatası" in out
    # Transkriptte bulunmayan kanıt, kod adını bozma ve bölüm silme reddedilir
    assert run("celiski", "standart sapması", "x", "this quote was never spoken anywhere") == (notes, "kanit_yok")
    assert run("terim", "train_rows", "train underscore rows") == (notes, "sesli_okunus")
    assert run("dayanaksiz", "## Özet", "") == (notes, "bolum_basligi_korundu")
    assert run("terim", "yok böyle", "x") == (notes, "metin_bulunamadi")
    assert "standard error = standart hata" in term_list_for(tx) and "yanlılık" not in term_list_for(tx)


def test_topic_coverage():
    body = "kelime " * 20
    notes = ("## 🗂️ İşlenen Ana Başlıklar\n1. Ridge Regresyon\n2. Lasso Regresyon\n3. Test Sonuçları\n\n"
             f"## 📖 Kapsamlı Notlar ve Açıklamalar\n### 1. Ridge Regresyon\n{body}\n### 2. Lasso Regresyon Uygulaması\n{body}\n\n## ⚡ Sözlük\n")
    r = topic_coverage(notes)
    assert r["topics_listed"] == 3 and r["missing_topics"] == ["test sonuçlari"], r


def test_daily_quota_is_not_retried():
    from src.summarizer import _is_transient_error
    assert _is_transient_error(RuntimeError("429 RESOURCE_EXHAUSTED GenerateRequestsPerMinutePerProject"))
    assert not _is_transient_error(RuntimeError("429 RESOURCE_EXHAUSTED GenerateRequestsPerDayPerProject"))


def test_pick_frames():
    import numpy as np
    from src.slides import pick_frames
    g = np.full((10, 90, 160), 255, np.uint8)
    g[3, ::4] = 0   # İlk 15 sn'nin en dolu karesi
    g[7, :, ::4] = 0
    assert pick_frames(g, sample_sec=3) == [3, 7]
    assert pick_frames(np.full((10, 90, 160), 255, np.uint8), sample_sec=3) == [0]


def test_fixer_apply():
    from src.fixer import Edit, Verdict, apply_edits
    text = "[00:01] the cat sat\n[00:02] a dog\n[00:03] end"
    edits = [Edit(satir=1, yeni_satir="the bat sat", gerekce=""), Edit(satir=2, yeni_satir="x", gerekce=""),
             Edit(satir=3, yeni_satir="y", gerekce="")]
    out, log = apply_edits(text, edits, {0: Verdict(no=0, neden="", kabul=True), 1: Verdict(no=1, neden="", kabul=False)})
    assert out == "[00:01] the bat sat\n[00:02] a dog\n[00:03] end", out
    assert [x["sonuc"] for x in log] == ["uygulandi", "reddedildi", "karar_yok"]


def test_fixer_needs_two_votes():
    from src.fixer import Verdict, _merge_verdicts
    v = lambda no, ok: Verdict(no=no, neden="", kabul=ok)
    got = _merge_verdicts([[v(0, True), v(1, True), v(2, True)], [v(1, False), v(0, True)]])
    assert {no: x.kabul for no, x in got.items()} == {0: True, 1: False}


def test_fixer_restores_latex():
    from src.fixer import _restore_latex
    assert _restore_latex("g_{\\mu\nu} = \x0crac{1}{2}") == r"g_{\mu\nu} = \frac{1}{2}"


def test_fixer_aligns_shifted_line():
    from src.fixer import _align
    lines = ["Formül:", "```", "R^2 = (a - b) / b", "```"]
    assert _align(lines, 2, "R^2 = (a - b) / a") == 3
    assert _align(lines, 3, "R^2 = (a - b) / a") == 3
    assert _align(["aynı", "aynı"], 2, "aynı metin") == 2


def test_fixer_word_changes():
    from src.fixer import Edit, _apply_heard, _split_stamps, _word_changes
    lines, stamps = _split_stamps("[00:01] Kral Varende'ye kaçtı. Onu hapsettiler.\n[00:09] son")
    changes = _word_changes(lines, [Edit(satir=1, gerekce="", yeni_satir="Kral Varennes'e kaçtı. idam ettiler.")])
    out, log = _apply_heard(lines, stamps, changes, [(True, ""), (False, "")])
    assert out == "[00:01] Kral Varennes'e kaçtı. Onu hapsettiler.\n[00:09] son", out
    assert [x["sonuc"] for x in log] == ["uygulandi", "reddedildi"]


def test_fixer_word_diff():
    from src.fixer import _word_diff
    assert _word_diff("### 2. Çalışma Meknizması ve", "### 2. Çalışma Mekanizması ve") == [{"eski": "Meknizması", "yeni": "Mekanizması"}]


def test_fixer_keeps_marker():
    from src.fixer import _keep_marker
    assert _keep_marker("* eski satır", "yeni satır") == "* yeni satır"
    assert _keep_marker("### 2. Başlk", "### 2. Başlık") == "### 2. Başlık"
    assert _keep_marker("düz", "yeni") == "yeni"
    assert _keep_marker("4. **Soru:** kat kadardır?", "   * **Cevap:** 10 kat kadardır?") == "4. **Soru:** 10 kat kadardır?"


def test_fixer_missing_words():
    from src.fixer import _apply_heard, _missing_words, _split_stamps
    lines, stamps = _split_stamps("[00:01] one reason for this is\n[00:09] network by controlling the wire")
    said = "one reason for this is to improve the net work by controlling the wiring point".split()
    found = _missing_words(lines, [(w, float(i), i + 1.0) for i, w in enumerate(said)])
    out, _ = _apply_heard(lines, stamps, [f[0] for f in found], [(True, "")] * len(found))
    assert out.startswith("[00:01] one reason for this is"), out
    assert out.endswith("controlling the wiring point"), out
    lines, _ = _split_stamps("[00:01] one two\n[00:09] three host name")
    found = _missing_words(lines, [(w, 0.0, 1.0) for w in "one two extra three hostname".split()])
    assert [(f[0].line_no, f[0].start, f[0].end, f[0].words) for f in found] == [(1, 2, 2, ["extra"])]
    assert found[0][1:3] == ("one two three host name", "one two extra three host name")
    lines, _ = _split_stamps("[00:01] thank you for watching.\n[00:09] Please use the 2.4 band")
    assert not _missing_words(lines, [(w, 0.0, 1.0) for w in "thank you for watching. Please please use the 2 .4 band".split()])


def test_download_retries_only_transient_errors():
    import yt_dlp
    from src import extractor
    calls = []

    class Fake:
        def __init__(self, opts): self.errors = opts["errors"]
        def __enter__(self): return self
        def __exit__(self, *args): return False
        def prepare_filename(self, info): return "v.mp4"

        def extract_info(self, url, download):
            calls.append(url)
            if self.errors:
                raise yt_dlp.utils.DownloadError(self.errors.pop(0))
            return {"id": "v"}

    real, yt_dlp.YoutubeDL = yt_dlp.YoutubeDL, Fake
    try:
        assert extractor.download_with_retry("u", {"errors": ["HTTP Error 403: Forbidden"] * 2}, wait_sec=0) == ({"id": "v"}, "v.mp4")
        assert len(calls) == 3
        for errors, expected in ((["Private video"], 1), (["HTTP Error 403: Forbidden"] * 5, 3)):
            calls.clear()
            try:
                extractor.download_with_retry("u", {"errors": errors}, wait_sec=0)
                raise AssertionError("hata bekleniyordu")
            except yt_dlp.utils.DownloadError:
                assert len(calls) == expected
    finally:
        yt_dlp.YoutubeDL = real


def test_pick_frames_completes_text():
    from src.slides import pick_frames
    import numpy as np
    g = np.full((30, 90, 160), 255, np.uint8)
    for i in range(12, 18):  # Yazı 15 sn'lik dilimin sınırını aşarak tamamlanıyor, sonra siliniyor
        g[i, 40, : (i - 11) * 20 : 4] = 0
    assert 17 in pick_frames(g, sample_sec=1), pick_frames(g, sample_sec=1)


def test_dates():
    m = date(2026, 11, 18)
    for text, day in {"yarın": 19, "cumartesi günü": 21, "cuma günü": 20, "haftaya cumartesi": 28,
                      "iki gün sonra": 20, "3 gün sonra": 21, "önümüzdeki hafta": 25, "pazartesi": 23, "haftaya Cuma": 27}.items():
        assert resolve(text, m) == date(2026, 11, day), (text, resolve(text, m))
    assert resolve("2 hafta sonra", m) == date(2026, 12, 2)
    assert resolve("tarih yok", m) is None


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
