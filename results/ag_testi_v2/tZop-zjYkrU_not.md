# Telnet vs SSH Explained

## 🎯 Genel Özet
Bu ders notu, uzak sunuculara ve ağ cihazlarına erişmek için kullanılan **Telnet** ve onun güvenli alternatifi olan **SSH (Secure Shell)** protokollerinin temel özelliklerini, çalışma mantıklarını ve güvenlik farklarını ele almaktadır. Transkriptte **Telnet**'in tanımı, kullanım alanları, güvenlik açıkları ve Windows üzerinde çalıştırılmasına dair pratik örnekler detaylandırılmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. Telnet Nedir? (Tanımı ve Kullanım Alanları)
2. Telnet'in Teknik Özellikleri ve Tarihçesi
3. Telnet Güvenlik Açıkları ve Sınırlamaları
4. SSH (Secure Shell) ile Güvenli Alternatif
5. Telnet Kullanım Örnekleri ve Uygulamalar

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. Telnet Nedir? (Tanımı ve Kullanım Alanları)
**Telnet**, uzak sunuculara erişmek için kullanılan bir terminal emülasyon programıdır. Bilgisayarınızda çalışan basit bir komut satırı aracıdır ve sanki cihazın başındaymışsınız gibi uzak bir sunucuya komutlar gönderip onu yönetmenizi sağlar.

Bağlantı sağlandığında klavye yardımıyla sunucuya şu işlemler yaptırılabilir:
- Program çalıştırma
- Klasör oluşturma
- Dosya silme
- Dosya oluşturma
- Dosya transfer etme
- Dizinlere göz atma
- Servisleri başlatma veya durdurma

Sunucularla iletişimin yanı sıra **Telnet**, yönlendirici (router) ve anahtar (switch) gibi diğer ağ cihazlarını yönetmek ve yapılandırmak için de kullanılır. Ayrıca bir sunucuda portların açık ya da kapalı olduğunu kontrol etmek amacıyla da kullanılabilir.

Ekran içeriğinde belirtilen örnek komut satırı kullanımı şu şekildedir:
```text
Microsoft Windows
C:\Users\Admin> telnet example.com 1234
Username: Admin
Password: *******
```

### 2. Telnet'in Teknik Özellikleri ve Tarihçesi
**Telnet**, **Teletype Network** kelimelerinin kısaltmasıdır ve 1969 yılında geliştirilmiştir. 
- Grafik kullanıcı arayüzü yoktur; yalnızca basit, metin odaklı bir yardımcı programdır.
- Çalışmak için gelişmiş bir bilgisayara bile ihtiyaç duymaz; basit bir dilsiz terminal (dumb terminal) ile kullanılabilir.
- Tüm komutlar klavye aracılığıyla gönderilir.
- Sadece komutları ve metni ilettiği, grafikleri iletmediği için oldukça hızlıdır.
- Windows ve Mac OS işletim sistemlerinde kullanılabilmesine rağmen, büyük ölçüde Linux ve Unix sistemlerinde tercih edilir.

### 3. Telnet Güvenlik Açıkları ve Sınırlamaları
İnternetin icadından önce geliştirildiği için **Telnet** tasarım aşamasında güvenliği öncelememiştir:
- Tüm komutlar ve veriler **clear text (açık metin)** olarak gönderilir, yani şifreleme (**encryption**) yoktur.
- Günümüzde halka açık internet üzerinden kullanılırsa, bir saldırgan kolayca verileri dinleyebilir (eavesdrop) ve kullanıcı adı ile şifre gibi hassas bilgileri ele geçirebilir.
- Bu güvenlik eksikliği nedeniyle **Telnet** eskimiş (outdated) bir protokoldür ve halka açık internet üzerinde kesinlikle kullanılmamalıdır.
- Bazı kullanıcılar hala bunu yerel alan ağlarında (LAN) veya modern protokolleri (SSH gibi) desteklemeyen eski ekipmanlarla çalışırken kullanmak zorunda kalabilmektedir.

### 4. SSH (Secure Shell) ile Güvenli Alternatif
**SSH (Secure Shell)**, **Telnet**'e kıyasla çok daha iyi ve güvenli bir alternatiftir:
- Ağ üzerinden aktarılırken verilerin saldırıya uğramasını veya çalınmasını önler.
- Aktarım sırasında verileri şifreleyerek olası tehditlere karşı koruma sağlar.
- Şifrelemenin yanı sıra şifre (password) ve açık anahtar kimlik doğrulaması (**public key authentication**) sunar.
- **Telnet**'in yaptığı her şeyi yapar ancak bunu güvenli bir protokol olarak gerçekleştirir. Günümüzde **Telnet** yerine tercih edilen standart budur.

