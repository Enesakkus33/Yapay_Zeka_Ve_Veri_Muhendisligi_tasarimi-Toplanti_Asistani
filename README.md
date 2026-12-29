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
   3. HATA DÜZELTME (fixer.py)
   - Gemini tanıma hatalarını önerir; her kelime farkı ses kaydına karşı sınanır.
   - İsteğe bağlı: --glossary ile verilen alan terimleri de düzeltilir (terms.py).
                 │
                 ▼
   4. DERS NOTU ÜRETİMİ (Gemini)
   - Altı bölümlü Türkçe ders notu, özet ve kavramlar sözlüğü oluşturulur.
   - Not kaynaklara karşı denetlenir; düzeltme ancak iki bağımsız kabulle uygulanır (fixer.py).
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
* Bağımsız insan değerlendirmesi yapılmadı. Aşağıdaki puanlar yapay zekânındır (Claude) ve kör değildir.

Aynı 15 İngilizce videoda üç sürüm:

| Ölçüt | v1 | v2 | v3 |
| :--- | :---: | :---: | :---: |
| WER, ham transkript | %5,30 | %3,72 | %3,72 |
| Notun listelediği konuları işlemesi | %86,7 | %97,4 | %98,7 |
| Yapay zekâ not puanı (1-5) | 4,27 | 4,27 | 4,67 |
| Uydurma bilgi içeren not | 2/15 | 1/15 | 1/15 |

v1: Whisper `base`. v2: `large-v3-turbo`, terim listesi, not denetimi. v3: v2 ve ekran içeriği. Not puanı farkı istatistiksel olarak anlamlı değildir (v1-v3 p=0,070). v1 notları iki turda puanlandı: yalnızca metne bakan ilk turda ortalama 4,53, video karelerine de bakan ikinci turda 4,27. v2 ve v3 ekran içeriği de dikkate alınarak puanlandığı için tabloda ikinci tur kullanıldı; ilk tur puanlarıyla v1-v3 farkı p=0,69 olur. Puan gerekçeleri: `ai_eval.csv` dosyaları.

Genel hata çözücünün geliştirmede kullanılmayan iki videodaki WER değeri (insan altyazısı): İngilizce %1,89'dan %1,74'e, Türkçe %10,31'den %8,97'ye.

Ayrıntılı rapor: `results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF/REPORT.md`

---

## 🚀 Değerlendirmeyi Çalıştırma

```bash
# Testler
python tests/test_core.py

# v1, v2 ve v3 karşılaştırması (API çağrısı yapmaz). Depoya eklenmeyen outputs/ klasörlerini gerektirir:
python results/v2/karsilastir.py

# Kayıtlı transkriptlerden metrikleri yeniden hesaplamak için (API çağrısı yapmaz).
# Klasördeki tabloların üzerine yazar; makaledeki v1 sonuçlarını korumak için results/playlist_* üzerinde çalıştırmayın:
python src/playlist_eval.py reeval results/v2/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF --no-embeddings

# Makaledeki WER ve terim düzeltme tabloları (scipy gerektirir):
python results/makale_analizi/analiz.py

# manual_eval.csv içindeki "EVET" satırları elle puanlandıktan sonra:
python src/playlist_eval.py finalize results/playlist_PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF
```

Görev çıkarımı (`src/extract.py`, `src/dates.py`, `src/run_baseline.py`) kısa sentetik toplantı metinleriyle denenmiş ek bir modüldür. Ders videolarında değerlendirilmemiştir.

---

## 💻 Kullanım (Canlı Asistan)

### Kurulum

Python 3.10 veya üstü ve PATH'te FFmpeg gerekir. Windows'ta:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python tests/test_core.py
```

`.env` içindeki `GEMINI_API_KEY` alanına [Google AI Studio](https://aistudio.google.com/app/apikey)'dan aldığınız kendi anahtarınızı yazın. Ücretsiz kota Gemini 3.5 Flash-Lite için dakikada 15, günde 500 istektir (Aralık 2026); uzun videolar ve art arda denemeler bunu doldurabilir.

### Çalıştırma

YouTube bağlantısıyla uçtan uca transkript ve not üretmek için:

```bash
python main.py "https://www.youtube.com/watch?v=Amow8BJm5Go"

# Alan terimlerini de düzeltmek için:
python main.py "https://www.youtube.com/watch?v=Amow8BJm5Go" --glossary "naive bayes;p-value;random forest"
```

Varsayılan konuşma tanıma modeli `large-v3-turbo`'dur (yaklaşık 1,6 GB, ilk kullanımda indirilir). Eski modeli kullanmak için `--whisper-model base` verin.
Windows'ta NVIDIA GPU kullanmak için `pip install nvidia-cublas-cu12` gerekir; kurulu değilse işlem CPU'da sürer ve daha uzun sürebilir.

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

## Genel hata çözücü

`main.py` transkripti ve notu `src/fixer.py` ile düzeltir. Çözücü terim listesi veya alana özel kural içermez:

1. Gemini metni bölüm bölüm tarar ve hatalı satırlar için düzeltme önerir.
2. Transkriptte her kelime farkı sese göre sınanır: Whisper iki halin kayda uyma olasılığını hesaplar, ardından Gemini kaydı hangisinin öneri olduğunu bilmeden dinler.
3. Notta iki ayrı Gemini çağrısı önerileri kaynaklara ve ekran karelerine göre değerlendirir; ikisi de kabul ederse düzeltme uygulanır.

Bilinen sınır: el yazısı veya kısmen kapalı formüller yanlış okunabilir. Nottaki formülleri videoyla karşılaştırın.

Ekrandaki formül, kod ve tabloları da nota eklemek için `python main.py <URL> --slides` kullanın.

Tek bir videoda ham, kural tabanlı ve genel düzeltmeyi altyazıya karşı ölçmek için:

```bash
python src/single_test.py <URL> --output-dir results/genel_test
```

`results/genel_test/` altındaki `fFeV8WxIZLk` (İngilizce) ve `S4teCd9Zypk` (Türkçe) kör testlerdir. Diğer dört video geliştirmede kullanıldı; onların raporları çözücünün ara sürümlerinden kalmadır. `fFeV8WxIZLk` notundaki denklem hatalıdır.

Makaledeki v1/v2/v3 karşılaştırması (`src/playlist_eval.py`) bu çözücüyü kullanmaz; eski terim düzeltme ve denetim adımlarıyla üretilmiştir.
