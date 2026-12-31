# TCP vs UDP Comparison

## 🎯 Genel Özet
Bu video, bilgisayarlar arası iletişimde kullanılan **TCP (Transmission Control Protocol)** ve **UDP (User Datagram Protocol)** ağ protokollerinin karşılaştırmalı analizini sunmaktadır. Verilerin doğru, eksiksiz ve sırasıyla alınmasını sağlayan TCP ile hız odaklı, bağlantısız ve güven garantisi sunmayan UDP arasındaki temel farklar ele alınmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. TCP (Transmission Control Protocol) Nedir ve Neden Gereklidir?
2. TCP'nin Çalışma Mekanizması ve Üç Yollu El Sıkışma (Three-Way Handshake) Süreci
3. UDP (User Datagram Protocol) Nedir ve Temel Özellikleri Nelerdir?
4. TCP ve UDP Arasındaki Temel Farklar ve Performans

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. TCP (Transmission Control Protocol) Nedir ve Neden Gereklidir?
Bilgisayarlar arası iletişimin iyi ve güvenilir olması, verinin doğru alındığından emin olunmasını gerektirir. Örneğin bir web sayfası görüntülendiğinde, dosya indirildiğinde veya e-posta bakıldığında, verinin eksiksiz ve sırada olması beklenir; aksi takdirde verinin bir faydası olmaz.
* Bu noktada **TCP (Transmission Control Protocol)** devreye girer. TCP, bir **TCP/IP** ağında kullanılan ana protokollerden biridir.
* Tüm verilerin eksiksiz ve sırada alınmasını garanti eder. TCP olmadan web sayfalarındaki görseller eksik olabilir, metinler ters ve sıra dışı gelebilir; indirilen dosyalar yarım kalabilir veya bozulabilir (örneğin ekranda görülen *Error File Incomplete* durumu).

### 2. TCP'nin Çalışma Meknizması ve Üç Yollu El Sıkışma (Three-Way Handshake) Süreci
**TCP**, **bağlantı odaklı (connection oriented)** bir protokoldür; yani iletişim kuracak iki bilgisayar arasında öncelikle bir oturumun onaylanması gerekir.
* İletişim başlamadan önce iki bilgisayar bağlantıyı doğrular. Bu işlem **üç yollu el sıkışma (three-way handshake)** kullanılarak gerçekleştirilir:
  1. Birinci adımda bilgisayar **SYN** (`S-Y-N`) adı verilen bir mesaj gönderir.
  2. İkinci adımda alan bilgisayar, göndericiye mesajı aldığını belirten bir onay (acknowledgement) mesajı gönderir.
  3. Üçüncü ve son adımda gönderici bilgisayar, alıcıya tekrar bir onay mesajı gönderir.
* Bu gerçekleştikten sonra veri iletimi yapılabilir.
* **TCP**, veri teslimatını garanti eder. Eğer bir veri paketi (data packet) kaybolur ve varmazsa, **TCP** onu yeniden gönderir.

### 3. UDP (User Datagram Protocol) Nedir ve Temel Özellikleri Nelerdir?
**UDP**, **TCP**'ye çok benzer; o da veri gönderip almaya yarar.
* Ancak en temel fark, **UDP**'nin **bağlantısız (connectionless)** olmasıdır; yani bir oturum kurmaz ve veri teslimatını garanti etmez.
* Bir bilgisayar verisini gönderdiğinde, verinin karşı tarafta alınıp alınmadığıyla gerçekten ilgilenmez.
* Bu yüzden **UDP**, **ateşle ve unut protokolü (Fire and Forget Protocol)** olarak bilinir. Veriyi gönderir ve ne olduğuna aldırış etmez.

### 4. TCP ve UDP Arasındaki Temel Farklar ve Performans
* Veri teslimatını garanti etmeme durumunun getirdiği daha az ek yük (**less overhead**) sebebiyle, **UDP**, **TCP**'den daha hızlıdır.

## ⚡ Anahtar Kavramlar Sözlüğü
* **TCP (Transmission Control Protocol):** Verilerin eksiksiz, hatasız ve doğru sırada iletilmesini garanti eden, bağlantı odaklı iletişim protokolü.
* **UDP (User Datagram Protocol):** Oturum kurmayan, teslimat garantisi vermeyen, daha az ek yük ile daha hızlı veri iletimi sağlayan bağlantısız protokol.
* **TCP/IP Network:** TCP ve IP protokollerinin temel oluşturduğu ağ yapısı.
* **Connection Oriented (Bağlantı Odaklı):** Veri iletimi öncesinde iki cihaz arasında oturum onaylanmasını zorunlu kılan yapı (TCP).
* **Connectionless (Bağlantısız):** Oturum kurmadan doğrudan veri gönderen yapı (UDP).
* **Three-Way Handshake (Üç Yollu El Sıkışma):** TCP bağlantısı kurulurken gerçekleşen üç adımlı doğrulama süreci (`SYN`, `SYN ACK`, `ACK RECEIVED`).
* **SYN:** TCP iletişimini başlatmak için gönderilen ilk mesaj.
* **Fire and Forget Protocol (Ateşle ve Unut Protokolü):** Veriyi gönderdikten sonra alınıp alınmadığıyla ilgilenmeyen UDP protokolünün lakabı.
* **Overhead (Ek Yük):** Bir protokolün işlevini yerine getirmek için harcadığı ekstra işlem ve veri maliyeti.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** TCP ve UDP arasındaki en temel fark nedir?
   * **Cevap:** TCP bağlantı odaklıdır, oturum kurar, veri teslimatını garanti eder ve gerekirse kayıp paketleri yeniden gönderir. UDP ise bağlantısızdır, oturum kurmaz, veri teslimat garantisi vermez ve bu nedenle daha hızlıdır.
2. **Soru:** TCP'de veri iletimi başlamadan önce bağlantıyı doğrulamak için kullanılan sürece ne ad verilir ve adımları nelerdir?
   * **Cevap:** Bu sürece **üç yollu el sıkışma (three-way handshake)** denir. Adımları sırasıyla: 1) Gönderici `SYN` mesajı gönderir, 2) Alıcı mesajın alındığına dair onay mesajı gönderir, 3) Gönderici alıcıya bir onay mesajı daha gönderir.
3. **Soru:** UDP neden "Fire and Forget Protocol" (Ateşle ve Unut Protokolü) olarak adlandırılır?
   * **Cevap:** Çünkü veriyi gönderdikten sonra karşı tarafın veriyi alıp almadığıyla ilgilenmez ve teslimatı garanti etmez.
4. **Soru:** TCP'nin eksik veya sıra dışı veri iletimini engellemedeki rolü nedir?
   * **Cevap:** TCP, tüm verilerin eksiksiz ve doğru sırada alınmasını garanti eder; aksi takdirde web sayfaları bozulabilir, metinler ters gelebilir veya dosyalar eksik/bozuk (incomplete) inebilir.
5. **Soru:** UDP neden TCP'den daha hızlıdır?
   * **Cevap:** Veri teslimatını garanti etmediği ve bağlantı onayı için gereken ek yükü (**overhead**) ortadan kaldırdığı için daha hızlı çalışır.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Ağ protokollerinin katmanlı mimarideki (OSI veya TCP/IP modeli) yerlerini inceleyin.
* Hangi internet uygulamalarının (örneğin web tarama vs. canlı video/ses akışı) neden TCP veya UDP tercih ettiğini araştırın.
* Üç yollu el sıkışma sürecini bir ağ analiz aracı (Wireshark vb.) kullanarak inceleyin.
