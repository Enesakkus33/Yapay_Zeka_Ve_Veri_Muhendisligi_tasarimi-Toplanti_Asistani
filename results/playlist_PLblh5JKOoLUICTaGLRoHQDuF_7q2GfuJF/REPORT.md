# 📊 Playlist Toplu Test Raporu: Machine Learning

- **Playlist URL:** https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF
- **Toplam Video:** 50 | **Başarılı:** 46 | **Hatalı:** 4 (**Başarı Oranı:** %92.0)
- **Diller:** {'en': 46}
- **ASR Cihazları:** {'cpu': 46}
- **Kullanılan LLM Modelleri:** {'gemini-3.5-flash-lite': 46}

## 📈 Otomatik Metrik Özeti

| Kategori | Metrik | Sonuç (Ort / Medyan / P95) |
| :--- | :--- | :--- |
| **Hız** | RTF (ASR Süresi / Video Süresi) | ort: 0.052 | med: 0.050 | p95: 0.067 |
| **Hız** | 10 dk Video Başına ASR Süresi (sn) | ort: 31.480 | med: 29.990 | p95: 40.347 |
| **Hız** | LLM Yanıt Süresi (sn) | ort: 9.036 | med: 8.365 | p95: 14.332 |
| **ASR (Referanslı)** | Altyazıya Göre WER | - |
| **ASR (Referanslı)** | Altyazıya Göre ROUGE-L | - |
| **ASR (Referanssız)** | Ortalama Segment Log-Prob | ort: -0.188 | med: -0.183 | p95: -0.164 |
| **ASR (Referanssız)** | Düşük Güvenli Segment Oranı | ort: 0.0% | med: 0.0% | p95: 0.0% |
| **ASR (Referanssız)** | Tekrar / Döngü Oranı | ort: 4.9% | med: 4.5% | p95: 10.9% |
| **Ders Notu** | Bölüm Bütünlüğü (6 Bölüm) | ort: 100.0% | med: 100.0% | p95: 100.0% |
| **Ders Notu** | Terim Dayalılık Oranı (Grounding) | ort: 32.3% | med: 30.7% | p95: 55.6% |
| **Ders Notu** | Özet ROUGE-L (Transkripte Göre) | ort: 0.010 | med: 0.007 | p95: 0.019 |
| **Ders Notu** | Sıkıştırma Oranı (Not / Transkript) | ort: 0.767 | med: 0.556 | p95: 1.276 |

## 🔎 Dikkat Çeken Videolar (Uç Değerler)

**En Yüksek Düşük-Güvenli Segment Oranına Sahip 5 Video:**
- `Gv9_4yMHFhI` (A Gentle Introduction to Machine Learning): low_conf=0.0%, rep=5.9%
- `fSytzGwwBVw` (Machine Learning Fundamentals: Cross Validation): low_conf=0.0%, rep=1.4%
- `Kdsp6soqA7o` (Machine Learning Fundamentals: The Confusion Matrix): low_conf=0.0%, rep=1.8%
- `vP06aMoz4v8` (Machine Learning Fundamentals: Sensitivity and Specific): low_conf=0.0%, rep=8.5%
- `PWvfrTgaPBI` (The Sensitivity, Specificity, Precision, Recall Sing-a-): low_conf=0.0%, rep=8.2%

**En Düşük Terim Dayalılık (Grounding) Oranına Sahip 5 Video:**
- `PWvfrTgaPBI` (The Sensitivity, Specificity, Precision, Recall Sing-a-): grounding=0.0%, completeness=100%
- `wpNl-JwwplA` (StatQuest: Decision Trees, Part 2 - Feature Selection a): grounding=4.8%, completeness=100%
- `Gv9_4yMHFhI` (A Gentle Introduction to Machine Learning): grounding=12.1%, completeness=100%
- `zITIFTsivN8` (Multiple Regression, Clearly Explained!!!): grounding=14.8%, completeness=100%
- `4b5d3muPQmA` (StatQuest: K-means clustering): grounding=14.8%, completeness=100%

## ❌ Hata Alan Videolar

- `yIYKR4sgzI8` (StatQuest: Logistic Regression): ERROR: [download] Got error: ("Connection broken: ConnectionResetError(10054, 'Varolan bir bağlantı uzaktaki bir ana bilgisayar tarafından zorla kapatıldı', None, 10054, None)", ConnectionResetError(10054, 'Varolan bir bağlantı uzaktaki bir ana bilgisayar tarafından zorla kapatıldı', None, 10054, None))
- `pGAUHhLYp5Q` (StatQuest: MDS and PCoA in R): ERROR: [youtube] pGAUHhLYp5Q: Requested format is not available. Use --list-formats for a list of available formats
- `NEaUSP4YerM` (StatQuest: t-SNE, Clearly Explained): ERROR: [youtube] NEaUSP4YerM: Requested format is not available. Use --list-formats for a list of available formats
- `D0efHEJsfHo` (How to Prune Regression Trees, Clearly Explained!!): ERROR: [youtube] D0efHEJsfHo: Requested format is not available. Use --list-formats for a list of available formats

## 📝 Elle Test Adımı
1. `C:\Users\isikh\Desktop\toplanti_asistani\results\playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF\manual_eval.csv` dosyasını açın (`sample_for_review == EVET` işaretli videolar önceliklidir).
2. `human_transcript_score_1_5`, `human_notes_score_1_5`, `human_hallucination_0_1` (0=yok, 1=var), `human_term_errors`, `human_notes` sütunlarını doldurun.
3. Birleştirilmiş final rapor için çalıştırın:
   `python src/playlist_eval.py finalize "C:\Users\isikh\Desktop\toplanti_asistani\results\playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF"`