# DDNS - Dynamic DNS Explained

## 🎯 Genel Özet
Bu videoda, **Dinamik Alan Adı Sistemi (Dynamic Domain Name System - DDNS)** kavramı, geleneksel **Alan Adı Sistemi (Domain Name System - DNS)** ile olan ilişkisi ve ev ağlarındaki kullanım amaçları ele alınmaktadır. Ev kullanıcılarının internet servis sağlayıcıları tarafından atanan **dinamik IP adresi (dynamic IP address)** değişimlerine rağmen evdeki cihazlara (bilgisayar, yönlendirici, güvenlik kamerası vb.) her yerden nasıl erişebileceği açıklanmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. DNS ve Sabit IP Adresi (Static IP Address) İlişkisi
2. Dinamik IP Adresleri ve DDNS İhtiyacı
3. DDNS (Dynamic Domain Name System) Nedir ve Nasıl Çalışır?
4. DDNS Hizmet Sağlayıcıları ve Kullanımı

## 📦 Kapsamlı Notlar ve Açıklamalar

### 1. DNS ve Sabit IP Adresi (Static IP Address) İlişkisi
* **Alan Adı Sistemi (Domain Name System - DNS)**, web tarayıcısına yazılan bir web adresini **IP adresi (IP address)**'ne dönüştürür.
* Örneğin, web tarayıcısına `youtube.com` yazıldığında, **DNS sunucusu (DNS server)** veritabanında bu alan adıyla eşleşen IP adresini arar ve bulduğunda alan adını YouTube web sunucusunun IP adresine dönüştürür.
* **EKRAN İÇERİĞİ:** DNS transforms a domain name into an I.P. address.
* Bir DNS veritabanında, `youtube.com` gibi bir alan adı bir IP adresine bağlanır (mapped or joined). Bu IP adresinin **sabit IP (static IP)** olması gerekir; çünkü YouTube'un IP adresi değişirse insanlar eski IP adresiyle siteye erişemez.
* IP adresi değişirse, DNS'in veritabanını yeni IP ile güncellemesi **24 saate kadar** sürebilir. Bu durum YouTube'un 24 saate kadar iş kaybı yaşamasına neden olur. Web sitelerinin ve şirketlerin dinamik IP yerine sabit IP tercih etmesinin temel sebebi budur.
* **EKRAN İÇERİĞİ:** In a DNS database, a domain name is mapped or joined with an I.P. address. Must (should) be a static I.P. address.

### 2. Dinamik IP Adresleri ve DDNS İhtiyacı
* DNS **sabit IP adresleri** ile kullanılırken, **dinamik DNS (dynamic DNS)** **dinamik IP adresleri** ile kullanılır.
* **EKRAN İÇERİĞİ:** DNS is used with static I.P. addresses. Dynamic DNS is used with dynamic IP addresses.
* Dinamik IP adresi, bir **DHCP sunucusu (DHCP server)** tarafından cihaza atanan ve periyodik olarak değişen IP adresidir.
Evlerde kullanılan internet servisleri sabit IP yerine dinamik IP verir. Örneğin, işte evdeki bilgisayarınızın IP adresini bilerek **Microsoft Remote Desktop** (Uzak Masaüstü) servisi ile bağlanmak istediğinizde, IP adresi değiştiğinde artık eski IP ile bağlanamazsınız.

