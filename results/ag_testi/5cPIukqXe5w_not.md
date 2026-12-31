# What is a Proxy Server?

## 🎯 Genel Özet
Bu video, bir **proxy sunucusu (proxy server)** kavramını, bir kullanıcısının adına internetten veri alan bir aracı sunucu olarak açıklamaktadır. Sunumda proxy kullanımının sağladığı gizlilik, hız, bant genişliği tasarrufu ve etkinlik kaydı gibi temel faydalar detaylandırılmakta, ayrıca proxy sunucularının veri şifreleme konusundaki eksikliği **sanal özel ağ (Virtual Private Network - VPN)** karşılaştırmasıyla ele alınmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. Proxy Sunucusu Nedir?
2. Proxy Sunucusu Kullanmanın Faydaları
3. Proxy Sunucularının Sınırlamaları ve VPN (Virtual Private Network) Karşılaştırması

## <caption> Kapsamlı Notlar ve Açıklamalar

### 1. Proxy Sunucusu Nedir?
Bir **proxy sunucusu (proxy server)**, bir kullanıcısı adına internet üzerindeki verileri (örneğin bir web sayfasını) alan bir sunucudur. Normal şartlarda bir bilgisayar internetteki bir web sayfasını görüntülemek istediğinde, doğrudan bir web tarayıcısı açar, adresi yazar ve web sayfasını ilgili web sunucusundan çeker. 

Proxy kullanıldığında ise **proxy sunucusu (proxy server)** bir **aracı (middleman)** gibi hareket eder. Bilgisayarınızdan gelen isteği alır, web sayfasını doğrudan sizin adınıza internetten getirir ve ardından bilgisayarınıza gönderir.

### 2. Proxy Sunucusu Kullanmanın Faydaları
Proxy sunucusu kullanmanın çeşitli faydaları bulunmaktadır:
*   **Gizlilik (Privacy):** İnternette anonim olarak sörf yapmanızı sağlar çünkü **IP adresi (IP address)** gizlenir. Normalde bir web sitesini ziyaret ettiğinizde umumi (public) IP adresiniz görünür ve belirli kişiler hangi siteleri ziyaret ettiğinizi bilebilir. Proxy kullanıldığında ise IP adresiniz görünmez hale gelir; web sayfasına bakan yalnızca proxy sunucusunun IP adresidir.
    * *EKRAN İÇERİĞİ (Proxy benefits):* 
        * Privacy - allows you to surf the internet anonymously.
        * Speed
        * Saves bandwidth
        * Activity logging
*   **Hız (Speed):** Örneğin bir şirket **proxy sunucusu (proxy server)** kullanıyorsa ve bir kullanıcı bir web sayfası talep ettiğinde, proxy bu sayfayı internetten alır ve merkezi bir **önbellek veritabanı (centralized cache database)** içine kaydeder. Farklı bir bilgisayardaki başka bir kullanıcı proxy veritabanında saklanan bir web sayfasına gittiğinde, proxy sunucusunun internete çıkmasına gerek kalmaz; sayfayı doğrudan veritabanından alıp kullanıcıya ileterek web sayfası erişimini çok daha hızlı hale getirir.
*   **Bant Genişliği Tasarrufu (Saves bandwidth):** Veriler halihazırda veritabanında saklandığı için proxy sunucusu veriyi çekmek üzere internete çıkma ihtiyacını azaltır.
*   **Etkinlik Kaydı (Activity logging):** Birçok şirket, çalışanlarının hangi web sitelerini ziyaret ettiğini ve bu sitelerde ne kadar süre kaldıklarını takip etmek için proxy kullanır. Çalışanlar internette sörf yaparken proxy hangi siteleri ziyaret ettiklerini ve sürelerini kaydeder. Ayrıca şirketler, çalışanların belirli web sitelerini ziyaret etmesini engellemek için proxy'yi yapılandırabilir.
    * *EKRAN İÇERİĞİ (IP. ADDRESS | WEBSITE | TIME):*
        * 192.168.1.2 | www.example.com | 01.30
        * 192.168.1.3 | www.hotmail.com | 15.35
        * 192.168.1.4 | www.powercert.com | 7.55
        * 192.168.1.5 | www.youtube.com | 10.01
        * 192.168.1.6 | www.microsoft.com | 2.50
        * 192.168.1.7 | www.mlb.com | 1.44

