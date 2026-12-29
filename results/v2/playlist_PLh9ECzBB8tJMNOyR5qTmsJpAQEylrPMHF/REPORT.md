# 📊 Playlist Toplu Test Raporu: LLM (Large Language Models) Büyük Dil Modelleri

- **Playlist URL:** https://www.youtube.com/playlist?list=PLh9ECzBB8tJMNOyR5qTmsJpAQEylrPMHF
- **Toplam Video:** 1 | **Başarılı:** 1 | **Hatalı:** 0 (**Başarı Oranı:** %100.0)
- **Diller:** {'tr': 1}
- **Altyazı Kapsamı:** Manuel (İnsan): 0 | Otomatik: 1
- **ASR Cihazları:** {'cuda': 1}
- **Kullanılan LLM Modelleri:** {'gemini-3.5-flash-lite': 1}

## 📈 Otomatik Metrik Özeti

| Kategori | Metrik | Sonuç (Ort / Medyan / P95) |
| :--- | :--- | :--- |
| **Hız** | RTF (ASR Süresi / Video Süresi) | ort: 0.072 | med: 0.072 | p95: 0.072 (n=1) |
| **Hız** | 10 dk Video Başına ASR Süresi (sn) | ort: 43.420 | med: 43.420 | p95: 43.420 (n=1) |
| **Hız** | 10 dk Video Başına ASR+LLM Süresi (sn, indirme hariç) | ort: 112.556 | med: 112.556 | p95: 112.556 (n=1) |
| **Hız** | 10 dk Video Başına Toplam Süre (sn, indirme dahil) | ort: 70.362 | med: 70.362 | p95: 70.362 (n=1) |
| **Hız** | LLM Yanıt Süresi (sn) | ort: 102.820 | med: 102.820 | p95: 102.820 (n=1) |
| **ASR (Manuel Altyazı)** | Ham WER (Düzeltmesiz) | - |
| **ASR (Manuel Altyazı)** | Düzeltilmiş WER (`terms.py`) | - |
| **ASR (Manuel Altyazı)** | Karakter Hata Oranı (CER) | - |
| **ASR (Tüm Altyazılar)** | Düzeltilmiş WER (`terms.py`) | ort: 11.9% | med: 11.9% | p95: 11.9% (n=1) |
| **Terim (Manuel Altyazı)** | Ham Terim Doğruluğu | - |
| **Terim (Manuel Altyazı)** | Düzeltilmiş Terim Doğruluğu | - |
| **Terim (Tüm Altyazılar)** | Düzeltilmiş Terim Doğruluğu | ort: 100.0% | med: 100.0% | p95: 100.0% (n=1) |
| **Terim (Geçiş Toplamı)** | Ham Duyarlılık / Kesinlik / F1 | 100.0% / 4.1% / 7.8% |
| **Terim (Geçiş Toplamı)** | Düzeltilmiş Duyarlılık / Kesinlik / F1 | 100.0% / 4.0% / 7.7% |
| **ASR (Referanssız)** | Ortalama Segment Log-Prob | ort: -0.099 | med: -0.099 | p95: -0.099 (n=1) |
| **ASR (Referanssız)** | Düşük Güvenli Segment Oranı | ort: 0.0% | med: 0.0% | p95: 0.0% (n=1) |
| **ASR (Referanssız)** | Tekrar / Döngü Oranı | ort: 0.0% | med: 0.0% | p95: 0.0% (n=1) |
| **Ders Notu** | Bölüm Bütünlüğü (6 Bölüm) | ort: 100.0% | med: 100.0% | p95: 100.0% (n=1) |
| **Ders Notu (Anlamsal)** | Çapraz/Tek-Dilli Embedding Benzerliği (Özet) | ort: 0.865 | med: 0.865 | p95: 0.865 (n=1) |
| **Ders Notu (Anlamsal)** | Çapraz/Tek-Dilli Embedding Benzerliği (Tam Not) | ort: 0.876 | med: 0.876 | p95: 0.876 (n=1) |
| **Ders Notu (Sözlüksel)** | Terim Dayalılık Oranı (Grounding) | ort: 94.6% | med: 94.6% | p95: 94.6% (n=1) |
| **Ders Notu (Sözlüksel)** | Özet ROUGE-L (F1) | ort: 0.028 | med: 0.028 | p95: 0.028 (n=1) |
| **Ders Notu** | Sıkıştırma Oranı (Not / Transkript) | ort: 0.540 | med: 0.540 | p95: 0.540 (n=1) |

## 🔎 Dikkat Çeken Videolar (Uç Değerler)

**En Yüksek WER Değerine Sahip 5 Video:**
- `j-H1Ilwup40` (LLM 4.1. Embedding Kavramına giriş, Word2Vec CBoW ): WER=11.9% (auto), term_acc=1.0

**En Düşük Anlamsal Benzerliğe Sahip 5 Video:**
- `j-H1Ilwup40` (LLM 4.1. Embedding Kavramına giriş, Word2Vec CBoW ): sim_notes=0.876, sim_summary=0.8654


## 📝 Elle Test Adımı
1. `results\v2\playlist_PLh9ECzBB8tJMNOyR5qTmsJpAQEylrPMHF\manual_eval.csv` dosyasını açın (`sample_for_review == EVET` işaretli videolar önceliklidir).
2. `human_transcript_score_1_5`, `human_notes_score_1_5`, `human_hallucination_0_1` (0=yok, 1=var), `human_term_errors`, `human_notes` sütunlarını doldurun.
3. Birleştirilmiş final rapor için çalıştırın:
   `python src/playlist_eval.py finalize "results\v2\playlist_PLh9ECzBB8tJMNOyR5qTmsJpAQEylrPMHF"`