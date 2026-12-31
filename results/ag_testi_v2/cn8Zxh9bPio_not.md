# ARP Explained - Address Resolution Protocol

## 🎯 Genel Özet
Bu ders notu, yerel ağlarda IP adreslerini fiziksel donanım adreslerine çevirmek için kullanılan **Adres Çözümleme Protokolü (Address Resolution Protocol - ARP)** mekanizmasını açıklamaktadır. **ARP önbelleği (ARP Cache)** yapısı, dinamik ve statik girdi türleri ile Windows komut satırı üzerindeki kullanım örnekleri detaylandırılmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. ARP Nedir? (Temel Tanım ve Amaç)
2. IP ve MAC Adresi İlişkisi ile ARP Çalışma Mantığı
3. ARP Önbelleği (ARP Cache) ve Windows Komut Satırı Kullanımı
4. ARP Girdi Türleri: Dinamik ve Statik Girdiler

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. ARP Nedir? (Temel Tanım ve Amaç)
* **ARP (Address Resolution Protocol)**, **IP adreslerini (IP addresses)** **MAC adreslerine (MAC addresses)** çözmek için kullanılan bir protokoldür.
* **MAC adresi (MAC address)**, bir cihazın fiziksel adresidir ve her ağ arayüz kartına (network interface card) atanmış küresel olarak benzersiz bir numaradır.
* Bir cihaz yerel alan ağında (local area network) başka bir cihazla iletişim kurması gerektiğinde, o cihazın **MAC adresine** ihtiyaç duyar ve cihazlar bu adresi edinmek için **ARP** kullanır.

### 2. IP ve MAC Adresi İlişkisi ile ARP Çalışma Mantığı
* **IP adresi**, bir ağ üzerinde cihazı konumlandırmak için kullanılır; **MAC adresi** ise gerçek cihazı tanımlar.
* **Örnek Senaryo:** Bilgisayar A, Bilgisayar B ile iletişim kurmak istemektedir. Bilgisayar A, Bilgisayar B'nin IP adresini zaten bilmektedir ancak iletişim kurabilmek için hâlâ **MAC adresine** ihtiyacı vardır.
* **MAC adresini bulma süreci:**
  1. Bilgisayar A, öncelikle Bilgisayar B'nin IP adresine karşılık gelen bir **MAC adresi** olup olmadığını görmek için **ARP önbelleği (ARP Cache)** adı verilen dahili listesine bakar.
  2. Önbellekte bulunamazsa, Bilgisayar A ağ üzerinde bir yayın mesajı (broadcast message) göndererek her cihaza hangi bilgisayarın belirli bir IP adresine sahip olduğunu sorar ve **MAC adresi** ister.
  3. Eşleşen IP adresine sahip bilgisayar yanıt vererek Bilgisayar A'ya kendi **MAC adresini** bildirir.
  4. **MAC adresi** alındıktan sonra iki cihaz arasında iletişim gerçekleşebilir.
  5. Bilgisayar A, **MAC adresini** edindikten sonra bu bilgiyi **ARP önbelleğine (ARP Cache)** kaydeder.

### 3. ARP Önbelleği (ARP Cache) ve Windows Komut Satırı Kullanımı
* **ARP önbelleği (ARP Cache)**, ağı daha verimli hale getirmek için kullanılır.
* **IP adresi** ile **MAC adresi** eşleşmelerini saklar; böylece ağdaki bir cihazla bir sonraki iletişim kurma ihtiyacında, tüm ağa bir yayın mesajı göndermek zorunda kalmaz, doğrudan **ARP önbelleğine** bakar.
* Windows komut isteminde **ARP** aracını kullanarak ve `arp -a` yazarak bu kontrol yapılabilir.
* **Ekran İçeriği Örnekleri ve Komut Çıktıları:**
  * Başlangıçta önbellek boş durumdayken:
```cmd
C:\Users\Admin> arp -a

No ARP Entries Found
```
  * Bilgisayar A yanıtı alıp **MAC adresini** kaydettikten sonra `arp -a` komutunun çıktısı:
```text
Internet Address | Physical Address | Type
10.0.0.4 | 00-0b-fc-30-e7-8d | dynamic
```

