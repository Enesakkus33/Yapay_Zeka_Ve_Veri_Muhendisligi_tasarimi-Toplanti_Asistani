# What is a Proxy Server?

## 🎯 Genel Özet
Bu video, bir **proxy sunucusu (proxy server)** kavramını, nasıl çalıştığını ve sağladığı temel faydaları açıklamaktadır. Normal web tarama sürecinde bir aracı (middleman) olarak görev yapan proxy sunucularının gizlilik, hız, bant genişliği tasarrufu ve etkinlik kaydı gibi avantajları detaylandırılmaktadır. Ayrıca, proxy sunucularının veri şifreleme konusundaki eksiklikleri ele alınarak **VPN (Virtual Private Network)** ile arasındaki temel farklar vurgulanmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. Proxy Sunucusu Nedir?
2. Proxy Sunucusu Kullanmanın Faydaları
   - 2.1 Gizlilik (Privacy)
   - 2.2 Hız (Speed) ve Bant Genişliği Tasarrufu (Saves Bandwidth)
   - 2.3 Etkinlik Günlüğü (Activity Logging)
3. Proxy Sunucularının Sınırlamaları
4. VPN (Virtual Private Network) Nedir ve Özellikleri Nelerdir?

## 🇰 Kapsamlı Notlar ve Açıklamalar

### 1. Proxy Sunucusu Nedir?
Bir **proxy sunucusu (proxy server)**, internet üzerindeki verileri (örneğin bir web sayfasını) bir kullanıcı adına getiren (retrieves) bir sunucudur. Normal şartlarda bir bilgisayar internetteki bir web sayfasını görüntülemek istediğinde, web tarayıcısını açar, adresi yazar ve web sayfasını doğrudan ilgili web sunucusundan alır. 

Bir proxy sunucusu üzerinden geçildiğinde ise şu süreç gerçekleşir:
* Proxy sunucusu bir **aracı (middleman)** gibi hareket eder.
* Bilgisayarınızdan gelen isteği **proxy sunucusu** alır.
* Proxy sunucusu, web sayfasını sizin adınıza doğrudan internetten (web sunucusundan) çeker.
* Çektiği web sayfasını sizin bilgisayarınıza gönderir.

> **EKRAN İÇERİĞİ:** Video boyunca ekranda proxy faydalarını gösteren listeler ve aktivite kayıtlarını gösteren tablolar paylaşılmıştır.

### 2. Proxy Sunucusu Kullanmanın Faydaları
Proxy sunucusu kullanmanın birkaç temel faydası bulunmaktadır:

#### 2.1 Gizlilik (Privacy)
> **EKRAN İÇERİĞİ:** Proxy benefits: Privacy - allows you to surf the internet anonymously.

Proxy, internette **anonim (anonymously)** olarak gezinmenizi sağlar çünkü **IP adresinizi (IP address)** gizler. Normalde bir web sitesini ziyaret ettiğinizde genel IP adresiniz (public IP address) görünür durumdadır ve belirli kişiler hangi web sitelerini ziyaret ettiğinizi bilebilir. Proxy kullanıldığında ise:
* Sizin IP adresiniz görünmez hale gelir.
* Web sayfasını proxy sunucusu çektiği için, web sayfasını görüntüleyen tek IP adresi proxy sunucusunun IP adresi olur.
* Bilgisayarınızdan çıkan istekte sizin IP adresiniz orada durur ve geri kalan işi proxy'nin IP adresi yapar.

#### 2.2 Hız (Speed) ve Bant Genişliği Tasarrufu (Saves Bandwidth)
> **EKRAN İÇERİĞİ:** Proxy benefits: Privacy - allows you to surf the internet anonymously., Speed / Saves bandwidth

* **Hız:** Örneğin bir şirket proxy sunucusu kullandığında, bir kullanıcı web sayfası istediğinde proxy bu sayfayı internetten alır ve merkezi bir **önbellek veritabanında (centralized cache database)** saklar. Farklı bir bilgisayardaki başka bir kullanıcı, veritabanında saklanan bir web sayfasına gitmek istediğinde, proxy sunucusunun tekrar internete çıkmasına gerek kalmaz. Sayfayı doğrudan veritabanından alıp kullanıcıya gönderir, bu da web sayfası getirme işlemini çok daha hızlı hale getirir.
* **Bant Genişliği Tasarrufu (Saves bandwidth):** Veriler veritabanında saklandığı için, internete veri çekmek amacıyla çıkma ihtiyacını azaltır ve bant genişliği tasarrufu sağlar.

#### 2.3 Etkinlik Günlüğü (Activity Logging)
> **EKRAN İÇERİĞİ:** Proxy benefits: Privacy - allows you to surf the internet anonymously., Speed, Saves bandwidth, Activity logging

> **EKRAN İÇERİĞİ (Tablo Örneği - Aktivite Günlüğü):**
> * IP ADDRESS: `192.168.1.2`, WEBSITE: `www.example.com`, TIME: `01.30`
> * IP ADDRESS: `192.168.1.3`, WEBSITE: `www.hotmail.com`, TIME: `15.35`
> * IP ADDRESS: `192.168.1.4`, WEBSITE: `www.powercert.com`, TIME: `7.55`
> * IP ADDRESS: `192.168.1.5`, WEBSITE: `www.youtube.com`, TIME: `10.01`
> * IP ADDRESS: `192.168.1.6`, WEBSITE: `www.microsoft.com`, TIME: `2.50`
> * IP ADDRESS: `192.168.1.7`, WEBSITE: `www.mlb.com`, TIME: `1.44`

