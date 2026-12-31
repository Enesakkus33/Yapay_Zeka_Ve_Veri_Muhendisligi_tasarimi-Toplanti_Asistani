# Yeni oynatma listesi testi: sonuç

Tarih: 2026-12-30. Kod `e2dd670`; test boyunca değişmedi. 20 videonun hepsi ilk turda tamamlandı, hiçbiri elenmedi. Yöntem: `PROTOKOL.md`.

| Ölçüt | Sonuç |
|---|---|
| WER, ham | ortalama %2,83, medyan %1,79 |
| WER, genel çözücü sonrası | ortalama %2,74, medyan %1,58 (6 videoda iyi, 2'sinde kötü, 12'sinde aynı; p=0,0625) |
| Yapay zekâ not puanı | ortalama 4,40/5 (8 not 5, 12 not 4; 3 ve altı yok) |
| Uydurma | 1/20 (4. video, küçük) |
| Uygulanan düzeltme | 16: 14 doğru, 1 zararlı, 1 etkisiz |

Puanlar `ai_eval.csv`, düzeltmelerin sınıfları `duzeltmeler.csv` dosyasındadır.

## Kalan sorunlar

1. **Notta yazım ve biçim bozukluğu:** "Meknizması", "kablosiz", "çakışmeyen", "và", `<caption>` gibi. En sık sorun budur. Çözücü altı notta düzeltti, ama çoğunu kaçırdı.
2. **Ekrandaki bilgi eksik veya yarım:** `arp -s` komutu yazılırken yakalanmış; APIPA aralığının sonu, SYN ACK ve 1/6/11 kanalları notta yok.
3. **Çözücünün kaçırdığı transkript eksikleri:** 10 ve 11. videolarda atlanan sözler için öneri geldi, ama ses denetimi reddetti.

## Sınırlar

Notları yapay zekâ puanladı ve puanlama kör değildi; bu bir insan değerlendirmesi değildir. Kareler video başına 20 örnekle incelendi. Bu testte v1-v3 karşılaştırması yoktur; puan, eski listenin puanlarıyla doğrudan karşılaştırılamaz. Videolar kısa, tek kanaldan ve net seslidir.
