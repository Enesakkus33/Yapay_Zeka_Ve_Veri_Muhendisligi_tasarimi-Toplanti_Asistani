# Son kontrol: hiç görülmemiş 5 video

2026-12-31'de `PROTOKOL.md` uyarınca koşuldu. Kod özeti koşudan önce ve puanlamadan sonra aynı: `7816802ed085800e`. Bütün yanıtlar `gemini-3.5-flash-lite` modelinden geldi.

3\. video ilk turda YouTube'un `HTTP 403` hatası yüzünden ekran içeriği okunmadan bitti. Protokolün ağ hatası kuralına göre ikinci turda yeniden çalıştırıldı ve tamamlandı.

| Video | WER ham (%) | WER çözücü sonrası (%) | Not puanı (yapay zekâ, 1-5) | Uydurma |
|---|---|---|---|---|
| 1. Modem vs Router | 2,27 | 1,65 | 4 | 0 |
| 2. Hub, Switch, Router | 0,70 | 0,60 | 3 | 1 |
| 3. Layer 2 vs Layer 3 Switches | 2,67 | 2,46 | 4 | 0 |
| 4. Access Point vs Wi-Fi Router | 0,52 | 0,52 | 5 | 0 |
| 5. Cable vs DSL vs Fiber | 2,06 | 2,27 | 4 | 0 |
| **Ortalama** | **1,64** | **1,50** | **4,00** | **1/5** |

- **WER:** 3 videoda düştü, 1 videoda arttı, 1 videoda değişmedi (p = 0,50; 5 videoyla anlamlılık beklenmez). 5. videodaki artış bir tanıma hatası değildir: çözücü "Mbps" yerine söylenen "megabits per second" sözünü yazdı, altyazı ise "Mbits/s" kullanıyor.
- **Uygulanan düzeltmeler:** 11; 9 doğru, 2 etkisiz, 0 zararlı. Önceki 20 videoluk koşuda 54 düzeltmenin 11'i zararlıydı.
- **Kalan sorunlar:** Notlarda anlatım bozuklukları sürüyor (4 not). 2. notun "Sonraki Adımlar" bölümünde derste geçmeyen ve yanlış bir bilgi, 5. notun aynı bölümünde yanlış bir terim karşılığı var. 3. videoda ekrandan okunan IP adres grupları nota geçmedi.

## Sınırlar

Puanlar yapay zekânındır, insan değerlendirmesi değildir. 5 video ve tek kanal kaba bir hata denetimidir. Videolar öncekilerden farklı ve daha uzun olduğundan 4,00 puanı, 20 videoluk koşunun 4,40 puanıyla doğrudan karşılaştırılamaz.

## Koşudan sonra yapılan kod değişikliği

Puanlama bittikten sonra ses ve görüntü indirmeye geçici ağ hatalarında (HTTP 403 gibi) yeniden deneme eklendi, `yt-dlp` 2026.12.12 sürümüne güncellendi. Yukarıdaki sonuçlar bu değişiklikten önceki kodla alındı.
