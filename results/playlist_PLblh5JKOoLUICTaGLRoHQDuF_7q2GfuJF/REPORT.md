# 📊 Playlist Toplu Test Raporu: Machine Learning

- **Playlist URL:** https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF
- **Toplam Video:** 50 | **Başarılı:** 46 | **Hatalı:** 4 (**Başarı Oranı:** %92.0)
- **Diller:** {'en': 46}
- **Altyazı Kapsamı:** Manuel (İnsan): 12 | Otomatik: 34
- **ASR Cihazları:** {'cpu': 46}
- **Kullanılan LLM Modelleri:** {'gemini-3.5-flash-lite': 46}

## 📈 Otomatik Metrik Özeti

| Kategori | Metrik | Sonuç (Ort / Medyan / P95) |
| :--- | :--- | :--- |
| **Hız** | RTF (ASR Süresi / Video Süresi) | ort: 0.052 | med: 0.050 | p95: 0.067 (n=46) |
| **Hız** | 10 dk Video Başına ASR Süresi (sn) | ort: 31.480 | med: 29.990 | p95: 40.347 (n=46) |
| **Hız** | 10 dk Video Başına ASR+LLM Süresi (sn, indirme hariç) | ort: 41.409 | med: 39.054 | p95: 54.978 (n=46) |
| **Hız** | 10 dk Video Başına Toplam Süre (sn, indirme dahil) | ort: 157.734 | med: 98.544 | p95: 497.567 (n=46) |
| **Hız** | LLM Yanıt Süresi (sn) | ort: 9.036 | med: 8.365 | p95: 14.332 (n=46) |
| **ASR (Manuel Altyazı)** | Ham WER (Düzeltmesiz) | ort: 8.4% | med: 7.7% | p95: 15.2% (n=12) |
| **ASR (Manuel Altyazı)** | Düzeltilmiş WER (`terms.py`) | ort: 8.5% | med: 7.7% | p95: 15.1% (n=12) |
| **ASR (Manuel Altyazı)** | Karakter Hata Oranı (CER) | ort: 6.0% | med: 4.8% | p95: 13.7% (n=12) |
| **ASR (Tüm Altyazılar)** | Düzeltilmiş WER (`terms.py`) | ort: 7.4% | med: 6.7% | p95: 13.8% (n=46) |
| **Terim (Manuel Altyazı)** | Ham Terim Doğruluğu | ort: 91.2% | med: 100.0% | p95: 100.0% (n=12) |
| **Terim (Manuel Altyazı)** | Düzeltilmiş Terim Doğruluğu | ort: 100.0% | med: 100.0% | p95: 100.0% (n=12) |
| **Terim (Tüm Altyazılar)** | Düzeltilmiş Terim Doğruluğu | ort: 97.5% | med: 100.0% | p95: 100.0% (n=46) |
| **ASR (Referanssız)** | Ortalama Segment Log-Prob | ort: -0.188 | med: -0.183 | p95: -0.164 (n=46) |
| **ASR (Referanssız)** | Düşük Güvenli Segment Oranı | ort: 0.0% | med: 0.0% | p95: 0.0% (n=46) |
| **ASR (Referanssız)** | Tekrar / Döngü Oranı | ort: 4.7% | med: 4.3% | p95: 10.9% (n=46) |
| **Ders Notu** | Bölüm Bütünlüğü (6 Bölüm) | ort: 100.0% | med: 100.0% | p95: 100.0% (n=46) |
| **Ders Notu (Anlamsal)** | Çapraz/Tek-Dilli Embedding Benzerliği (Özet) | ort: 0.811 | med: 0.817 | p95: 0.837 (n=44) |
| **Ders Notu (Anlamsal)** | Çapraz/Tek-Dilli Embedding Benzerliği (Tam Not) | ort: 0.849 | med: 0.853 | p95: 0.874 (n=44) |
| **Ders Notu (Sözlüksel)** | Terim Dayalılık Oranı (Grounding) | ort: 64.1% | med: 63.1% | p95: 85.6% (n=46) |
| **Ders Notu (Sözlüksel)** | Özet ROUGE-L (F1) | ort: 0.010 | med: 0.007 | p95: 0.019 (n=46) |
| **Ders Notu** | Sıkıştırma Oranı (Not / Transkript) | ort: 0.767 | med: 0.556 | p95: 1.276 (n=46) |

