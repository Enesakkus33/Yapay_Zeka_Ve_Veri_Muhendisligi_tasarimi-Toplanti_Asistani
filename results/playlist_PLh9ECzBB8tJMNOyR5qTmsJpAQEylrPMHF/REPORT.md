# 📊 Playlist Toplu Test Raporu: LLM (Large Language Models) Büyük Dil Modelleri

- **Playlist URL:** https://www.youtube.com/playlist?list=PLh9ECzBB8tJMNOyR5qTmsJpAQEylrPMHF
- **Toplam Video:** 50 | **Başarılı:** 1 | **Hatalı:** 49 (**Başarı Oranı:** %2.0)
- **Diller:** {'tr': 1}
- **Altyazı Kapsamı:** Manuel (İnsan): 0 | Otomatik: 1
- **ASR Cihazları:** {'cpu': 1}
- **Kullanılan LLM Modelleri:** {'gemini-3.5-flash-lite': 1}

## 📈 Otomatik Metrik Özeti

| Kategori | Metrik | Sonuç (Ort / Medyan / P95) |
| :--- | :--- | :--- |
| **Hız** | RTF (ASR Süresi / Video Süresi) | ort: 0.098 | med: 0.098 | p95: 0.098 (n=1) |
| **Hız** | 10 dk Video Başına ASR Süresi (sn) | ort: 58.500 | med: 58.500 | p95: 58.500 (n=1) |
| **Hız** | 10 dk Video Başına ASR+LLM Süresi (sn, indirme hariç) | ort: 64.008 | med: 64.008 | p95: 64.008 (n=1) |
| **Hız** | 10 dk Video Başına Toplam Süre (sn, indirme dahil) | ort: 340.863 | med: 340.863 | p95: 340.863 (n=1) |
| **Hız** | LLM Yanıt Süresi (sn) | ort: 8.200 | med: 8.200 | p95: 8.200 (n=1) |
| **ASR (Manuel Altyazı)** | Ham WER (Düzeltmesiz) | - |
| **ASR (Manuel Altyazı)** | Düzeltilmiş WER (`terms.py`) | - |
| **ASR (Manuel Altyazı)** | Karakter Hata Oranı (CER) | - |
| **ASR (Tüm Altyazılar)** | Düzeltilmiş WER (`terms.py`) | ort: 30.0% | med: 30.0% | p95: 30.0% (n=1) |
| **Terim (Manuel Altyazı)** | Ham Terim Doğruluğu | - |
| **Terim (Manuel Altyazı)** | Düzeltilmiş Terim Doğruluğu | - |
| **Terim (Tüm Altyazılar)** | Düzeltilmiş Terim Doğruluğu | ort: 0.0% | med: 0.0% | p95: 0.0% (n=1) |
| **ASR (Referanssız)** | Ortalama Segment Log-Prob | ort: -0.382 | med: -0.382 | p95: -0.382 (n=1) |
| **ASR (Referanssız)** | Düşük Güvenli Segment Oranı | ort: 17.3% | med: 17.3% | p95: 17.3% (n=1) |
| **ASR (Referanssız)** | Tekrar / Döngü Oranı | ort: 0.0% | med: 0.0% | p95: 0.0% (n=1) |
| **Ders Notu** | Bölüm Bütünlüğü (6 Bölüm) | ort: 100.0% | med: 100.0% | p95: 100.0% (n=1) |
| **Ders Notu (Anlamsal)** | Çapraz/Tek-Dilli Embedding Benzerliği (Özet) | - |
| **Ders Notu (Anlamsal)** | Çapraz/Tek-Dilli Embedding Benzerliği (Tam Not) | - |
| **Ders Notu (Sözlüksel)** | Terim Dayalılık Oranı (Grounding) | ort: 73.5% | med: 73.5% | p95: 73.5% (n=1) |
| **Ders Notu (Sözlüksel)** | Özet ROUGE-L (F1) | ort: 0.014 | med: 0.014 | p95: 0.014 (n=1) |
| **Ders Notu** | Sıkıştırma Oranı (Not / Transkript) | ort: 0.414 | med: 0.414 | p95: 0.414 (n=1) |

## 🔎 Dikkat Çeken Videolar (Uç Değerler)

**En Yüksek WER Değerine Sahip 5 Video:**
- `j-H1Ilwup40` (LLM 4.1. Embedding Kavramına giriş, Word2Vec CBoW ): WER=30.0% (auto), term_acc=0.0

## ❌ Hata Alan Videolar

