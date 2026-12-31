# Yeni oynatma listesi testi: protokol

Bu dosya, hiçbir sonuç görülmeden 2026-12-29'da yazıldı.

- **Kaynak:** PowerCert "Networking Animated Videos" (`PL7zRJGi6nMRzg0LdsR7F3olyLGoBcIvvg`). Bu kanal ve konu geliştirmede kullanılmadı.
- **Seçim:** Süresi 2-6 dakika olan, elle yüklenmiş İngilizce altyazısı bulunan videolar. Liste sırasına göre ilk 20 video. Liste: `videolar.csv`.
- **Sistem:** `e2dd670` commit'indeki kod, Whisper `large-v3-turbo`, `gemini-3.5-flash-lite`, ekran okuma açık, genel çözücü (`src/fixer.py`). Terim listesi ve kural tabanlı düzeltme kullanılmaz.
- **Kod dondurulur:** 20 videonun hepsi bitip puanlanana kadar istem, eşik veya kod değiştirilmez.
- **Yeniden çalıştırma:** Yalnızca kota, ağ veya API hatası olan video yeniden çalıştırılır. Kötü sonuç için yeniden çalıştırma yapılmaz. Hiçbir video sonuçtan sonra çıkarılmaz.

## Ölçütler

1. **Transkript:** Altyazıya karşı WER, ham ve genel çözücü sonrası; eşleştirilmiş işaret değiştirme testi.
2. **Not:** Yapay zekâ puanı (1-5), uydurma (0/1), yanlışlar ve eksikler. Not; transkript, altyazı ve ekran kareleriyle karşılaştırılır.
   - 5: yanlış yok, önemli eksik yok. 4: bir iki küçük yanlış veya eksik. 3: önemli bir yanlış veya eksik. 2: birden çok önemli yanlış veya eksik. 1: kullanılamaz. Arada kalınırsa düşük puan verilir.
3. **Çözücünün etkisi:** Uygulanan her düzeltme doğru, zararlı veya etkisiz diye sınıflanır.

## Sınırlar

Puanlar yapay zekânındır, insan değerlendirmesi değildir. Altyazının elle yüklenmiş olması kusursuz olduğunu göstermez. Tek kanal, tek dil ve tek konu alanı sınandığı için sonuç bütün derslere genellenemez.
