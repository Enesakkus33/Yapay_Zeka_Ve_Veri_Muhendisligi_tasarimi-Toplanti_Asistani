# ARP Explained - Address Resolution Protocol

## 🎯 Genel Özet
Bu ders, **Adres Çözümleme Protokolü (Address Resolution Protocol - ARP)** kavramını, temel işlevini ve yerel ağlardaki rolünü ele almaktadır. Protokolün IP adreslerini MAC adreslerine nasıl dönüştürdüğü, ARP önbelleğinin (`ARP Cache`) nasıl çalıştığı ve dinamik ile statik ARP girdileri arasındaki farklar pratik örneklerle açıklanmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. ARP Nedir? (Temel Kavramlar ve Amaç)
2. ARP Çalışma Meknizması (Örnek Senaryo)
3. ARP Önbelleği (ARP Cache) ve Komut Satırı Kullanımı
4. ARP Girdilerinin Türleri: Dinamik ve Statik Girdiler

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. ARP Nedir? (Temel Kavramlar ve Amaç)
* **ARP (Address Resolution Protocol)**, IP adreslerini MAC adreslerine çözmek için kullanılan bir protokoldür.
* **MAC address (MAC adresi)**, bir cihazın fiziksel adresidir. Her ağ arayüz kartına (network interface card) atanmış küresel olarak benzersiz bir numaradır.
* Bir cihaz yerel alan ağında (`local area network`) başka bir cihazla iletişim kurmak istediğinde o cihazın MAC adresine ihtiyaç duyar ve cihazlar MAC adresini edinmek için **ARP** kullanır.
* **IP address (IP adresi)** bir ağ üzerindeki cihazı konumlandırmak için kullanılırken, MAC adresi gerçek cihazı tanımlar.

### 2. ARP Çalışma Meknizması (Örnek Senaryo)
* Örneğin, Bilgisayar A, Bilgisayar B ile iletişim kurmak istesin. Bilgisayar A, Bilgisayar B'nin IP adresini zaten bilmektedir ancak iletişim kurabilmek için MAC adresine de ihtiyaç duyar.
* MAC adresini bulmak için Bilgisayar A, öncelikle dahili listesi olan **ARP Cache (ARP Önbelleği)** kısmına bakar ve Bilgisayar B'nin IP adresinin eşleşen bir MAC adresine sahip olup olmadığını kontrol eder.
* Eğer önbellekte yoksa, Bilgisayar A ağ üzerinde bir **broadcast message (yayın mesajı)** göndererek her cihaza hangi bilgisayarın belirli IP adresine sahip olduğunu sorar ve MAC adresini talep eder.
* Eşleşen IP adresine sahip olan bilgisayar geri yanıt vererek Bilgisayar A'ya kendi MAC adresini bildirir.
* MAC adresi alındıktan sonra iki cihaz arasında iletişim gerçekleşebilir. Bilgisayar A MAC adresini aldığında bu bilgiyi **ARP Cache** içine kaydeder.

### 3. ARP Önbelleği (ARP Cache) ve Komut Satırı Kullanımı
* **ARP Cache**, ağı daha verimli hale getirmek için kullanılır. IP adresi ile MAC adresi eşleşmelerini saklar; böylece bir sonraki iletişimde ağın tamamına yayın mesajı göndermesine gerek kalmaz, doğrudan ARP önbelleğine bakar.
* Windows komut isteminde (`command prompt`) ARP aracı kullanılarak bu durum kontrol edilebilir.
* İlk aşamada komut satırına `arp -a` yazıldığında önbelleğin boş olduğu görülür:
```
C:\Users\Admin> arp -a

No ARP Entries Found
```
* İletişim gerçekleşip adres öğrenildikten sonra, `arp -a` komutunun çıktısında IP adresi ve eşleşen MAC adresinin önbelleğe eklendiği görülür:
```
Internet Address | Physical Address | Type
10.0.0.4 | 00-0b-fc-30-e7-8d | dynamic
```