> **Bilimsel Not (Çapraz-Dilli Değerlendirme):** Bu veri setindeki videolar İngilizce olup ders notları Türkçe üretilmiştir. Bu nedenle sözlüksel `summary_rouge_l` ve sözlüksel `grounding_rate` dil farkından dolayı düşük çıkar; özetin anlam koruma kalitesi için çok dilli `semantic_sim_summary` / `semantic_sim_notes` (`gemini-embedding-001`) esas alınmalıdır. Tek-dilli `ROUGE-L` için Türkçe toplantı benchmark'ı (`run_baseline.py`) veya Türkçe playlist kullanılmalıdır.

## 🔎 Dikkat Çeken Videolar (Uç Değerler)

**En Yüksek WER Değerine Sahip 5 Video:**
- `4b5d3muPQmA` (StatQuest: K-means clustering): WER=16.1% (manuel), term_acc=1.0
- `ctmNq7FgbvI` (Ridge, Lasso and Elastic-Net Regression in R): WER=15.2% (auto), term_acc=0.9286
- `vN5cNN2-HWE` (Logistic Regression Details Pt1: Coefficients): WER=14.4% (manuel), term_acc=1.0
- `i4iUvjsGCMc` (Bam!!! Clearly Explained!!!): WER=11.9% (manuel), term_acc=1.0
- `NF5_btOaCig` (Using Linear Models for t-tests and ANOVA, Clearly): WER=11.8% (auto), term_acc=1.0

**En Düşük Anlamsal Benzerliğe Sahip 5 Video:**
- `PWvfrTgaPBI` (The Sensitivity, Specificity, Precision, Recall Si): sim_notes=0.777, sim_summary=0.7318
- `4b5d3muPQmA` (StatQuest: K-means clustering): sim_notes=0.808, sim_summary=0.7674
- `eJIp_mgVLwE` (Mutual Information, Clearly Explained!!!): sim_notes=0.811, sim_summary=0.7767
- `_L39rN6gz7Y` (Decision and Classification Trees, Clearly Explain): sim_notes=0.822, sim_summary=0.8095
- `g9c66TUylZ4` (Regression Trees, Clearly Explained!!!): sim_notes=0.823, sim_summary=0.793

## ❌ Hata Alan Videolar

- `yIYKR4sgzI8` (StatQuest: Logistic Regression): ERROR: [download] Got error: ("Connection broken: ConnectionResetError(10054, 'Varolan bir bağlantı uzaktaki bir ana bilgisayar tarafından zorla kapatıldı', None, 10054, None)", ConnectionResetError(10054, 'Varolan bir bağlantı uzaktaki bir ana bilgisayar tarafından zorla kapatıldı', None, 10054, None))
- `pGAUHhLYp5Q` (StatQuest: MDS and PCoA in R): ERROR: [youtube] pGAUHhLYp5Q: Requested format is not available. Use --list-formats for a list of available formats
- `NEaUSP4YerM` (StatQuest: t-SNE, Clearly Explained): ERROR: [youtube] NEaUSP4YerM: Requested format is not available. Use --list-formats for a list of available formats
- `D0efHEJsfHo` (How to Prune Regression Trees, Clearly Explained!!): ERROR: [youtube] D0efHEJsfHo: Requested format is not available. Use --list-formats for a list of available formats

## 📝 Elle Test Adımı
1. `results\playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF\manual_eval.csv` dosyasını açın (`sample_for_review == EVET` işaretli videolar önceliklidir).
2. `human_transcript_score_1_5`, `human_notes_score_1_5`, `human_hallucination_0_1` (0=yok, 1=var), `human_term_errors`, `human_notes` sütunlarını doldurun.
3. Birleştirilmiş final rapor için çalıştırın:
   `python src/playlist_eval.py finalize "results\playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF"`