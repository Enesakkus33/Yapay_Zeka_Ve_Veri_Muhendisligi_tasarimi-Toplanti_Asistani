"""Çalıştırma: python tests/test_core.py"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.dates import resolve
from src.evaluate import cer, rouge_l, term_occurrence_counts, wer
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