### 4. ARP Girdi Türleri: Dinamik ve Statik Girdiler
* ARP girdilerinin **dinamik** ve **statik** olmak üzere iki farklı türü bulunmaktadır.
* **Dinamik Girdi (Dynamic Entry):** Bir cihaz ağ üzerinde bir **MAC adresi** talep eden bir yayın mesajı gönderdiğinde otomatik olarak oluşturulur (tıpkı yukarıdaki örnekte olduğu gibi). Dinamik girdiler kalıcı değildir; önbelleğin kullanılmayan çok fazla girdiyle dolmaması için periyodik olarak temizlenir (flushed out).
* **Statik Girdi (Static Entry):** Bir kişinin **ARP komut satırı aracı (ARP command line utility)** kullanarak bir **IP adresi** ile **MAC adresi** eşleşmesini manuel olarak girdiği girdidir.
  * Statik ARP girdisi oluşturmak için komut satırına `arp -s` komutu ve ardından **IP adresi** ile **MAC adresi** yazılır.
  * **Ekran İçeriği Örnekleri ve Komut Çıktıları:**
```cmd
C:\Users\Admin> arp -s 10.0.0.3 90-02-7b-c2-c0-67
```
  * Statik girdi eklendikten sonra **ARP önbelleği** görüntülendiğinde sonuç şu şekildedir:
```text
Internet Address | Physical Address | Type
10.0.0.4 | 00-0b-fc-30-e7-8d | dynamic
10.0.0.3 | 90-02-7b-c2-c0-67 | static
```
  * Ağ yöneticileri, bir ağdaki gereksiz **ARP** yayın trafiğini azaltmak için statik girdileri kullanır. Örneğin, iki cihazın sürekli olarak birbiriyle iletişim kuracağı biliniyorsa statik girdiler idealdir.

## ⚡ Anahtar Kavramlar Sözlüğü
* **Adres Çözümleme Protokolü (Address Resolution Protocol - ARP):** IP adreslerini fiziksel MAC adreslerine çözmek için kullanılan protokol.
* **MAC Adresi (MAC address):** Her ağ arayüz kartına atanmış küresel olarak benzersiz fiziksel cihaz adresi.
* **IP Adresi (IP address):** Bir cihazı ağ üzerinde konumlandırmak için kullanılan adres.
* **ARP Önbelleği (ARP Cache):** IP adresi ile MAC adresi eşleşmelerinin saklandığı dahili liste.
* **Yayın Mesajı (Broadcast message):** Ağdaki tüm cihazlara gönderilen mesaj.
* **Dinamik Girdi (Dynamic entry):** Cihazlar arası istekler sonucunda otomatik oluşturulan ve periyodik olarak temizlenen geçici ARP girdisi.
* **Statik Girdi (Static entry):** Komut satırı kullanılarak manuel olarak eklenen kalıcı ARP girdisi.
* **ARP Komut Satırı Aracı (ARP command line utility):** ARP önbelleğini görüntülemek ve yönetmek için kullanılan araç (`arp -a`, `arp -s`).

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** ARP protokolünün temel amacı nedir?
   * **Cevap:** IP adreslerini yerel ağ üzerindeki fiziksel MAC adreslerine çözmektir.
2. **Soru:** Bilgisayar A, Bilgisayar B'nin IP adresini bildiği halde onunla iletişim kurmak için neden MAC adresine ihtiyaç duyar?
   * **Cevap:** IP adresi cihazı ağ üzerinde konumlandırmak için kullanılırken, yerel ağda gerçek cihazı tanımlayan ve iletişimi sağlayan fiziksel adres MAC adresidir.
3. **Soru:** Windows komut satırında ARP önbelleğini görüntülemek için hangi komut kullanılır?
   * **Cevap:** `arp -a` komutu kullanılır.
4. **Soru:** Dinamik ve statik ARP girdileri arasındaki temel fark nedir?
   * **Cevap:** Dinamik girdiler, cihazların yayın mesajı göndermesiyle otomatik olarak oluşturulur ve önbelleğin dolmaması için periyodik olarak temizlenir (kalıcı değildir). Statik girdiler ise ağ yöneticileri tarafından `arp -s` komutuyla manuel olarak oluşturulur.
5. **Soru:** Ağ yöneticileri neden statik ARP girdilerini tercih eder?
   * **Cevap:** Ağdaki gereksiz ARP yayın trafiğini azaltmak için tercih ederler; özellikle sürekli birbiriyle iletişim kuracağı bilinen iki cihaz için idealdir.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Kendi bilgisayarınızda komut istemini (Command Prompt) açarak `arp -a` komutunu çalıştırın ve mevcut ARP önbelleğinizi inceleyin.
* Yerel ağ (LAN) iletişiminde paketlerin MAC ve IP adreslerini nasıl kullandığını incelemek için OSI modeli veya TCP/IP katmanları üzerindeki veri bağlantı (data link) ve ağ (network) katmanı ilişkilerini gözden geçirin.
