# Üç düzeltmeden sonraki koşu: sonuç

Tarih: 2026-12-30. Aynı 20 video, aynı ham transkript, aynı ölçüt. Hepsi ilk turda tamamlandı; koşu sırasında kod değişmedi.

| Ölçüt | Önce (`results/ag_testi`) | Sonra |
|---|---|---|
| WER, genel çözücü sonrası, ortalama | %2,74 | %2,46 |
| WER, genel çözücü sonrası, medyan | %1,58 | %1,45 |
| Yapay zekâ not puanı, ortalama | 4,40 (8 not 5) | 4,40 (8 not 5) |
| Uydurma | 1/20 | 1/20 |
| Uygulanan transkript ve not düzeltmesi | 16: 14 doğru, 1 zararlı, 1 etkisiz | 54: 38 doğru, 11 zararlı, 5 etkisiz |

Önceki koşuya göre WER 9 videoda düştü, 4 videoda arttı (işaret testi p=0,27; anlamlı değil). Ham transkripte göre 11 iyi, 4 kötü (p=0,0499). Ortalamadaki düşüşün büyük kısmı 8. videodan gelir (%6,90 > %1,97).

**Not kalitesinde ölçülebilir bir iyileşme yok.** 1. ve 10. notların puanı 4'ten 5'e çıktı, 5. ve 14. notlarınki 5'ten 4'e indi. Notlar her koşuda yeniden üretildiği için bu farklar rastlantı da olabilir.

## Üç düzeltmenin tek tek durumu

1. **Dil denetimi:** Kısmen işe yaradı. "Meknizması", "çakışmeyen" gibi sözcüklerin bir geçtiği yeri düzeltip ötekini bıraktı; "kablosiz"i görmedi.
2. **Ekran bilgisi:** Eksik dört bilgiden ikisi tamamlandı (APIPA aralığı, `arp -s` komutu), biri kısmen (SYN ACK), biri hâlâ eksik (1/6/11 kanalları).
3. **Atlanan sözler:** 2, 6, 7, 8, 10, 11, 12, 14, 15, 17 ve 19. videolarda gerçek eksikler tamamlandı. Buna karşılık 10 zararlı değişiklik yaptı; çoğu, satır sınırında zaten bulunan sözün yinelenmesidir. Bunların beşi 6. ve 7. videolarda sonraki adımda geri alındı.

19\. videoda önceki koşuda düzeltilen iki adres bu kez önerilmedi; not yanlış adres içeriyor.

## Sınırlar

Notları yapay zekâ puanladı, puanlama kör değildi; bu bir insan değerlendirmesi değildir. Düzeltmeler bu 20 videoya bakılarak tasarlandı, bu yüzden sonuç genelleme kanıtı sayılmaz.

## Sonuçtan sonra yapılan kod düzeltmeleri

Bu üç değişiklik yukarıdaki sayılara dahil değildir:

1. Satır sınırında yinelenen söz artık eksik sayılmaz; "2.4" gibi sayılar bölünmez. Yedi videoda API'siz sınandı: zararlı aday 10'dan 3'e indi, gerçek eksikler korundu.
2. Not çözücüsü "Soru" satırını "Cevap" satırına çeviremez.
3. Dil denetimi iki kez yapılır. Günlük kota dolduğu için gerçek notlarda henüz sınanmadı.