Birçok şirket, çalışanlarının hangi web sitelerine baktığını takip etmek için proxy kullanır. Çalışanlar internette gezinirken proxy, hangi web sitelerini ziyaret ettiklerini ve bu sitelerde ne kadar süre kaldıklarının bir kaydını (record) tutar. Ek olarak şirketler, çalışanların belirli web sitelerini ziyaret etmesini engellemek için proxy'yi belirli siteleri **engellemek (block)** üzere yapılandırabilir.

### 3. Proxy Sunucularının Sınırlamaları
Bir proxy sunucusunun yapamadığı dikkat çeken bir şey vardır: **İnternette gezinirken verileri şifrelemek (encrypt data).** Veriler şifrelenmediğinde, uygun ekipmanlara sahip **hack'çiler (hackers)**, **İSS'ler (ISPs - Internet Service Providers)** veya **hükümetler (governments)** tarafından veriler ele geçirilebilir (intercepted).

### 4. VPN (Virtual Private Network) Nedir ve Özellikleri Nelerdir?
Proxy sunucusunun veri şifreleme eksikliği nedeniyle **VPN (Virtual Private Network - Sanal Özel Ağ)** devreye girer. 

* **IP Gizleme ve Şifreleme:** VPN, yalnızca IP adresinizi gizlemekle kalmaz, aynı zamanda bilgisayarınız ile internet arasında aktarılan verileri de **şifreler (encrypts)**.
* **Gizlilik ve Kayıt Tutmama (No Logging):** Web sayfalarını görüntülemek veya dosya aktarmak gibi internet üzerindeki tüm etkinlikleriniz VPN kullanıldığında şifrelenir, gizli tutulur ve hiçbir kayıt tutulmaz (no logging is involved).
* **Güvenli Tünel:** VPN, internet üzerinden iki nokta arasında **özel, güvenli bir tünel (dedicated secure tunnel)** sağlar.

## ⚡ Anahtar Kavramlar Sözlüğü
* **Proxy Sunucusu (Proxy Server):** Bir kullanıcının adına internetten veri (web sayfası vb.) alan aracı sunucu.
* **IP Adresi (IP Address):** İnternete bağlanan cihazların ağ üzerindeki konumunu belirten benzersiz adres; proxy kullanımı ile gizlenebilir.
* **Önbellek Veritabanı (Cache Database):** Proxy sunucusunun daha önce istenen web sayfalarını sakladığı merkezi veri tabanı.
* **Etkinlik Günlüğü (Activity Logging):** Kullanıcıların ziyaret ettiği web sitelerinin ve bu sitelerde geçirilen sürelerin kaydedilmesi işlemi.
* **Şifreleme (Encryption):** Verilerin yetkisiz kişilerin okuyamayacağı şekilde dönüştürülmesi işlemi; proxy yapamaz, VPN yapar.
* **VPN (Virtual Private Network):** Hem IP adresini gizleyen hem de bilgisayar ile internet arasındaki veri trafiğini şifreleyen sanal özel ağ teknolojisi.
* **İSS (ISP - Internet Service Provider):** İnternet Servis Sağlayıcısı.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Bir proxy sunucusunun temel tanımı nedir ve normal web tarama sürecinden farkı nedir?
   * **Cevap:** Proxy sunucusu, bilgisayarınız ile internet arasında bir aracı (middleman) gibi çalışan, web sayfalarını sizin adınıza doğrudan çekip bilgisayarınıza ileten bir sunucudur. Normal taramada bilgisayar doğrudan web sunucusuna bağlanırken, proxy kullanımında istek önce proxy sunucusuna gider.
2. **Soru:** Proxy sunucusu kullanmanın şirketlere ve kullanıcılara sağladığı 4 ana fayda nelerdir?
   * **Cevap:** 1) Gizlilik (IP adresini gizleyerek anonim sörf imkanı), 2) Hız (önbellekleme sayesinde), 3) Bant genişliği tasarrufu, 4) Etkinlik günlüğü (çalışan takibi ve site engelleme).
3. **Soru:** Proxy sunucularının en önemli eksikliği (yapamadığı işlem) nedir?
   * **Cevap:** İnternette gezinirken verileri şifreleyemez (encrypt data). Şifrelenmeyen veriler hacker'lar, İSS'ler veya hükümetler tarafından ele geçirilebilir.
4. **Soru:** VPN (Virtual Private Network), bir proxy sunucusundan hangi temel özellikleriyle ayrılır?
   * **Cevap:** VPN, IP adresini gizlemesinin yanı sıra bilgisayar ile internet arasındaki verileri şifreler, etkinlikler için kayıt tutmaz (no logging) ve iki nokta arasında özel, güvenli bir tünel sağlar.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Ağ topolojileri ve istemci-sunucu (client-server) mimarileri üzerine temel ağ bilgilerinizi gözden geçirin.
* Proxy türleri (Forward Proxy ve Reverse Proxy) arasındaki farkları araştırarak konuyu derinleştirin.
* VPN teknolojilerinin (örneğin tünelleme protokolleri ve şifreleme algoritmaları) çalışma prensiplerini inceleyin.