### 4. ARP Girdilerinin Türleri: Dinamik ve Statik Girdiler
* İki farklı ARP girdisi türü vardır: **dynamic (dinamik)** ve **static (statik)**.
* **Dinamik girdi (dynamic entry)**: Bir cihaz ağ üzerinde MAC adresi talep eden bir yayın mesajı gönderdiğinde otomatik olarak oluşturulur. Kalıcı değildirler, kullanılmayan girdilerle önbelleğin dolmaması için periyodik olarak temizlenirler (`flushed out`).
* **Statik girdi (static entry)**: Birinin ARP komut satırı aracını kullanarak IP adresi ile MAC adresi eşleşmesini manuel olarak girdiği girdidir.
* Statik ARP girdisi oluşturmak için komut satırına `arp -s` yazılır ve ardından sırasıyla IP adresi ve MAC adresi girilir:
```
C:\Users\Admin> arp -s 10.0.0.3 90-02-
```
* Önbellek tekrar incelendiğinde statik ARP girdisi de tabloda yer alır:
```
Internet Address | Physical Address | Type
10.0.0.4 | 00-0b-fc-30-e7-8d | dynamic
10.0.0.3 | 90-02-7b-c2-c0-67 | static
```
* Ağ yöneticileri (`network administrators`), ağ üzerindeki gereksiz ARP yayın trafiğini azaltmak için statik girdileri kullanırlar. İki cihazın sürekli olarak birbiriyle iletişim kuracağı biliniyorsa statik girdiler idealdir.

## ⚡ Anahtar Kavramlar Sözlüğü
* **ARP (Address Resolution Protocol - Adres Çözümleme Protokolü):** IP adreslerini MAC adreslerine çeviren protokol.
* **MAC address (Media Access Control address - MAC Adresi):** Ağ arayüz kartlarına atanan küresel olarak benzersiz fiziksel adres.
* **IP address (Internet Protocol Address - IP Adresi):** Cihazları bir ağ üzerinde konumlandırmak için kullanılan mantıksal adres.
* **ARP Cache (ARP Önbelleği):** Cihazların IP-MAC adresi eşleşmelerini sakladığı dahili liste.
* **Broadcast message (Yayın Mesajı):** Ağdaki tüm cihazlara gönderilen mesaj.
* **Dynamic entry (Dinamik Girdi):** Yayın mesajları sonucunda otomatik oluşan ve periyodik olarak temizlenen geçici ARP kaydı.
* **Static entry (Statik Girdi):** Ağ yöneticileri tarafından manuel olarak eklenen kalıcı ARP kaydı.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** ARP'nin temel amacı nedir? IP adresi ile MAC adresinin ağdaki rolleri arasındaki fark nedir?
   * **Cevap:** ARP, IP adreslerini MAC adreslerine çözmek için kullanılır. IP adresi bir cihazı ağ üzerinde konumlandırmak için kullanılırken, MAC adresi gerçek cihazı tanımlar.
2. **Soru:** Bilgisayar A, Bilgisayar B ile iletişim kurmak istediğinde ve ARP önbelleğinde B'ye ait bilgi bulunmadığında süreç nasıl işler?
   * **Cevap:** Bilgisayar A ağa bir yayın mesajı göndererek ilgili IP adresine sahip olan cihazın MAC adresini ister. Eşleşen IP adresine sahip bilgisayar yanıt vererek kendi MAC adresini Bilgisayar A'ya bildirir ve böylece iletişim kurulur.
3. **Soru:** ARP önbelleğinin (`ARP Cache`) ağ verimliliği açısından sağladığı fayda nedir?
   * **Cevap:** IP'den MAC'e adres eşleşmelerini saklar; böylece sonraki iletişimlerde ağın tamamına yayın mesajı gönderme ihtiyacını ortadan kaldırarak doğrudan önbellekten kontrol yapılmasını sağlar.
4. **Soru:** Dinamik ve statik ARP girdileri arasındaki temel farklar nelerdir?
   * **Cevap:** Dinamik girdiler cihazlar tarafından otomatik oluşturulur ve önbelleğin dolmaması için periyodik olarak silinir (kalıcı değildir). Statik girdiler ise ağ yöneticileri tarafından manuel olarak girilir, gereksiz yayın trafiğini azaltmak için kullanılır ve kalıcıdır.
5. **Soru:** Windows komut isteminde ARP önbelleğini görüntülemek ve statik bir ARP girdisi eklemek için hangi komutlar kullanılır?
   * **Cevap:** Önbelleği görüntülemek için `arp -a`, statik girdi eklemek için ise `arp -s` komutu (ardından IP ve MAC adresiyle birlikte) kullanılır.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Kendi bilgisayarınızda komut istemini (`cmd`) açarak `arp -a` komutunu çalıştırın ve mevcut ARP önbelleğinizi inceleyin.
* Yerel ağdaki (LAN) cihazların haberleşirken OSI veya TCP/IP modelinin hangi katmanlarında (Veri Bağı ve Ağ Katmanı) ARP'nin konumlandığını araştırın.
* ARP zehirlenmesi (ARP Spoofing / ARP Poisoning) gibi güvenlik açıklarının nasıl çalıştığını ve ARP protokolünün güvenlik zaaflarını inceleyin.
