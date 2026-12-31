# Son kontrol: hiç görülmemiş videolar

2026-12-30'da, bu videoların hiçbiri çalıştırılmadan yazıldı.

- **Seçim:** Aynı oynatma listesinde (`PL7zRJGi6nMRzg0LdsR7F3olyLGoBcIvvg`) daha önce kullanılmamış, elle yüklenmiş İngilizce altyazılı ilk 5 video. 2-6 dakikalık uygun video kalmadığı için süre sınırı 6-9 dakikaya çıkarıldı.
- **Kod:** Koşudan hemen önce dondurulur; `git diff src | sha256sum` özeti aşağıya yazılır. Puanlama bitene kadar değişmez.
- **Ölçüt:** `results/ag_testi/PROTOKOL.md` ile aynı: ham ve çözücü sonrası WER, yapay zekâ not puanı, uygulanan düzeltmelerin sınıfı.
- **Yeniden çalıştırma:** Yalnızca kota, ağ veya API hatasında.
- **Sınır:** 5 video, tek kanal. Kaba bir hata denetimidir; istatistiksel kanıt sayılmaz.

Kod özeti: `7816802ed085800e` (2026-12-31, koşudan hemen önce)

Koşudan önceki son kod değişikliği: hakeme her önerinin değişen sözcükleri ayrıca gösteriliyor (`fark`). Eski 8. notta "Meknizması" düzeltmesi, hakem harf farkını göremediği için reddediliyordu. Bu 5 video kullanılmadan sınandı.
