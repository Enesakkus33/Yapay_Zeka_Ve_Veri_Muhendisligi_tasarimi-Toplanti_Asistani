# 🎓 Ders Videolarından Türkçe Not Üreten Asistan
### Ders Videosunu Zaman Damgalı Transkripte ve Yapılandırılmış Türkçe Ders Notuna Dönüştüren Uçtan Uca Sistem

> **Proje Ekibi:** Mehmet Hanifi IŞIK (230292029), Enes AKKUŞ (230291025)  
> **Ders:** Yapay Zeka ve Veri Mühendisliği Tasarımı  
> **Hedef:** Ders videolarını yerelde metne dönüştüren ve Türkçe ders notu üreten düşük maliyetli asistan. Not üretimi için transkript metni Gemini API'ye gönderilir.

---

## 🏗️ Sistem Mimarisi ve Akış Şeması

```text
[ Ders Videosu / Oynatma Listesi Bağlantısı ]
                 │
                 ▼
   1. SES ÖN İŞLEME & AYIKLAMA (yt-dlp / FFmpeg)
   - Videodan hafif ses akışı ayıklanır.
                 │
                 ▼
   2. YEREL TRANSKRİPSİYON (Faster-Whisper int8 / GPU)
   - İnternet gerektirmeden, gizlilik odaklı konuşmadan metne (ASR) dönüştürme.
   - Zaman damgalı [00:00] ham transkript üretimi.
                 │
                 ▼
   3. TERİM VE ÖZEL İSİM DÜZELTME (terms.py - Fuzzy Matching)
   - İsteğe bağlı: --glossary ile verilen alan terimleri düzeltilir.
                 │
                 ▼
   4. DERS NOTU ÜRETİMİ (Gemini)
   - Altı bölümlü Türkçe ders notu, özet ve kavramlar sözlüğü oluşturulur.
                 │
                 ▼
   5. ÇIKTI (Markdown .md)
   - output/ klasöründe hem birebir transkript hem yapılandırılmış notlar saklanır.
```

---

## 📊 Deneysel Sonuçlar

StatQuest "Machine Learning" oynatma listesinden 46 İngilizce video (557,6 dakika), Faster-Whisper `base`, CPU/int8.
WER, insan yazımı altyazısı olan 12 videoda doğruluğu; otomatik altyazılı 34 videoda yalnızca iki sistemin uyumunu gösterir.

| Ölçüt | Ham transkript | Terim düzeltmeli |
| :--- | :---: | :---: |
| WER, insan yazımı altyazı (n=12) | %5,31 | %4,91 |
| WER, otomatik altyazı (n=34) | %4,17 | %3,88 |
| Terim geçiş duyarlılığı (n=46) | %83,7 | %90,6 |
| Terim geçiş kesinliği (n=46) | %98,6 | %95,2 |
| Terim geçiş F1 (n=46) | %90,5 | %92,8 |

* 10 dakikalık video için konuşma tanıma ve not üretimi: ortalama 41,4 sn (indirme hariç).
* Terim düzeltme kuralları aynı derlemdeki hatalardan türetildi; başka bir derlemde doğrulanmadı.
* Notların olgusal doğruluğu için 15 videoluk elle değerlendirme henüz yapılmadı.

Ayrıntılı rapor: `results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF/REPORT.md`

---

## 🚀 Değerlendirmeyi Çalıştırma

```bash
# Testler
python tests/test_core.py

# Kayıtlı transkriptlerden metrikleri yeniden hesaplamak için (API çağrısı yapmaz):
python src/playlist_eval.py reeval results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF --no-embeddings

# Makaledeki WER ve terim düzeltme tabloları (scipy gerektirir):
python results/makale_analizi/analiz.py

# manual_eval.csv içindeki "EVET" satırları elle puanlandıktan sonra:
python src/playlist_eval.py finalize results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF
```

Görev çıkarımı (`src/extract.py`, `src/dates.py`, `src/run_baseline.py`) kısa sentetik toplantı metinleriyle denenmiş ek bir modüldür. Ders videolarında değerlendirilmemiştir.

---

## 💻 Kullanım (Canlı Asistan)

YouTube bağlantısıyla uçtan uca transkript ve not üretmek için:

```bash
python main.py "https://www.youtube.com/watch?v=Amow8BJm5Go"

# Alan terimlerini de düzeltmek için:
python main.py "https://www.youtube.com/watch?v=Amow8BJm5Go" --glossary "naive bayes;p-value;random forest"
```

Çıktı `output/` klasörüne iki bölümlü olarak kaydedilir:
* **BÖLÜM 1:** Whisper AI ile çıkarılmış zaman damgalı `[00:00]` tam transkript.
* **BÖLÜM 2:** Google Gemini ile çıkarılmış yapılandırılmış ders notu, özet, anahtar kavramlar ve sınav/mülakat soruları.

---

## 🛠️ Teknoloji Yığını

* **Konuşma Tanıma (ASR):** Faster-Whisper (OpenAI Whisper + CTranslate2 int8/CUDA)
* **Büyük Dil Modeli (LLM):** Google Gemini 3.5 Flash / Flash-Lite / 2.5 Flash
* **Ses & Medya İşleme:** yt-dlp, FFmpeg, PyAV
* **Değerlendirme & NLP:** RapidFuzz, Pandas

---

## 📄 Lisans
Bu proje [Yapay Zeka ve Veri Mühendisliği Tasarımı Dersi](https://github.com/Enesakkus33/Yapay_Zeka_Ve_Veri_Muhendisligi_tasarimi-Toplanti_Asistani) kapsamında açık kaynak olarak geliştirilmiştir.