- `wU237KfvkjM` (LLM 4.2. Application of the Embedding Concept CBow): [0;31mERROR:[0m [youtube] wU237KfvkjM: This video is available to this channel's members on level: Erken Erişim (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `2MKWQPL2SbU` (LLM 4.3. Singular Value Decomposition (SVD) ile Em): [0;31mERROR:[0m [youtube] 2MKWQPL2SbU: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `L5qU0RI7puY` (4.3. What is GloVe? Pre-Trained Word Vectors (Word): [0;31mERROR:[0m [youtube] L5qU0RI7puY: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `jCczIoBoCJc` (4.4. GloVe Coding Lesson: Word Similarity and Sema): [0;31mERROR:[0m [youtube] jCczIoBoCJc: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `ri97nypr4w0` (4.5. FastText Coding Lesson: Understanding Unknown): [0;31mERROR:[0m [youtube] ri97nypr4w0: This video is available to this channel's members on level: Erken Erişim (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `G_YRfAihYMg` (4.6. What is FastText? Extracting Word Meaning fro): [0;31mERROR:[0m [youtube] G_YRfAihYMg: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `xpmVLDrCvc0` (4.9. Embedding Techniques Visual Comparison: Meani): [0;31mERROR:[0m [youtube] xpmVLDrCvc0: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `Unn9U7gB9uk` (5.1. What is Positional Encoding? How AI Understan): [0;31mERROR:[0m [youtube] Unn9U7gB9uk: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `5WK3skk-efc` (5.2. Positional Encoding (Comparison of Coding and): [0;31mERROR:[0m [youtube] 5WK3skk-efc: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `QEAOZcWQbP0` (6.1. Attention Mechanism: The Secret of Language a): [0;31mERROR:[0m [youtube] QEAOZcWQbP0: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `CUBrDoXzqL8` (7. Encoder-Decoder Architectures: Why Did BERT and): [0;31mERROR:[0m [youtube] CUBrDoXzqL8: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `RNMJzVz5zFI` (8.1. Yapay Zeka "Sıcaklığı" Nedir? Yaratıcılık ve ): [0;31mERROR:[0m [youtube] RNMJzVz5zFI: This video is available to this channel's members on level: Erken Erişim (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `KesqU1VYKAM` (8.2. Artificial Intelligence Coding Lesson: Temper): [0;31mERROR:[0m [youtube] KesqU1VYKAM: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `9zHguNai_k8` (9.1. Transformer Architecture, Its Use for Deep Le): [0;31mERROR:[0m [youtube] 9zHguNai_k8: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `Jsu8_C12jaQ` (9.2. Transformer Architecture and the Big Picture): [0;31mERROR:[0m [youtube] Jsu8_C12jaQ: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `qIpgkvZ95ig` (9.3. Transformer and LLM Optimization: Comparison ): [0;31mERROR:[0m [youtube] qIpgkvZ95ig: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `lho4nuQQRsg` (10. Alignment (part 1): What is LLM Alignment? Tea): [0;31mERROR:[0m [youtube] lho4nuQQRsg: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `pVmWHsDjl3g` (LLM Lesson 11: What is Fine-Tuning? The Secret Sci): [0;31mERROR:[0m [youtube] pVmWHsDjl3g: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `sP06Mzf8pwQ` (Introduction to Deep Learning: Basic Concepts and ): [0;31mERROR:[0m [youtube] sP06Mzf8pwQ: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `n-53X7H3aQw` (Deep Learning 2: How Neural Networks Work: The Sec): [0;31mERROR:[0m [youtube] n-53X7H3aQw: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `K5aLC9N8eQc` (Derin Öğrenme 3 : Kolektif Öğrenme ve Derin Öğrenm): [0;31mERROR:[0m [youtube] K5aLC9N8eQc: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `t5wgO3e75NA` (Deep Learning 4: Deep Learning Coding Course: Hand): [0;31mERROR:[0m [youtube] t5wgO3e75NA: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `zC1y6W0CX1E` (Deep Learning 5: Machine Learning Application: Chu): [0;31mERROR:[0m [youtube] zC1y6W0CX1E: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `4A55jBnukEI` (Deep Learning 6: Mathematics of Machine Learning: ): [0;31mERROR:[0m [youtube] 4A55jBnukEI: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `O0Z7MT6TyNM` (Deep Learning 7: Understanding Machine Learning Mo): [0;31mERROR:[0m [youtube] O0Z7MT6TyNM: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `c_tW387glHk` (Deep Learning 8: How Artificial Intelligence Learn): [0;31mERROR:[0m [youtube] c_tW387glHk: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `94xsb3oEXu0` (Deep Learning 9: Comparison of Batch, Mini-Batch, ): [0;31mERROR:[0m [youtube] 94xsb3oEXu0: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `bOID4sFtuIA` (Deep Learning 10: How AI Learns from Its Mistakes:): [0;31mERROR:[0m [youtube] bOID4sFtuIA: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `oJ9iW24qPg8` (Deep Learning 11: Convolutional Neural Networks (C): [0;31mERROR:[0m [youtube] oJ9iW24qPg8: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `Y1RYs9Bq0JU` (Deep Learning 12: Memory of Artificial Intelligenc): [0;31mERROR:[0m [youtube] Y1RYs9Bq0JU: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `ntpWFKgtEt0` (Lesson 12: What are Small Language Models (SLM)? ​): [0;31mERROR:[0m [youtube] ntpWFKgtEt0: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `A1u2V0As8Ko` (LLM Ders 13 : MOE Mixture of Experts): [0;31mERROR:[0m [youtube] A1u2V0As8Ko: Join this channel to get access to members-only content like this video, and other exclusive perks.
- `Ifpdo8ZyRl0` (14.1. LLM and Multi-Step Reasoning Multihop Reason): [0;31mERROR:[0m [youtube] Ifpdo8ZyRl0: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `QK9f58OGGxc` (14.2. Multi-Hop Reasoning: Examples and Comparison): [0;31mERROR:[0m [youtube] QK9f58OGGxc: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `IlHNruscBdc` (15.1. Introduction to RAG (Retreival Augmented Gen): [0;31mERROR:[0m [youtube] IlHNruscBdc: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `NK7ggnQRU9k` (15.2. RAG Flow and Its Benefits): [0;31mERROR:[0m [youtube] NK7ggnQRU9k: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `z4PdQFea3RI` (15.3. When should RAG be used?): [0;31mERROR:[0m [youtube] z4PdQFea3RI: This video is available to this channel's members on level: Erken Erişim (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `Lh2mCMgHpx4` (15.4. Introduction to RAG Coding): [0;31mERROR:[0m [youtube] Lh2mCMgHpx4: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `TNHRtM23mVQ` (15.5. RAG Chunking Strategies and Codings): [0;31mERROR:[0m [youtube] TNHRtM23mVQ: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `MbDTG6mPOJs` (15.6. RAG Chunking Differences and Preference Stra): [0;31mERROR:[0m [youtube] MbDTG6mPOJs: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `t72eFkMjFH8` (16.1. Artificial Intelligence Workflows (AI Workfl): [0;31mERROR:[0m [youtube] t72eFkMjFH8: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `Fqa0b_OVIJo` (16.2. Why Use AI Workflow and LangChain? When and ): [0;31mERROR:[0m [youtube] Fqa0b_OVIJo: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `RKpdguyfS3A` (16.3. Deep Dive into LangChain: Chains, Agents, RA): [0;31mERROR:[0m [youtube] RKpdguyfS3A: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `v1d8Bl3QEvc` (16.4. LangChain Coding Lesson 1: Create Your First): [0;31mERROR:[0m [youtube] v1d8Bl3QEvc: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `18QRTDkTNao` (16.5. Ask Your Own PDF: RAG Coding Course with Lan): [0;31mERROR:[0m [youtube] 18QRTDkTNao: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `Df2EQjkpY98` (16.6. LangChain Advanced: Agents, Memory, and Cond): [0;31mERROR:[0m [youtube] Df2EQjkpY98: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `Ignxwn2K3O0` (16.7. LangChain Coding Lesson 3: Agents, Vehicles,): [0;31mERROR:[0m [youtube] Ignxwn2K3O0: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `KFnKGhXyS70` (What is Agentic AI? | Powerful Systems That Connec): [0;31mERROR:[0m [youtube] KFnKGhXyS70: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
- `v3GONrdr4J8` (19.1. LLM Security and Ethics: GuardRails: The Inv): [0;31mERROR:[0m [youtube] v3GONrdr4J8: This video is available to this channel's members on level: Profesyonel Destek (or any higher level). Join this channel to get access to members-only content and other exclusive perks.

## 📝 Elle Test Adımı
1. `results\playlist_PLh9ECzBB8tJMNOyR5qTmsJpAQEylrPMHF\manual_eval.csv` dosyasını açın (`sample_for_review == EVET` işaretli videolar önceliklidir).
2. `human_transcript_score_1_5`, `human_notes_score_1_5`, `human_hallucination_0_1` (0=yok, 1=var), `human_term_errors`, `human_notes` sütunlarını doldurun.
3. Birleştirilmiş final rapor için çalıştırın:
   `python src/playlist_eval.py finalize "results\playlist_PLh9ECzBB8tJMNOyR5qTmsJpAQEylrPMHF"`