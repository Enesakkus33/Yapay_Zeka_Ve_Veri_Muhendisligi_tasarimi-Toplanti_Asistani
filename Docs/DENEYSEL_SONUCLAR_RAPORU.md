> **Düzeltme notu (23.12.2026):** Bu belge projenin eski, toplantı odaklı sürümünü anlatır. İçindeki sayılar güncel sonuç dosyalarıyla doğrulanamamıştır; güncel sonuçlar için `README.md` dosyasına bakın.

# 📊 Deneysel Değerlendirme ve Metrik Raporu

**Proje:** Türkçe Toplantılar için Yapay Zeka Destekli Toplantı Asistanı  
**Ekip:** Mehmet Hanifi IŞIK (230292029), Enes AKKUŞ (230291025)  
**Tarih:** 16 Aralık 2026  

---

## 1. Deney Tasarımı ve Veri Kümeleri

Bu rapor, sistemin hem büyük ölçekli video/ders kayıtları üzerindeki performansını hem de Proje Öneri Formu’nda tanımlanan nicel hedefleri değerlendirmek üzere yürütülen deneylerin sonuçlarını içerir.

### 1.1. Deney Kümesi A — Büyük Ölçekli Teknik Video Derlemi (`StatQuest: Machine Learning`)
* **Kaynak:** [StatQuest Machine Learning Playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) (`--limit 50`)
* **Kapsam:** 50 videodan **46 video (%92.0)** uçtan uca işlendi (4 video indirme/format kaynaklı hata verdi).
* **Toplam Süre ve Hacim:**
  * Toplam ses süresi: **557.6 dakika (~9.29 saat)** | Video başına ort. **12.12 dk** (min `0.70` dk, medyan `11.56` dk, maks `27.44` dk).
  * Üretilen transkript: **6,276 segment**, **73,497 kelime** (ort. `1,597.8` kelime/video, konuşma hızı ort. `130.9` kelime/dk).
  * Üretilen Türkçe ders notu: **39,281 kelime** (ort. `853.9` kelime/video).
* **Altyazı Referans Dağılımı:**
  * **İnsan-yazımı manuel İngilizce altyazı (Altın Referans):** **12 video** (`Gv9_4yMHFhI`, `fSytzGwwBVw`, `vP06aMoz4v8`, `EuBBz3bI-aA`, `PaFPbb66DxQ`, `zITIFTsivN8`, `vN5cNN2-HWE`, `FgakZw6K1QQ`, `i4iUvjsGCMc`, `4b5d3muPQmA`, `HVXime0nQeI`, `_L39rN6gz7Y`).
  * **YouTube otomatik İngilizce altyazı (Çapraz-ASR Referansı):** **34 video**.
* **Donanım ve Modeller:**
  * ASR: `faster-whisper` (`base`, `cpu` / `int8`, `vad_filter=True`, `condition_on_previous_text=False`).
  * LLM: `gemini-3.5-flash-lite` (46/46 videoda başarılı).
  * Anlamsal Benzerlik: `gemini-embedding-001` (44/46 videoda ölçüldü).