### 5. Telnet Kullanım Örnekleri ve Uygulamalar
Windows işletim sisteminde **Telnet** istemcisini kullanabilmek için öncelikle Windows Özelliklerini Aç veya Kapat (Turn Windows Features On or Off) bölümünden **Telnet Client** özelliğinin etkinleştirilmesi gerekir. Ardından komut istemi (command prompt) yönetici olarak açılıp çeşitli komutlar çalıştırılabilir:

- **Star Wars Filmi İzleme:** Tam ASCII versiyonunda bir Star Wars filmi izlemek için komut satırına şu komut yazılır ve enter tuşuna basılır:
  ```text
  telnet towel.blinkenlights.nl
  ```
- **Satranç Oynamak:** Telnet üzerinden satranç oynamak için şu komut ve port numarası kullanılır:
  ```text
  telnet freechess.org 5000
  ```
- **Hava Durumu Tahmini:** Belirli bir şehrin hava durumu tahminini öğrenmek için şu komut kullanılır:
  ```text
  telnet rainmaker.wonderground.com
  ```
  *(Ekran içeriğinde Miami, FL için gelen hava durumu tahmin raporu ve menü seçenekleri [Return to continue, M to return to menu, X to exit] görüntülenmiştir.)*

## ⚡ Anahtar Kavramlar Sözlüğü
- **Telnet (Teletype Network):** Uzak sunuculara ve ağ cihazlarına metin tabanlı komutlarla erişmeyi sağlayan terminal emülasyon programı.
- **SSH (Secure Shell):** Verileri şifreleyerek ve kimlik doğrulama mekanizmaları sunarak güvenli uzak bağlantı sağlayan ağ protokolü.
- **Encryption (Şifreleme):** Verilerin yetkisiz kişilerden korunması için okunamaz bir forma dönüştürülmesi süreci.
- **Clear Text (Açık Metin):** Şifrelenmemiş, düz metin halinde iletilen veriler.
- **Dumb Terminal (Dilsiz Terminal):** Kendi işlem gücü olmayan, sadece ana bilgisayara veri gönderip alan basit girdi/çıktı terminali.
- **Public Key Authentication (Açık Anahtar Kimlik Doğrulaması):** Güvenli sistemlerde erişim için kullanılan kriptografik doğrulama yöntemi.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Telnet protokolünün temel amacı nedir ve hangi işletim sistemlerinde daha yaygın kullanılır?
   - **Cevap:** Telnet, uzak sunuculara komut satırı üzerinden bağlanarak yönetim, dosya işlemleri ve ağ cihazı yapılandırması yapmayı sağlayan bir terminal emülasyon programıdır. Windows ve Mac OS üzerinde kullanılabilmesine rağmen büyük ölçüde Linux ve Unix sistemlerinde kullanılır.
2. **Soru:** Telnet neden halka açık internet üzerinde güvenlik açısından tehlikelidir?
   - **Cevap:** Çünkü Telnet, internetin olmadığı bir dönemde geliştirilmiştir ve tüm verileri (kullanıcı adı, şifre vb.) şifrelemeden, açık metin (clear text) olarak gönderir. Bu da ağdaki saldırganların verileri kolayca dinlemesine ve çalmasına yol açar.
3. **Soru:** SSH protokolü Telnet'e göre hangi ek güvenlik avantajlarını sunar?
   - **Cevap:** SSH, veri transferi sırasında şifreleme (encryption) uygulayarak verilerin çalınmasını önler. Ayrıca şifre ve açık anahtar kimlik doğrulaması (**public key authentication**) özellikleri sağlar.
4. **Soru:** Windows işletim sisteminde Telnet komutlarını kullanabilmek için ilk olarak ne yapılması gerekir?
   - **Cevap:** Programlar ve Özellikler (Programs and Features) bölümünden "Windows Özelliklerini Aç veya Kapat" kısmına girilerek **Telnet Client** özelliğinin etkinleştirilmesi gerekir.

## 🚀 Sonraki Adımlar ve Tavsiyeler
- Kendi yerel laboratuvar ortamınızda veya sanal makineler üzerinde bir Telnet istemcisi aktifleştirerek temel bağlantı testleri yapın.
- Günümüz endüstri standartlarında Telnet'in neden tamamen terk edilip SSH protokolünün zorunlu tutulduğunu, paket analizi araçlarıyla (örneğin Wireshark kullanarak açık metin vs. şifreli veri farkını gözlemleyerek) inceleyin.