### 3. Proxy Sunucularının Sınırlamaları ve VPN (Virtual Private Network) Karşılaştırması
Bir proxy sunucusunun yapamadığı dikkat çekici tek şey, internette sörf yaparken verileri şifrelemektir (**encrypt data**). Veriler şifrelenmediğinde, uygun ekipmanlara sahip **hacker'lar (hackers)**, **İSS'ler (ISPs)** veya hükümetler tarafından veriler ele geçirilebilir.

İşte bu noktada **sanal özel ağ (Virtual Private Network - VPN)** devreye girer. Bir **VPN**, yalnızca IP adresinizi gizlemekle kalmaz, aynı zamanda bilgisayarınız ile internet arasında aktarılan verileri de şifreler. VPN kullanırken web sayfalarını görüntülemek veya dosya transfer etmek gibi internet üzerindeki tüm etkinlikler şifrelenir, gizli tutulur ve hiçbir kayıt tutulmaz (**no logging**). Bir VPN, internet üzerinden iki nokta arasında **özel güvenli tünel (dedicated secure tunnel)** sağlar.

## ⚡ Anahtar Kavramlar Sözlüğü
*   **Proxy Sunucusu (Proxy server):** Bir kullanıcının talebi üzerine internetten veri (web sayfası vb.) alan ve aracı görevi gören sunucu.
*   **IP Adresi (IP address):** Cihazların internet veya ağ üzerindeki konumunu belirten ve iletişim kurmasını sağlayan sayısal adres.
*   **Önbellek Veritabanı (Cache database):** Daha önce erişilen web sayfalarının hızlı erişim için saklandığı merkezi veri tabanı.
*   **Etkinlik Kaydı (Activity logging):** Kullanıcıların hangi web sitelerini ziyaret ettiğinin ve ne kadar süre kaldığının kayıt altına alınması.
*   **Sanal Özel Ağ (Virtual Private Network - VPN):** IP adresini gizleyen, verileri şifreleyen ve iki nokta arasında güvenli bir tünel oluşturan ağ teknolojisi.
*   **İSS (ISPs):** İnternet Servis Sağlayıcıları.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Bir proxy sunucusunun temel görevi nedir ve bilgisayar ile web sunucusu arasında nasıl bir rol oynar?
   * **Cevap:** Proxy sunucusu, bilgisayarınızdan gelen istekleri alarak web sayfasını sizin adınıza doğrudan internetten çeken ve bilgisayarınıza gönderen bir aracı (middleman) görevi görür.
2. **Soru:** Şirketlerin proxy sunucularında önbellek (cache) kullanması hız ve bant genişliği açısından ne tür avantajlar sağlar?
   * **Cevap:** Proxy, talep edilen web sayfalarını merkezi bir veritabanında saklar. Başka bir kullanıcı aynı sayfaya gitmek istediğinde, proxy sunucusunun internete çıkmasına gerek kalmadan sayfayı doğrudan veritabanından alıp iletmesini sağlar; bu da erişimi hızlandırır ve internete çıkış ihtiyacını azalttığı için bant genişliği tasarrufu sağlar.
3. **Soru:** Bir proxy sunucusunun yapamadığı ve bir VPN'in yapabildiği temel güvenlik fonksiyonu nedir?
   * **Cevap:** Proxy sunucuları internette sörf yaparken verileri şifreleyemez (**encrypt data**). Bir VPN ise IP adresini gizlemenin yanı sıra bilgisayar ile internet arasında aktarılan verileri şifreler ve özel güvenli bir tünel sağlar.
4. **Soru:** Şirketler neden proxy sunucularında etkinlik kaydı (activity logging) tutarlar?
   * **Cevap:** Çalışanların internette hangi web sitelerini ziyaret ettiğini ve bu sitelerde ne kadar süre kaldıklarını takip etmek ve istenmeyen web sitelerini engellemek amacıyla yapılandırmak için kullanırlar.

## 🚀 Sonraki Adımlar ve Tavsiyeler
*   Proxy sunucularının (Forward Proxy vs. Reverse Proxy gibi) farklı türlerini ve kullanım amaçlarını araştırabilirsiniz.
*   Şifrelenmemiş ağ trafiğinin (HTTP vs. HTTPS) güvenlik risklerini inceleyebilirsiniz.
*   VPN protokollerinin çalışma mekanizmaları ve tünelleme (tunneling) teknolojileri üzerine ek okumalar yapabilirsiniz.