### 3. DDNS (Dynamic Domain Name System) Nedir ve Nasıl Çalışır?
* **Dinamik DNS (Dynamic Domain Name System)**, IP adresiniz değişse bile evinizdeki cihazlara dünyanın her yerinden erişmenizi sağlayan bir servistir.
* **EKRAN İÇERİĞİ:** Dynamic DNS allows you to access devices in your home.
* DDNS, `myhomepc.ddns.org` gibi özel bir **ana bilgisayar adı (hostname)** oluşturmanıza ve bunu bilgisayarınıza bağlamanıza olanak tanır.
* **EKRAN İÇERİĞİ:** Dynamic DNS allows you to access your home computer even if your I.P. address changes. Custom hostname created with DDNS.
* Evdeki IP adresiniz değişirse, DDNS yeni IP adresini otomatik olarak günceller ve özel ana bilgisayar adınızla eşleştirir.
* Ev bilgisayarınıza tekrar erişmek istediğinizde IP adresi yerine DDNS ile oluşturduğunuz özel ana bilgisayar adını (`myhomepc.ddns.org`) yazarsınız. IP adresiniz kaç kez değişirse değişsin, evdeki bir cihaza erişmek istediğinizde her zaman IP adresi yerine özel ana bilgisayar adınızı kullanırsınız ve DDNS doğru IP adresinin ana bilgisayar adınızla eşleşmesini sağlar.
* **EKRAN İÇERİĞİ:** No matter how many times your I.P. changes, it doesn't matter. You would always use your custom hostname instead of your I.P. Dynamic DNS will always make sure that the correct I.P. address is mapped to your custom hostname.

### 4. DDNS Hizmet Sağlayıcıları ve Kullanımı
* Dinamik DNS hizmeti almak için aralarından seçim yapabileceğiniz çeşitli **satıcılar / sağlayıcılar (vendors)** bulunmaktadır.
* Bazı sağlayıcılar ücretliyken, bazıları ücretsizdir.

## ⚡ Anahtar Kavramlar Sözlüğü
* **Domain Name System (DNS):** Alan adlarını IP adreslerine dönüştüren sistem.
* **Dynamic Domain Name System (DDNS):** Değişen dinamik IP adreslerini özel bir ana bilgisayar adıyla otomatik olarak eşleştiren servis.
* **Static IP Address (Sabit IP Adresi):** Değişmeyen, sabit IP adresi.
* **Dynamic IP Address (Dinamik IP Adresi):** DHCP sunucusu tarafından atanan ve periyodik olarak değişen IP adresi.
* **DHCP Server (DHCP Sunucusu):** IP adreslerini dinamik olarak dağıtan sunucu.
* **Hostname (Ana bilgisayar adı):** Cihazları ağ üzerinde tanımlamak için kullanılan özel isim (`myhomepc.ddns.org` gibi).
* **Microsoft Remote Desktop:** Uzaktaki bir bilgisayara masaüstü üzerinden bağlanmayı sağlayan servis.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Geleneksel DNS neden sabit IP adresleri ile birlikte kullanılır?
   * **Cevap:** Çünkü bir alan adının arkasındaki IP adresi değişirse, DNS veritabanının güncellenmesi 24 saate kadar sürebilir ve web siteleri bu süreçte erişilebilirlik (iş) kaybı yaşar.
2. **Soru:** Ev internetlerinde neden sabit IP yerine dinamik IP kullanılır ve bu durum hangi sorunu doğurur?
   * **Cevap:** Ev internetleri dinamik IP kullanır çünkü IP adresleri periyodik olarak değişir; bu durum, kullanıcıların evdeki cihazlarına dışarıdan sabit bir IP adresiyle erişmesini engeller.
3. **Soru:** Dinamik DNS (DDNS) IP adres değişiklikleri sorununu nasıl çözer?
   * **Cevap:** DDNS, kullanıcıya özel bir ana bilgisayar adı (`hostname`) tanımlatır ve IP adresi her değiştiğinde bu yeni IP adresini otomatik olarak ana bilgisayar adı ile eşleştirir.
4. **Soru:** DDNS kullanırken evdeki bilgisayara bağlanmak için ne yazılır?
   * **Cevap:** IP adresi yerine DDNS ile oluşturulan özel ana bilgisayar adı (örneğin `myhomepc.ddns.org`) yazılır.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Ev ağınızda veya yönlendiricinizde (router) hangi DDNS sağlayıcılarının desteklendiğini inceleyin.
* Ücretsiz veya ücretli DDNS sağlayıcılarını araştırarak kendi ev ağınız için bir ana bilgisayar adı oluşturmayı deneyin.
* DNS ve IP adresleme temellerini pekiştirmek için önceki DNS konulu temel videoyu izleyin.
