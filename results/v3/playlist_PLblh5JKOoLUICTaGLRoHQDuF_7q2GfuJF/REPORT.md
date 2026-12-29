# 📊 Playlist Toplu Test Raporu: Machine Learning

- **Playlist URL:** https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF
- **Toplam Video:** 15 | **Başarılı:** 15 | **Hatalı:** 0 (**Başarı Oranı:** %100.0)
- **Diller:** {'en': 15}
- **Altyazı Kapsamı:** Manuel (İnsan): 6 | Otomatik: 9
- **ASR Cihazları:** {'cuda': 15}
- **Kullanılan LLM Modelleri:** {'gemini-3.5-flash-lite': 15}

## 📈 Otomatik Metrik Özeti

| Kategori | Metrik | Sonuç (Ort / Medyan / P95) |
| :--- | :--- | :--- |
| **Hız** | RTF (ASR Süresi / Video Süresi) | ort: 0.033 | med: 0.029 | p95: 0.051 (n=15) |
| **Hız** | 10 dk Video Başına ASR Süresi (sn) | ort: 19.717 | med: 17.420 | p95: 30.265 (n=15) |
| **Hız** | 10 dk Video Başına ASR+LLM Süresi (sn, indirme hariç) | ort: 53.423 | med: 35.657 | p95: 136.079 (n=15) |
| **Hız** | 10 dk Video Başına Toplam Süre (sn, indirme dahil) | ort: 40.906 | med: 21.575 | p95: 166.306 (n=15) |
| **Hız** | LLM Yanıt Süresi (sn) | ort: 17.127 | med: 13.660 | p95: 31.128 (n=15) |
| **ASR (Manuel Altyazı)** | Ham WER (Düzeltmesiz) | ort: 3.6% | med: 3.4% | p95: 6.3% (n=6) |
| **ASR (Manuel Altyazı)** | Düzeltilmiş WER (`terms.py`) | ort: 3.5% | med: 3.8% | p95: 5.4% (n=6) |
| **ASR (Manuel Altyazı)** | Karakter Hata Oranı (CER) | ort: 2.6% | med: 2.6% | p95: 4.8% (n=6) |
| **ASR (Tüm Altyazılar)** | Düzeltilmiş WER (`terms.py`) | ort: 3.6% | med: 3.3% | p95: 5.8% (n=15) |
| **Terim (Manuel Altyazı)** | Ham Terim Doğruluğu | ort: 100.0% | med: 100.0% | p95: 100.0% (n=6) |
| **Terim (Manuel Altyazı)** | Düzeltilmiş Terim Doğruluğu | ort: 100.0% | med: 100.0% | p95: 100.0% (n=6) |
| **Terim (Tüm Altyazılar)** | Düzeltilmiş Terim Doğruluğu | ort: 96.6% | med: 100.0% | p95: 100.0% (n=15) |
| **Terim (Geçiş Toplamı)** | Ham Duyarlılık / Kesinlik / F1 | 96.5% / 98.3% / 97.4% |
| **Terim (Geçiş Toplamı)** | Düzeltilmiş Duyarlılık / Kesinlik / F1 | 97.7% / 97.1% / 97.4% |
| **ASR (Referanssız)** | Ortalama Segment Log-Prob | ort: -0.165 | med: -0.161 | p95: -0.132 (n=15) |
| **ASR (Referanssız)** | Düşük Güvenli Segment Oranı | ort: 0.0% | med: 0.0% | p95: 0.0% (n=15) |
| **ASR (Referanssız)** | Tekrar / Döngü Oranı | ort: 4.4% | med: 4.1% | p95: 9.1% (n=15) |
| **Ders Notu** | Bölüm Bütünlüğü (6 Bölüm) | ort: 100.0% | med: 100.0% | p95: 100.0% (n=15) |
| **Ders Notu (Anlamsal)** | Çapraz/Tek-Dilli Embedding Benzerliği (Özet) | ort: 0.811 | med: 0.811 | p95: 0.863 (n=15) |
| **Ders Notu (Anlamsal)** | Çapraz/Tek-Dilli Embedding Benzerliği (Tam Not) | ort: 0.854 | med: 0.855 | p95: 0.887 (n=15) |
| **Ders Notu (Sözlüksel)** | Terim Dayalılık Oranı (Grounding) | ort: 74.3% | med: 77.8% | p95: 95.0% (n=15) |
| **Ders Notu (Sözlüksel)** | Özet ROUGE-L (F1) | ort: 0.010 | med: 0.009 | p95: 0.022 (n=15) |
| **Ders Notu** | Sıkıştırma Oranı (Not / Transkript) | ort: 1.152 | med: 0.845 | p95: 2.748 (n=15) |

> **Bilimsel Not (Çapraz-Dilli Değerlendirme):** Bu veri setindeki videolar İngilizce olup ders notları Türkçe üretilmiştir. Bu nedenle sözlüksel `summary_rouge_l` ve sözlüksel `grounding_rate` dil farkından dolayı düşük çıkar; özetin anlam koruma kalitesi için çok dilli `semantic_sim_summary` / `semantic_sim_notes` (`gemini-embedding-001`) esas alınmalıdır. Tek-dilli `ROUGE-L` için Türkçe toplantı benchmark'ı (`run_baseline.py`) veya Türkçe playlist kullanılmalıdır.

## 🔎 Dikkat Çeken Videolar (Uç Değerler)

**En Yüksek WER Değerine Sahip 5 Video:**
- `Lsue2gEM9D0` (StatQuest: PCA in Python): WER=6.2% (auto), term_acc=1.0
- `i4iUvjsGCMc` (Bam!!! Clearly Explained!!!): WER=5.7% (manuel), term_acc=1.0
- `ctmNq7FgbvI` (Ridge, Lasso and Elastic-Net Regression in R): WER=5.7% (auto), term_acc=0.9333
- `GEn-_dAyYME` (StatQuest: MDS and PCoA): WER=5.6% (auto), term_acc=1.0
- `1dKRdX9bfIo` (Regularization Part 3: Elastic Net Regression): WER=5.1% (auto), term_acc=1.0

**En Düşük Anlamsal Benzerliğe Sahip 5 Video:**
- `PWvfrTgaPBI` (The Sensitivity, Specificity, Precision, Recall Si): sim_notes=0.744, sim_summary=0.7143
- `4b5d3muPQmA` (StatQuest: K-means clustering): sim_notes=0.834, sim_summary=0.8034
- `7ArmBVF2dCs` (Linear Regression, Clearly Explained!!!): sim_notes=0.843, sim_summary=0.7879
- `g9c66TUylZ4` (Regression Trees, Clearly Explained!!!): sim_notes=0.845, sim_summary=0.8468
- `zITIFTsivN8` (Multiple Regression, Clearly Explained!!!): sim_notes=0.847, sim_summary=0.7597


## 📝 Elle Test Adımı
1. `results\v3\playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF\manual_eval.csv` dosyasını açın (`sample_for_review == EVET` işaretli videolar önceliklidir).
2. `human_transcript_score_1_5`, `human_notes_score_1_5`, `human_hallucination_0_1` (0=yok, 1=var), `human_term_errors`, `human_notes` sütunlarını doldurun.
3. Birleştirilmiş final rapor için çalıştırın:
   `python src/playlist_eval.py finalize "results\v3\playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF"`