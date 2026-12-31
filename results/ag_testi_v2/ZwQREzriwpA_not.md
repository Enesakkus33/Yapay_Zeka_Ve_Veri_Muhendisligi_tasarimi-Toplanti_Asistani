# MAC Flooding Attack Explained

## 🎯 Genel Özet
Bu ders notu, bilgisayar ağlarında gerçekleştirilen **MAC flooding** (MAC Adresi Taşması) saldırısının mekanizmasını, ağ anahtarlarının (switch) ve hub'ların çalışma prensiplerini ele almaktadır. Saldırının ağ güvenliği üzerindeki etkilerini ve bu tür tehditlere karşı **port güvenliği (port security)** ile **MAC adresi filtreleme (MAC address filtering)** gibi önleme yöntemlerini kapsamaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. MAC Flooding Nedir?
2. MAC Adresi (Media Access Control Address) Nedir?
3. Switch (Anahtar) ve Hub (Dağıtıcı) Çalışma Prensibi
4. MAC Flooding Saldırısı Nasıl Gerçekleşir?
5. MAC Flooding Saldırısından Korunma Yöntemleri

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. MAC Flooding Nedir?
* MAC flooding, bir bilgisayar ağında bir saldırganın, switch'i sahte MAC adresleriyle doldurarak aksaklığa neden olduğu ve hassas verileri ifşa etmeyi amaçladığı bir ağ saldırısıdır.
* **EKRAN İÇERİĞİ:** 
  ```text
  MAC flooding is an attack on a network where a hacker floods a switch with fraudulent MAC addresses.
  ```

### 2. MAC Adresi (Media Access Control Address) Nedir?
* **MAC (Media Access Control)** adresi, her ağ cihazının ağ üzerinde kendisini benzersiz şekilde tanımlamak için kullandığı bir kimliktir. Dünyada hiçbir cihaz aynı MAC adresine sahip olamaz.
* **6 bayt** uzunluğunda heksadesimal (onaltılık) bir sayıdan oluşur ve üreticisi tarafından her **NIC (network interface card)** (ağ arabirim kartı) içine kalıcı olarak işlenmiştir (burned into).
* **EKRAN İÇERİĞİ:** 
  ```text
  The MAC (Media Access Control) address is an identifier that every network device uses to uniquely identify itself on a network.
  It's made up of a 6 byte hexadecimal number that is burned into every NIC (network interface card).
  ```

### 3. Switch (Anahtar) ve Hub (Dağıtıcı) Çalışma Prensibi
* **Switch (Anahtar):** Tüm ağ cihazlarını birbirine bağlayan bir ağ cihazıdır. Akıllı kabul edilir çünkü kendisine bağlı cihazların MAC adreslerini öğrenebilir ve bu adresleri tablosunda saklar. Veri gönderildiğinde yalnızca hedef port adresine yönlendirir.
* **Hub (Dağıtıcı):** Switch'lere benzer ancak akıllı değildirler. Tablo kullanmazlar, MAC adreslerini saklamazlar ve portlarına hangi cihazların bağlı olduğunu bilmezler. Bir porta çerçeve geldiğinde, hangi porta göndereceğini bilmediği için çerçeveyi **her porta** iletir. Bu durum gereksiz trafik ve güvenlik sorunlarına yol açar (bu yüzden artık kullanılmamaktadır).
* **Ekran İçeriği Örnek Tablo (Switch Tablosu):**
  ```text
  PORT: 2 | DEVICE: DETECTED | MAC ADDRESS: 00-04-5A-63-A1-66
  PORT: 3 | DEVICE: DETECTED | MAC ADDRESS: 90-02-7B-C2-C0-67
  PORT: 10 | DEVICE: DETECTED | MAC ADDRESS: 32-07-9A-92-A2-00
  PORT: 11 | DEVICE: DETECTED | MAC ADDRESS: 72-00-FA-63-A9-52
  ```