### 1.2. Deney Kümesi B — Türkçe Toplantı Görev Çıkarımı ve Önceliklendirme (`m001_tr`)
* **Kaynak:** [data/sample/ref/m001_tr.txt](file:///c:/Users/isikh/Desktop/toplanti_asistani/data/sample/ref/m001_tr.txt) ve [data/sample/tasks/m001_tr.json](file:///c:/Users/isikh/Desktop/toplanti_asistani/data/sample/tasks/m001_tr.json) (`--skip-asr` ile referans metin üzerinden görev, özet ve önceliklendirme ablasyonu).
* **Karşılaştırılan Yaklaşımlar:** Kural Tabanlı, Yalnızca LLM (`llm`), Melez (`hybrid`: kural aciliyet/tarih sinyali + LLM önceliği).

---

## 2. Değerlendirme Metodolojisi ve Düzeltilen Ölçüm Sorunları

İlk 50 videoluk koşuda tespit edilen metrik ve araç hataları düzeltilerek yeniden değerlendirme (`reeval`) uygulanmıştır:

1. **Aynı-Dil Altyazı Eşleşmesi ve Manuel/Otomatik Ayrımı:**
   * İlk altyazı çekiminde format hatası (`ignore_no_formats_error: True` eksikliği) ve çapraz-dil eşleşmesi (`HMOI_lkzW08` ve `4jRBRDbJemM` videolarında İngilizce transkriptin manuel Türkçe altyazıyla kıyaslanması) giderildi.
   * Referanslar artık yalnızca konuşma diliyle aynı dilde (`asr_lang = en`) alınmakta ve insan-yazımı **manuel altyazılar (`n=12`)** otomatik altyazılardan ayrı raporlanmaktadır.
2. **Sözlük Tabanlı Terim Düzeltme (`src/terms.py`) Hatasının Giderilmesi:**
   * Çok kelimeli bulanık eşleştirmede (`fuzz.ratio >= 85`), uzun tek kelimelik terimlerin yanındaki kısa fonksiyon kelimelerini yutması (`"sensitivity is"` → `"sensitivity"`, `"on StatQuest"` → `"StatQuest"`) engellendi. Sözlük kelime sayısına göre gruplandırıldı ve stopword koruması eklendi.
3. **Çapraz-Dilli (EN → TR) Özet Değerlendirmesi:**
   * StatQuest videolarında konuşma **İngilizce**, üretilen ders notu **Türkçe** olduğu için sözlüksel kelime örtüşmesine dayalı `summary_rouge_l` (`0.010`) dil farkı nedeniyle geçersizdir.
   * Bunun yerine çok dilli **`gemini-embedding-001` kosinüs benzerliği** (`semantic_sim_summary` ve `semantic_sim_notes`) eklenmiş; `grounding_rate` ise parantezli çift-dilli ifadeleri (`**Decision Tree (Karar Ağacı):**`) ayrıştıracak biçimde güncellenmiştir.
4. **Süre Kırılımı (Ağ İndirmesi vs. Yapay Zeka İşleme):**
   * Ağ hızına bağlı YouTube ses indirme süresi ayrılarak, doğrudan sistem performansını yansıtan **ASR + LLM işlem süresi** 10 dakikalık kayda normalize edilmiştir.

---

## 3. Deney 1: 46 Videoluk ASR ve Ders Notu Sonuçları

Kaynak dosyalar: [REPORT.md](file:///c:/Users/isikh/Desktop/toplanti_asistani/results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF/REPORT.md), [summary_metrics.json](file:///c:/Users/isikh/Desktop/toplanti_asistani/results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF/summary_metrics.json), [metrics_table.csv](file:///c:/Users/isikh/Desktop/toplanti_asistani/results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF/metrics_table.csv).

### 3.1. ASR Doğruluğu, Terim Başarımı ve Hız

| Kategori | Metrik | Sayı (`n`) | Ortalama | Medyan | Min – Maks | P95 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **ASR (Manuel Altyazı)** | Ham WER (`caption_wer_raw`) | 12 | **%8.4** | %7.7 | %3.3 – %17.1 | %15.2 |
| **ASR (Manuel Altyazı)** | Düzeltilmiş WER (`caption_wer`) | 12 | **%8.5** | %7.7 | %2.5 – %16.1 | %15.1 |
| **ASR (Manuel Altyazı)** | Karakter Hata Oranı (`caption_cer`) | 12 | **%6.0** | %4.8 | %1.1 – %14.5 | %13.7 |
| **ASR (Manuel Altyazı)** | Altyazı ROUGE-L | 12 | **0.948** | 0.947 | 0.916 – 0.982 | 0.976 |
| **ASR (Otomatik Altyazı)** | Düzeltilmiş WER | 34 | **%7.1** | %6.6 | — | %11.4 |
| **ASR (Tüm Altyazılar)** | Ham WER | 46 | **%7.0** | %6.6 | %2.5 – %17.1 | %13.7 |
| **ASR (Tüm Altyazılar)** | Düzeltilmiş WER | 46 | **%7.4** | %6.7 | %2.5 – %16.1 | %13.8 |
| **ASR (Tüm Altyazılar)** | Karakter Hata Oranı (`caption_cer`) | 46 | **%4.7** | %4.0 | %1.1 – %14.5 | %9.8 |
| **Terim (Manuel Altyazı)** | Ham Terim Doğruluğu | 12 | **%91.2** | %100.0 | %60.0 – %100.0 | %100.0 |
| **Terim (Manuel Altyazı)** | Düzeltilmiş Terim Doğruluğu (`terms.py`) | 12 | **%100.0** | %100.0 | %100.0 – %100.0 | %100.0 |
| **Terim (Tüm Altyazılar)** | Ham Terim Doğruluğu | 46 | **%88.8** | %90.5 | %50.0 – %100.0 | %100.0 |
| **Terim (Tüm Altyazılar)** | Düzeltilmiş Terim Doğruluğu (`terms.py`) | 46 | **%97.5** | %100.0 | %75.0 – %100.0 | %100.0 |
| **ASR İçsel Güven** | Ortalama Segment Log-Prob | 46 | **-0.188** | -0.183 | -0.355 – -0.158 | -0.164 |
| **ASR İçsel Güven** | Düşük Güvenli Segment Oranı (`low_conf`) | 46 | **%0.0** | %0.0 | %0.0 – %0.0 | %0.0 |
| **ASR İçsel Güven** | Tekrar / Döngü Oranı (`repetition`) | 46 | **%4.7** | %4.3 | %0.0 – %13.5 | %10.9 |
| **Hız** | Gerçek Zaman Faktörü (`RTF`) | 46 | **0.052** | 0.050 | 0.046 – 0.077 | 0.067 |
| **Hız** | 10 dk Kayıt Başına ASR Süresi (sn) | 46 | **31.5 sn** | 30.0 sn | 27.3 – 46.1 sn | 40.3 sn |
| **Hız** | LLM Yanıt Süresi (sn) | 46 | **9.0 sn** | 8.4 sn | 3.6 – 19.6 sn | 14.3 sn |
| **Hız** | 10 dk Başına ASR+LLM Süresi (indirme hariç) | 46 | **41.4 sn** | 39.1 sn | 32.7 – 88.6 sn | 55.0 sn |
| **Hız** | 10 dk Başına Toplam Süre (indirme dahil) | 46 | **157.7 sn** | 98.5 sn | 53.8 – 607.7 sn | 497.6 sn |

### 3.2. Ders Notu Kalitesi (EN Transkript → TR Ders Notu)

| Metrik | Sayı (`n`) | Ortalama | Medyan | Min – Maks | P95 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Yapısal Bölüm Bütünlüğü (6 Bölüm)** | 46 | **%100.0** | %100.0 | %100.0 – %100.0 | %100.0 |
| **Anlamsal Benzerlik — Özet (`Genel Özet` ↔ Transkript)** | 44 | **0.811** | 0.817 | 0.732 – 0.846 | 0.837 |
| **Anlamsal Benzerlik — Tam Not (`Bölüm 2` ↔ Transkript)** | 44 | **0.849** | 0.853 | 0.777 – 0.876 | 0.874 |
| **Sözlüksel Grounding (Çapraz-Dilli Bilgi Amaçlı)** | 46 | **%64.1** | %63.1 | %27.3 – %94.7 | %85.6 |
| **Sıkıştırma Oranı (Not Kelime / Transkript Kelime)** | 46 | **0.767** | 0.556 | 0.289 – 6.654 | 1.276 |

### 3.3. Öne Çıkan Manuel Altyazılı Örnekler

* **En İyi WER Örnekleri (Manuel Referans):**
  * `EuBBz3bI-aA` (*Bias and Variance*): Ham WER `%3.28` → Düzeltilmiş WER **`%2.49`**, Terim Doğruluğu **`%100.0`**.
  * `Gv9_4yMHFhI` (*Intro to ML*): Ham WER `%5.50` → Düzeltilmiş WER **`%5.16`**, Terim Doğruluğu **`%100.0`**.
  * `HVXime0nQeI` (*K-nearest neighbors*): Terim Doğruluğu `%83.3` → **`%100.0`**, WER `%5.36`.
  * `fSytzGwwBVw` (*Cross Validation*): Terim Doğruluğu `%80.0` → **`%100.0`**, WER `%6.41` → **`%6.28`**.
* **En Zorlu Örnekler:**
  * `4b5d3muPQmA` (*K-means clustering*, manuel): WER `%16.1`, Terim Doğruluğu `%80.0` → **`%100.0`**.
  * `PWvfrTgaPBI` (*Sing-a-Long*, 0.70 dk şarkı): Kısa şarkı formatı nedeniyle en düşük anlamsal benzerlik (`0.732` özet / `0.777` tam not) ve en yüksek sıkıştırma oranı (`6.65x`).

---

## 4. Deney 2: Türkçe Toplantı Görev Çıkarımı ve Önceliklendirme Ablasyonu (`m001_tr`)

Kaynak: [results/ablation_priority.json](file:///c:/Users/isikh/Desktop/toplanti_asistani/results/ablation_priority.json).

| Yöntem | `WER_fixed` | `term_acc` | `task_F1_loose` | `task_F1_strict` | `ROUGE_1` | `ROUGE_2` | `ROUGE_L` | `source_link_rate` | `priority_acc` | `priority_macro_f1` | Süre (sn) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kural Tabanlı** | %0.0 | %100.0 | **1.000** | **1.000** | 0.718 | 0.711 | **0.718** | **%100.0** | **%100.0** | **1.000** | 0.01 |
| **LLM (`llm`)** | %0.0 | %100.0 | **1.000** | **1.000** | 0.563 | 0.340 | **0.354** | **%100.0** | %75.0 | 0.600 | 10.27 |
| **LLM (`hybrid`)** | %0.0 | %100.0 | **1.000** | **1.000** | 0.571 | 0.360 | **0.374** | **%100.0** | **%100.0** | **1.000** | 3.41 |

> **Ablasyon Bulgusu:** Melez önceliklendirme (`hybrid`), yalnızca LLM yaklaşımının göreli tarih/aciliyet sinyallerinde kaçırdığı bir öncelik kararını düzelterek doğruluğu **%75.0 → %100.0** (`Macro-F1: 0.600 → 1.000`) seviyesine yükseltmiştir.

---

## 5. Proje Öneri Formu Hedefleri ile Karşılaştırma Özeti

| Öneri Formu Metriği | Hedef Eşik | Mevcut En Güncel Ölçüm | Durum ve Bilimsel Kapsam Notu |
| :--- | :---: | :--- | :--- |
| **WER** | $\le \%20.0$ | StatQuest Manuel (`n=12`): **%8.5** \| Tümü (`n=46`): **%7.4** | ✅ **Başarılı** (İngilizce `base` model; Türkçe toplantı ses seti ayrıca ölçülmeli) |
| **Terim Doğruluğu** | $\ge \%80.0$ | Manuel (`n=12`): **%91.2 → %100.0** \| Tümü (`n=46`): **%97.5** | ✅ **Başarılı** (`terms.py` düzeltmesiyle belirgin artış; TR-EN code-switching seti eklenmeli) |
| **Görev Çıkarımı F1** | $\ge 0.70$ | Türkçe toplantı örneği (`m001_tr`): **1.000** (Loose & Strict) | ⚠️ **Kısmi** (Yalnızca 1 sentetik toplantıda ölçüldü; 5–8 gerçek kayıt ile genişletilmeli) |
| **Özet Kalitesi (ROUGE-L)** | $\ge 0.35$ | `m001_tr` LLM (`hybrid`): **0.374** \| StatQuest Emb. Sim.: **0.811–0.849** | ⚠️ **Kısmi** (StatQuest çapraz-dilli olduğu için embedding kullanıldı; Türkçe çoklu referans özet gerekli) |
| **Kaynak Cümle Bağlantı Oranı** | $\ge \%90.0$ | `m001_tr`: **%100.0** | ⚠️ **Kısmi** (Görev çıkarımı için tanımlı; 5–8 gerçek toplantıda doğrulanmalı) |
| **İşlem Süresi (10 dk için)** | $\le 180\text{ sn}$ | ASR+LLM: ort. **41.4 sn** (p95 **55.0 sn**) \| İndirme dahil: **157.7 sn** | ✅ **Başarılı** (CPU `int8` üzerinde dahi hedefin 4 kat altında) |

---

## 6. Makale Yayını İçin Sıradaki Adımlar

1. **İnsan Değerlendirmesi (`manual_eval.csv`):** [manual_eval.csv](file:///c:/Users/isikh/Desktop/toplanti_asistani/results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF/manual_eval.csv) dosyasında `EVET` işaretli 15 tabakalı örnek için elle puanların girilmesi ve `python src/playlist_eval.py finalize results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF` komutuyla korelasyon tablosunun üretilmesi.
2. **Türkçe Code-Switching ASR & Özet Deneyi:** Türkçe `Yapay Zeka Eğitim Serisi` (`PLh9ECzBB8tJOtaD6DFxqRdP7QHIaBFcbW`) üzerinde 10–15 video ve Whisper model ablasyonu (`tiny` vs `base` vs `small`) çalıştırılması.
3. **5–8 Gerçek/Rol Yapma Türkçe Toplantı Kaydı:** Öneri Formu’nda planlanan 2–3 saatlik Türkçe toplantı test setinin `data/` altına eklenerek `python src/run_baseline.py --all --ablation-priority` ile çalıştırılması.
