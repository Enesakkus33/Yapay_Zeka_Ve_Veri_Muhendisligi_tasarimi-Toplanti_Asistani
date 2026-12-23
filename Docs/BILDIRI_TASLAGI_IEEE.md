> **Düzeltme notu (23.12.2026):** Bu belge projenin eski, toplantı odaklı sürümünü anlatır. İçindeki sayılar güncel sonuç dosyalarıyla doğrulanamamıştır; güncel sonuçlar için `README.md` dosyasına bakın.

# 📄 IEEE Bildiri Taslağı (SIU / UBMK / ASYU Formatına Uygun)

> **Not:** Bu taslak IEEE Türkiye konferansları (**SIU**, **UBMK**, **ASYU**) çift sütunlu bildiri yapısına uygun olarak hazırlanmıştır. Halihazırda ölçülen tüm veriler ([DENEYSEL_SONUCLAR_RAPORU.md](file:///c:/Users/isikh/Desktop/toplanti_asistani/docs/DENEYSEL_SONUCLAR_RAPORU.md)) doğrudan yerleştirilmiş; makale gönderimi öncesinde tamamlanması gereken ek deney alanları **`[EK DENEY]`** etiketiyle açıkça işaretlenmiştir.

---

## Başlık Önerileri

* **Türkçe:** Türkçe ve Çok Dilli Konuşmalar İçin Yerel ASR ve Kaynak Doğrulamalı Büyük Dil Modeli Tabanlı Uçtan Uca Toplantı ve Ders Asistanı
* **İngilizce:** *An End-to-End Meeting and Lecture Assistant Based on Local ASR and Source-Grounded Large Language Models for Turkish and Multilingual Speech*

**Yazarlar:** Mehmet Hanifi IŞIK, Enes AKKUŞ *(Çift taraflı kör hakemlik sürecinde gönderim sürümünden yazar ve kurum bilgileri çıkarılmalıdır.)*

---

## Özetçe

Toplantı ve teknik eğitim kayıtlarının manuel olarak not alınması zaman alıcıdır ve kararların, sorumluların veya teknik terimlerin kaybolmasına yol açar. Mevcut ticari çözümler çoğunlukla yüksek maliyetli olup ses verisini harici sunuculara göndermekte; ayrıca Türkçe gibi eklemeli dillerde, Türkçe-İngilizce karışık teknik terimlerde (*code-switching*) ve göreli tarih ifadelerinde başarım kaybı yaşamaktadır. Bu çalışmada, gizlilik odaklı yerel konuşmadan metne dönüştürme (`Faster-Whisper int8`) ile büyük dil modeli (`Google Gemini`) tabanlı yapılandırılmış özetleme, ders notu üretimi, görev çıkarımı ve melez önceliklendirmeyi birleştiren uçtan uca bir sistem sunulmaktadır. Önerilen mimari; ses etkinliği algılama (VAD) ve tekrar bastırma ile ASR halüsinasyonlarını azaltmakta, kelime-uzunluğu gruplamalı bulanık terim düzeltme modülüyle alan terimi doğruluğunu artırmakta, göreli tarihleri takvim tarihine çözümlemekte ve her çıkarılan görevi transkriptteki kaynak cümleye bağlamaktadır. Sistem, 46 teknik eğitim videosundan oluşan ~9.3 saatlik (73,497 kelimelik) bir derlem ve Türkçe toplantı örneklemi üzerinde değerlendirilmiştir. Deneysel sonuçlar, yerel CPU üzerinde 10 dakikalık kayıt için yalnızca 41.4 sn (ASR+LLM) işlem süresiyle insan-yazımı manuel altyazılı altkümede (`n=12`) %8.5 kelime hata oranı (WER) ve %100.0 terim doğruluğu elde edildiğini göstermektedir. Çok dilli embedding benzerliği (`gemini-embedding-001`) ile çapraz-dilli özetlerde 0.811–0.849 anlamsal koruma sağlanırken, melez önceliklendirme yalnızca LLM yaklaşımına kıyasla öncelik doğruluğunu %75.0'ten %100.0'e yükseltmiştir.

**Anahtar Kelimeler:** Konuşmadan Metne (ASR), Whisper, Büyük Dil Modelleri (LLM), Toplantı Özetleme, Görev Çıkarımı, Terim Düzeltme, Kaynak Doğrulama.

---

## Abstract

Manual note-taking during meetings and technical lectures is time-consuming and frequently leads to lost decisions, ambiguous assignees, and distorted technical terminology. Existing commercial tools are often subscription-based, transmit raw audio to external servers, and suffer performance degradation on agglutinative languages such as Turkish, Turkish-English technical code-switching, and relative date expressions. This paper presents an end-to-end pipeline combining privacy-preserving local automatic speech recognition (`Faster-Whisper int8`) with large language model (`Google Gemini`) structured summarization, action-item extraction, and hybrid prioritization. The proposed architecture mitigates ASR hallucinations via voice activity detection (VAD) and repetition suppression, improves domain terminology accuracy using a word-length-grouped fuzzy term correction module, resolves relative dates into ISO calendar dates, and enforces transcript-level source grounding for extracted tasks. We evaluate the system on a 46-video (~9.3 hours, 73,497 words) technical lecture corpus and a Turkish meeting benchmark. Experimental results demonstrate an average processing time of 41.4 s (ASR+LLM) per 10 minutes of audio on CPU, achieving 8.5% word error rate (WER) and 100.0% term accuracy on human-captioned recordings (`n=12`). Furthermore, cross-lingual summary preservation reaches 0.811–0.849 cosine similarity (`gemini-embedding-001`), while hybrid prioritization improves priority accuracy from 75.0% (LLM-only) to 100.0%.

**Keywords:** Automatic Speech Recognition (ASR), Whisper, Large Language Models (LLM), Meeting Summarization, Action-Item Extraction, Term Post-Correction, Source Grounding.

---

## I. Giriş

Kurumsal toplantılar ve teknik eğitim oturumları bilgi üretiminin temel kanallarından biri olmasına karşın, bu oturumlarda alınan kararların ve aksiyon maddelerinin takibi çoğunlukla manuel not almaya dayanmaktadır. Bu durum önemli görevlerin sahipsiz kalmasına, teslim tarihlerinin unutulmasına ve teknik kavramların yanlış kaydedilmesine yol açmaktadır.

Son yıllarda büyük ölçekli zayıf denetimli konuşma tanıma modelleri (ör. Whisper [1]) ile büyük dil modellerinin (LLM) [2] birleşimi otomatik toplantı asistanlarının önünü açmıştır. Ancak bu bileşenlerin uçtan uca bir sistemde birleştirilmesi sırasında dört temel araştırma ve mühendislik problemi ortaya çıkmaktadır:

1. **Veri Gizliliği ve Maliyet:** Ham toplantı sesinin bulut tabanlı ücretli ASR servislerine gönderilmesi kurumsal veri gizliliği (KVKK) açısından risk oluşturmaktadır.
2. **ASR Halüsinasyonları ve Alan Terimleri:** Whisper benzeri modeller sessiz veya gürültülü bölümlerde anlamsız tekrar döngüleri üretebilmekte [3], ayrıca çok dilli ortamlarda (*code-switching*) teknik terimleri fonetik benzerlik nedeniyle bozabilmektedir.
3. **LLM Halüsinasyonu ve Doğrulanabilirlik:** Uzun diyalog transkriptlerinden özet ve görev çıkarımı yapılırken LLM'lerin kaynak metinde bulunmayan görevler uydurması veya sorumluları yanlış ataması yaygın bir problemdir [4].
4. **Değerlendirme Ölçeklenebilirliği:** Çok dilli (ör. İngilizce konuşma → Türkçe ders notu) veya büyük ölçekli video kümelerinde klasik sözlüksel metrikler (ROUGE-L) dil farkı nedeniyle geçerliliğini yitirmektedir.

Bu çalışmada söz konusu problemlere yönelik olarak geliştirilen yerel ASR + kaynak doğrulamalı LLM hattı tanıtılmakta ve aşağıdaki özgün katkılar sunulmaktadır:
* Gizlilik dostu yerel `Faster-Whisper` (`int8`) yürütmesi ve VAD/döngü bastırma mekanizması,
* Çok kelimeli eşleştirmede komşu kısa kelimelerin yutulmasını önleyen kelime-uzunluğu gruplamalı bulanık terim düzeltme modülü (`terms.py`),
* Göreli tarih çözümleme (`dates.py`), kaynak cümle doğrulama (`verified`) ve kural + LLM sinyallerini birleştiren melez önceliklendirme stratejisi,
* 46 videoluk gerçek dünya derlemi üzerinde manuel/otomatik altyazı ayrımlı ASR doğrulaması ve çok dilli anlamsal embedding tabanlı özet değerlendirmesi.

---

## II. İlgili Çalışmalar

**Konuşmadan Metne ve Türkçe ASR:** Radford vd. [1] tarafından geliştirilen Whisper mimarisi çok dilli konuşma tanımada güçlü bir temel oluşturmuştur; Bain vd. [5] ise uzun kayıtlarda zaman hizalı bölütleme için WhisperX yaklaşımını önermiştir. Bununla birlikte Koenecke vd. [3], Whisper'ın özellikle sessiz veya düşük güvenli segmentlerde metin uydurma (halüsinasyon) eğilimini ortaya koymuş; Jasiński vd. [6] ise bu halüsinasyonların metin ve model içi sinyallerle tespitini incelemiştir. Türkçe gibi eklemeli ve zengin biçimbilimli dillerde Whisper başarımını artırmak için Polat vd. [7] LoRA tabanlı ince ayar ile WER/CER düşüşü sağlamıştır. Açıkgöz vd. [8] düşük kaynaklı uyarlama bağlamında Türkçe LLM stratejilerini incelemiştir. Çalışmamız, model ağırlıklarını yeniden eğitmeye gerek kalmadan sözlük enjeksiyonu ve kelime-uzunluğu korumalı bulanık son-düzeltme ile düşük maliyetli bir alternatif sunmaktadır.

**Toplantı Özetleme ve Bilgi Çıkarımı:** AMI [9] ve QMSum [10] gibi toplantı derlemleri, toplantı özetlemenin çok konuşmacılı ve dağınık söylem yapısı nedeniyle haber özetlemeden ayrıldığını göstermektedir. LLM'lerin birkaç örnekle yapılandırılmış bilgi çıkarımı yapabilmesi [2] görev çıkarımını hızlandırsa da, Gong vd. [4] standart sözlüksel metriklerin (ROUGE) toplantı özetlerindeki olgusal tutarsızlıkları ve uydurma aksiyon maddelerini yakalamada yetersiz kaldığını vurgulamıştır. Çalışmamızda bu boşluğu kapatmak üzere her görev için kaynak cümle doğrulaması ve çapraz-dilli değerlendirmede anlamsal embedding benzerliği uygulanmıştır.

---

## III. Önerilen Sistem Mimarisi

Önerilen sistem altı aşamalı modüler bir işlem hattı (*pipeline*) olarak tasarlanmıştır:

```text
[ Ses / Video Kaydı ]
         │
         ▼
1. Ses Ayıklama & Ön İşleme (yt-dlp / FFmpeg)
   - Hafif ses akışı (MP3, <=128 kbps) ve varsa referans altyazı çıkarımı
         │
         ▼
2. Yerel Transkripsiyon (Faster-Whisper int8 + VAD)
   - vad_filter=True, condition_on_previous_text=False (döngü engelleme)
   - Segment güven skorları (avg_logprob, no_speech_prob, low_conf)
         │
         ▼
3. Terim ve Özel İsim Düzeltme (terms.py)
   - Kelime sayısına göre gruplanmış sözlük + stopword korumalı bulanık eşleştirme
         │
         ▼
4. Bağlam Yönetimi & Parçalama (processor.py)
   - Uzun kayıtlarda (>12,000 kelime) satır/cümle sınırına saygılı chunking
         │
         ▼
5. LLM Özetleme & Görev Çıkarımı (summarizer.py & extract.py)
   - 6 bölümlü yapılandırılmış ders/toplantı notu (map-reduce özetleme)
   - JSON görev çıkarımı + göreli tarih çözümleme (dates.py) + kaynak doğrulama
         │
         ▼
6. Melez Önceliklendirme & Değerlendirme Çıktısı (evaluate.py)
   - Kural (aciliyet + tarih yakınlığı) + LLM öncelik birleşimi
   - Markdown/JSON çıktı ve otomatik + insan değerlendirme raporları
```

### A. Yerel ASR ve Halüsinasyon Kontrolü
Ses kayıtları yerel ortamda `Faster-Whisper` (`int8` nicemleme) ile işlenir. Boşluklarda tekrar döngülerini önlemek amacıyla `vad_filter=True` ve `condition_on_previous_text=False` parametreleri etkinleştirilir. Her segment için ortalama log-olasılığı (`avg_logprob < -1.0`) ve konuşma yokluğu olasılığı (`no_speech_prob > 0.6`) izlenerek düşük güvenli segmentler işaretlenir.

### B. Kelime-Uzunluğu Korumalı Bulanık Terim Düzeltme (`terms.py`)
Alan terimlerini düzeltmek amacıyla uygulanan klasik $n$-gram bulanık eşleştirme (`fuzz.ratio >= 85`), uzun tek kelimelik terimlerin yanındaki kısa fonksiyon kelimelerini yutma riski taşır (örneğin `"sensitivity is"` ifadesinin `"sensitivity"` ile %88 benzerlik üzerinden eşleşip `"is"` kelimesini silmesi). Önerilen yöntemde sözlük terimleri kelime sayılarına göre gruplanır; $n$-gram dilimleri yalnızca aynı kelime sayısındaki adaylarla eşleştirilir ve iki kelimeli birleşik terim düzeltmelerinde (ör. `"stat quest"` → `"StatQuest"`) baş/son kelimelerin durak kelime (*stopword*) olmaması şartı aranır. Kısa kelimelerde (`len <= 4`) yanlış pozitif değişimleri engellemek için eşik %95'e yükseltilir.

### C. Göreli Tarih Çözümleme, Kaynak Bağlama ve Melez Önceliklendirme
Toplantı metinlerindeki *"yarın"*, *"haftaya Cuma"*, *"3 gün sonra"* gibi ifadeler toplantı tarihine (`meeting_date`) göre ISO-8601 takvim tarihine (`YYYY-MM-DD`) dönüştürülür (`dates.py`). Sorumlusu açıkça belirtilmeyen görevler rastgele atama yerine `"atanmadı"` etiketi alır. Çıkarılan her görev için LLM'den transkriptteki kaynak cümlenin (`source`) döndürülmesi istenir ve bu cümle transkript ile tam/bulanık (`>= 0.80` benzerlik) eşleştirmeden geçirilerek `verified` bayrağı atanır. Önceliklendirmede (`hybrid`), kural tabanlı aciliyet/tarih sinyali ile LLM'nin bağlamsal öncelik tahmini birleştirilir.

---

## IV. Deneysel Kurulum

### A. Veri Kümeleri
1. **Büyük Ölçekli Teknik Video Derlemi (StatQuest ML):** 50 videodan oluşan oynatma listesinden erişilebilir **46 video** başarıyla işlenmiştir (toplam **557.6 dk / ~9.29 saat**, **6,276 segment**, **73,497 transkript kelimesi**, **39,281 ders notu kelimesi**). Bu videoların **12'sinde insan-yazımı manuel İngilizce altyazı**, **34'ünde otomatik İngilizce altyazı** mevcuttur.
2. **Türkçe Toplantı Görev & Önceliklendirme Örneklemi (`m001_tr`):** Türkçe-İngilizce karışık terimler (*PostgreSQL, Docker, migration, deploy*), göreli tarihler (*haftaya Cuma, yarın, bugün*) ve aciliyet ifadeleri içeren toplantı transkripti.
3. **`[EK DENEY — Türkçe Çoklu Toplantı ve Code-Switching Seti]`:** *Makale teslimi öncesi 5–8 adet gerçek/rol yapma Türkçe toplantı kaydı ve/veya Türkçe teknik eğitim serisi (ör. `PLh9ECzBB8tJOtaD6DFxqRdP7QHIaBFcbW`, 10–15 video) eklenerek Türkçe ses üzerinden WER, terim doğruluğu ve tek-dilli ROUGE-L değerleri tabloya eklenecektir.*

### B. Değerlendirme Metrikleri
* **ASR ve Terim:** Kelime Hata Oranı (`WER`), Karakter Hata Oranı (`CER`), Sözlük Terim Doğruluğu (`Term Accuracy` — ham ve düzeltilmiş), `RTF` (ASR süresi / video süresi), ortalama `avg_logprob`, `low_conf` oranı ve 4-gram/segment tekrar oranı.
* **Özet ve Ders Notu:** 6 bölümlü yapısal bütünlük, tek-dilli `ROUGE-1/2/L`, ve İngilizce konuşma → Türkçe not gibi çapraz-dilli durumlar için çok dilli **`gemini-embedding-001` kosinüs benzerliği**.
* **Görev ve Önceliklendirme:** Gevşek ve sıkı Görev F1 (`task_F1_loose`, `task_F1_strict`), Kaynak Cümle Bağlantı Oranı (`source_link_rate`) ve Önceliklendirme Doğruluğu / `Macro-F1`.

---

## V. Bulgular ve Tartışma

### A. 46 Videoluk Derlem Sonuçları (ASR, Terim Düzeltme, Süre ve Çapraz-Dilli Notlar)

Tablo I, 46 video üzerinde `Faster-Whisper (base, cpu/int8)` ve `Gemini 3.5 Flash-Lite` ile elde edilen sonuçları özetlemektedir.

**TABLO I: 46 Videoluk Teknik Derlem Performansı (`StatQuest`, EN Ses → TR Ders Notu)**

| Metrik | Alt Küme (`n`) | Ortalama | Medyan | P95 |
| :--- | :---: | :---: | :---: | :---: |
| **Ham WER (`caption_wer_raw`)** | Manuel (`12`) | %8.4 | %7.7 | %15.2 |
| **Düzeltilmiş WER (`caption_wer`)** | Manuel (`12`) | **%8.5** | **%7.7** | %15.1 |
| **Karakter Hata Oranı (`caption_cer`)** | Manuel (`12`) | %6.0 | %4.8 | %13.7 |
| **Düzeltilmiş WER (Tüm Altyazılar)** | Tümü (`46`) | **%7.4** | **%6.7** | %13.8 |
| **Ham Terim Doğruluğu** | Manuel (`12`) | %91.2 | %100.0 | %100.0 |
| **Düzeltilmiş Terim Doğruluğu (`terms.py`)** | Manuel (`12`) | **%100.0** | **%100.0** | **%100.0** |
| **Düzeltilmiş Terim Doğruluğu (`terms.py`)** | Tümü (`46`) | **%97.5** | **%100.0** | **%100.0** |
| **Tekrar / Döngü Oranı** | Tümü (`46`) | %4.7 | %4.3 | %10.9 |
| **Bölüm Bütünlüğü (6 Zorunlu Bölüm)** | Tümü (`46`) | **%100.0** | %100.0 | %100.0 |
| **Anlamsal Benzerlik — Özet** | `44` | **0.811** | 0.817 | 0.837 |
| **Anlamsal Benzerlik — Tam Not** | `44` | **0.849** | 0.853 | 0.874 |
| **RTF (ASR Süresi / Ses Süresi)** | Tümü (`46`) | **0.052** | 0.050 | 0.067 |
| **10 dk Kayıt Süresi (ASR+LLM, indirme hariç)** | Tümü (`46`) | **41.4 sn** | **39.1 sn** | **55.0 sn** |

Manuel altyazılı kümede (`n=12`) kelime-uzunluğu korumalı `terms.py` modülü terim doğruluğunu **%91.2'den %100.0'e** çıkarmış (tüm 46 videoda **%88.8 → %97.5**), `EuBBz3bI-aA` videosunda ise WER'i %3.28'den **%2.49**'a düşürmüştür. Aynı veri setinde sözlüksel `summary_rouge_l` değerinin 0.010 çıkması, kaynak dilin İngilizce, özet dilinin Türkçe olmasından kaynaklanmaktadır; buna karşın çok dilli embedding benzerliğinin **0.811** (özet) ve **0.849** (tam not) olması anlamsal içeriğin yüksek doğrulukla korunduğunu doğrulamaktadır.

### B. Türkçe Toplantı Görev Çıkarımı ve Önceliklendirme Ablasyonu (`m001_tr`)

Tablo II, `m001_tr` üzerinde Kural Tabanlı, Yalnızca LLM ve Melez (`hybrid`) yöntemlerin karşılaştırmasını göstermektedir.

**TABLO II: Görev Çıkarımı ve Önceliklendirme Stratejisi Karşılaştırması (`m001_tr`)**

| Yöntem | `task_F1_loose` | `task_F1_strict` | `ROUGE-L` | `source_link_rate` | `priority_acc` | `priority_macro_f1` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kural Tabanlı** | 1.000 | 1.000 | 0.718 | %100.0 | %100.0 | 1.000 |
| **LLM (`llm`)** | 1.000 | 1.000 | 0.354 | %100.0 | %75.0 | 0.600 |
| **LLM (`hybrid`)** | **1.000** | **1.000** | **0.374** | **%100.0** | **%100.0** | **1.000** |

Yalnızca LLM yaklaşımı bir görevde tarih/aciliyet önceliğini yanlış sınıflandırarak %75.0 doğrulukta (`Macro-F1: 0.600`) kalırken, kural tabanlı tarih/aciliyet sinyaliyle birleştirilen melez yaklaşım (`hybrid`) doğruluğu **%100.0**'e (`Macro-F1: 1.000`) çıkarmıştır.

### C. `[EK DENEY]` İnsan Değerlendirmesi ve Model Boyutu Ablasyonu
* `[EK DENEY 1 — İnsan Değerlendirmesi]:` `manual_eval.csv` içinde işaretlenen 15 tabakalı örnek video için iki değerlendiricinin transkript doğruluğu (1–5), ders notu kalitesi (1–5) ve halüsinasyon oranı (0/1) puanları ile otomatik metrikler arasındaki Pearson korelasyonu bu alt bölüme eklenecektir.
* `[EK DENEY 2 — Türkçe Ses ASR & Model Boyutu Ablasyonu]:` Türkçe konuşma kayıtları üzerinde `tiny`, `base` ve `small` Whisper modellerinin WER, CER, terim doğruluğu ve RTF dengesi eklenecektir.

---

## VI. Sonuç ve Gelecek Çalışmalar

Bu çalışmada yerel gizlilik odaklı ASR (`Faster-Whisper int8`) ile kaynak doğrulamalı LLM özetleme ve görev çıkarımını birleştiren uçtan uca bir toplantı/ders asistanı mimarisi sunulmuş ve 46 videoluk (~9.3 saat) gerçek derlem ile Türkçe görev ablasyonu üzerinde doğrulanmıştır. Bulgular; kelime-uzunluğu korumalı sözlük düzeltmesinin terim doğruluğunu %100.0 seviyesine taşıdığını, melez önceliklendirmenin yalnızca LLM'e kıyasla kararlılık sağladığını ve CPU üzerinde dahi 10 dakikalık sesin ortalama 41.4 saniyede işlenebildiğini ortaya koymaktadır. Gelecek çalışmalarda çok konuşmacılı Türkçe toplantı derleminin genişletilmesi, konuşmacı ayrımının (*diarization*) entegrasyonu ve insan değerlendirmesi korelasyonlarının raporlanması planlanmaktadır.

---

## Kaynaklar

1. A. Radford, J. W. Kim, T. Xu, G. Brockman, C. McLeavey, and I. Sutskever, "Robust speech recognition via large-scale weak supervision," in *Proc. ICML*, 2023.
2. T. Brown et al., "Language models are few-shot learners," in *Advances in Neural Information Processing Systems (NeurIPS)*, vol. 33, 2020.
3. A. Koenecke, A. S. G. Choi, K. X. Mei, H. Schellmann, and M. Sloane, "Careless Whisper: Speech-to-text hallucination harms," in *Proc. ACM FAccT*, 2024.
4. Z. Gong, L. Ai, H. Deshpande, A. Johnson, E. Phung, Z. Wu, A. Emami, and J. Hirschberg, "CREAM: Comparison-based reference-free Elo-ranked automatic evaluation for meeting summarization," in *Proc. INTERSPEECH*, 2025.
5. M. Bain, J. Huh, T. Han, and A. Zisserman, "WhisperX: Time-accurate speech transcription of long-form audio," in *Proc. INTERSPEECH*, 2023.
6. J. Jasiński, M. Barański, J. Bartolewska, M. Witkowski, and K. Kowalczyk, "From text metrics to model internals: A study of Whisper ASR hallucination detection," *arXiv preprint arXiv:2606.23060* (accepted at *INTERSPEECH*), 2026.
7. H. Polat, A. K. Turan, C. Koçak, and H. B. Ulaş, "Implementation of a Whisper architecture-based Turkish automatic speech recognition (ASR) system and evaluation of the effect of fine-tuning with a low-rank adaptation (LoRA) adapter on its performance," *Electronics*, vol. 13, no. 21, art. 4227, 2024.
8. E. C. Açıkgöz, M. Erdoğan, and D. Yüret, "Bridging the Bosphorus: Advancing Turkish large language models through strategies for low-resource language adaptation and benchmarking," in *Proc. ACL MRL Workshop*, 2024.
9. J. Carletta et al., "The AMI meeting corpus: A pre-announcement," in *MLMI*, LNCS 3869, 2005.
10. M. Zhong, D. Yin, T. Yu, et al., "QMSum: A new benchmark for query-based multi-domain meeting summarization," in *Proc. NAACL*, 2021.
