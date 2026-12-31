# TCP vs UDP Comparison

## 🎯 Genel Özet
Bu ders notu, bilgisayarlar arası iletişimin güvenilir ve eksiksiz gerçekleşmesini sağlayan iki temel ağ protokolü olan **Transmission Control Protocol (TCP)** ve **User Datagram Protocol (UDP)** arasındaki farkları ve çalışma mekanizmalarını incelemektedir. Veri bütünlüğünü ve teslimatını garanti eden TCP ile hız odaklı ve bağlantısız çalışan UDP protokollerinin temel özellikleri ele alınmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. TCP (Transmission Control Protocol) ve Temel İşlevi
2. TCP'nin Çalışma Mekanizması (Connection-Oriented ve Three-Way Handshake)
3. UDP (User Datagram Protocol) ve Temel Özellikleri

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. TCP (Transmission Control Protocol) ve Temel İşlevi
Bir bilgisayar başka bir bilgisayarla iletişim kurmak istediğinde, verinin doğru alındığından emin olmak için bu iletişimin iyi ve güvenilir olması gerekir. Örneğin bir web sayfası görüntülerken, dosya indirirken veya e-postaya bakarken verinin eksiksiz ve sırasıyla gelmesi beklenir; aksi takdirde eksik veya sıra dışı veri bir işe yaramaz.
* **Transmission Control Protocol (TCP)**, bir **TCP/IP network** (TCP/IP ağı) içinde kullanılan ana protokollerden biridir.
* TCP, tüm verinin eksiksiz ve sırada alınmasını garanti etmek için kullanılır. TCP olmadan bir web sayfasına bakıldığında sayfa bozulabilir, görseller eksik olabilir veya metinler ters ve düzensiz gelebilir. Benzer şekilde dosya indirme işleminde dosyanın tamamı alınamayabilir veya dosya sırasız gelerek kullanılamaz hale gelebilir.

### 2. TCP'nin Çalışma Mekanizması (Connection-Oriented ve Three-Way Handshake)
* TCP, **connection oriented protocol** (bağlantı odaklı protokol) yapısındadır; yani iletişim kuran iki bilgisayar arasında öncelikle bir oturumu (session) onaylaması gerekir. İki bilgisayar herhangi bir iletişim gerçekleşmeden önce bağlantıyı doğrular.
* Bu doğrulama **three-way handshake** (üçlü el sıkışma) kullanılarak yapılır:
  1. İlk adımda bir bilgisayar `SYN` adı verilen bir mesaj gönderir.
  2. Ardından alıcı bilgisayar, göndericiye mesajı aldığını belirten bir onay (acknowledgement) mesajı geri gönderir.
  3. Son olarak gönderici bilgisayar, alıcıya tekrar bir onay mesajı gönderir.
  4. Bu işlem gerçekleştiğinde veri teslimatı yapılabilir.
* TCP hakkında hatırlanması gereken bir diğer önemli nokta, verinin teslimatını garanti etmesidir. Bir veri paketi kaybolur ve ulaşmazsa, TCP onu yeniden gönderir.

### 3. UDP (User Datagram Protocol) ve Temel Özellikleri
* **User Datagram Protocol (UDP)**, veri göndermek ve almak açısından TCP'ye çok benzer.
* En temel fark, UDP'nin **connectionless** (bağlantısız) olmasıdır; yani bir oturum oluşturmaz ve veri teslimatını garanti etmez. Bir bilgisayar verisini gönderdiğinde, verinin diğer tarafta alınıp alınmadığıyla gerçekten ilgilenmez.
* Bu nedenle UDP, **Fire and Forget Protocol** (Ateşle ve Unut Protokolü) olarak bilinir çünkü veriyi gönderir ve akabinde ne olduğuyla ilgilenmez.
* Veri teslimatını garanti etmemesinden kaynaklanan daha az yük (**overhead**) nedeniyle, UDP TCP'den daha hızlıdır.

---
*(EKRAN İÇERİĞİ ÖZETİ)*
- İki bilgisayar arasındaki iletişimin verinin doğru alındığını garanti etmek için "iyi" ve güvenilir olması gerekir.
- **TRANSMISSION CONTROL PROTOCOL**
- **Connection oriented protocol** (Bağlantı odaklı protokol).
- **USER DATAGRAM PROTOCOL**
- **Connectionless oriented protocol** (Bağlantısız odaklı protokol).

## ⚡ Anahtar Kavramlar Sözlüğü
* **Transmission Control Protocol (TCP)**: Verilerin eksiksiz, hatasız ve doğru sırada iletilmesini garanti eden, bağlantı odaklı ağ protokolü.
* **User Datagram Protocol (UDP)**: Oturum kurmayan, veri teslimatını garanti etmeyen ancak daha hızlı çalışan bağlantısız ağ protokolü.
* **TCP/IP network**: TCP ve IP protokol ailelerini kullanan ağ yapısı.
* **Connection-oriented protocol**: İletişim başlamadan önce iki taraf arasında bağlantı/oturum kurulmasını zorunlu kılan protokol türü.
* **Connectionless**: Bağlantı kurulmadan, doğrudan veri gönderimine dayanan protokol yapısı.
* **Three-way handshake**: TCP bağlantısı kurulurken tarafların birbirini onaylamak için gerçekleştirdiği üç aşamalı el sıkışma süreci.
* **SYN**: TCP bağlantı sürecinde gönderilen ilk başlatma/senkronizasyon mesajı.
* **Overhead**: Bir protokolün işlevini yerine getirmek için harcadığı ek işlem ve veri yükü.
* **Fire and Forget Protocol**: Gönderilen verinin hedefe ulaşıp ulaşmadığını kontrol etmeyen protokoller için kullanılan tanımlama.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** TCP ve UDP arasındaki temel fark nedir?
   * **Cevap:** TCP bağlantı odaklıdır (connection-oriented), oturum kurar, veri teslimatını garanti eder ve gerekirse kayıp paketleri yeniden gönderir. UDP ise bağlantısızdır (connectionless), oturum kurmaz, veri teslimatını garanti etmez ve bu nedenle daha hızlıdır.
2. **Soru:** TCP protokolünde iki bilgisayar arasındaki bağlantı hangi mekanizma ile doğrulanır?
   * **Cevap:** **three-way handshake** (üçlü el sıkışma) mekanizması ile doğrulanır. Bu süreçte önce `SYN` mesajı gönderilir, ardından alıcı bir onay mesajı döner ve son olarak gönderici bir onay mesajı daha göndererek oturumu açar.
3. **Soru:** UDP neden "Fire and Forget" protokolü olarak adlandırılır?
   * **Cevap:** Çünkü UDP veriyi gönderdikten sonra karşı tarafın veriyi alıp almadığıyla ilgilenmez ve teslimatı garanti etmez.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* TCP ve UDP protokollerinin ağ katmanındaki (OSI modeli) yerlerini ve hangi portları kullandıklarını araştırın.
* Gerçek hayatta hangi internet uygulamalarının (örneğin video akışı, dosya transferi, DNS sorguları) TCP veya UDP kullandığını inceleyerek örnekleri çoğaltın.