### 4. MAC Flooding Saldırısı Nasıl Gerçekleşir?
* Saldırgan ağa katılır ve switch'i aşırı yüklemek amacıyla sahte (fraudulent) MAC adreslerine sahip sahte veri akışı göndermeye başlar.
* Switch bu girdileri aldığında, hafızası trafik akışını işleyemediği için tablosu aşırı yüklenir.
* Switch, **Fail Open Mode** (Açık Kalma Modu) adı verilen duruma geçer. Bu modda switch bir hub gibi davranmaya başlar ve trafiği her porta yönlendirmeye başlar.
* Bu durum, saldırganın ağ verilerini yakalamak ve hassas bilgileri çalmak için **paket dinleyici (packet sniffer)** gibi bir program kullanmasına olanak tanır.
* Genellikle daha gelişmiş saldırılardan önceki ilk adımlardan biridir.

### 5. MAC Flooding Saldırısından Korunma Yöntemleri
* **Port Güvenliği (Port Security):** Switch tablosuna eklenebilecek yeni MAC adreslerinin miktarını sınırlayarak switch'in meşru MAC adreslerini depolamasını ve sahte olanları reddetmesini sağlar.
* **MAC Adresi Filtreleme (MAC Address Filtering):** Switch'i yalnızca meşru MAC adreslerinden gelen verileri kabul edecek şekilde yapılandırır.
* **EKRAN İÇERİĞİ:** 
  ```text
  Port security limits the amount of new MAC addresses that can be added to a switch's table.
  MAC address filtering configures the switch to only accept data from legitimate MAC addresses.
  ```

## ⚡ Anahtar Kavramlar Sözlüğü
* **MAC Flooding:** Bir ağ switch'inin MAC adresi tablosunu sahte adreslerle doldurarak çöktürmeyi amaçlayan ağ saldırısı.
* **MAC Adresi (Media Access Control Address):** Ağ cihazlarının ağ üzerinde benzersiz kimlik belirlemesini sağlayan 6 baytlık heksadesimal tanımlayıcı.
* **NIC (Network Interface Card):** Ağ arabirim kartı; üretici tarafından MAC adresinin işlendiği donanım birimi.
* **Switch (Anahtar):** Bağlı cihazların MAC adreslerini öğrenen ve trafiği hedefe yönlendiren akıllı ağ cihazı.
* **Hub (Dağıtıcı):** MAC adresi tablosu tutmayan, gelen trafiği tüm portlara yayınlayan akıllı olmayan eski tip ağ cihazı.
* **Fail Open Mode:** Switch hafızası dolduğunda bir hub gibi davranarak tüm trafiği tüm portlara yönlendirdiği mod.
* **Port Security (Port Güvenliği):** Switch tablosuna eklenebilecek yeni MAC adresi sayısını sınırlayan koruma yöntemi.
* **MAC Address Filtering (MAC Adresi Filtreleme):** Switch'in yalnızca meşru MAC adreslerinden veri kabul etmesini sağlayan yapılandırma.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** MAC adresinin yapısal özellikleri nelerdir?
   * **Cevap:** 6 bayt uzunluğunda, heksadesimal (onaltılık) bir sayıdır ve üreticisi tarafından her ağ arabirim kartına (NIC) kalıcı olarak işlenmiştir.
2. **Soru:** Switch ile Hub arasındaki temel fark nedir?
   * **Cevap:** Switch akıllıdır; cihazların MAC adreslerini bir tabloda saklar ve veriyi yalnızca hedeflenen porta iletir. Hub ise akıllı değildir, tablo kullanmaz ve gelen çerçeveyi her porta yönlendirir.
3. **Soru:** MAC flooding saldırısı sonucunda switch hangi moda geçer ve bu mod ne anlama gelir?
   * **Cevap:** Switch, **Fail Open Mode** (Açık Kalma Modu)'na geçer. Bu modda switch bir hub gibi davranmaya başlar ve gelen tüm trafiği her porta iletir.
4. **Soru:** Port güvenliği (port security) saldırıları önlemede nasıl bir işlev görür?
   * **Cevap:** Switch tablosuna eklenebilecek yeni MAC adreslerinin miktarını sınırlandırarak switch'in meşru MAC adreslerini saklamasını ve sahte olanları reddetmesini sağlar.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Ağ donanımlarının (Switch ve Hub) katman mimarisindeki yerini ve OSI modeli içerisindeki rollerini inceleyin.
* Paket yakalama araçlarının (Packet Sniffer) çalışma mantığını ve ağ analizindeki yerini araştırın.
* Port güvenliği ve MAC filtreleme konfigürasyonlarının gerçek ağ cihazlarında (örneğin Cisco switch'ler) nasıl uygulandığını inceleyin.
