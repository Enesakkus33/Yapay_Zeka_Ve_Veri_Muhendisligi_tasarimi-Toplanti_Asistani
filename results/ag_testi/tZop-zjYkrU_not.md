# Telnet vs SSH Explained

## 🎯 Genel Özet
Bu video, uzak sunuculara erişmek ve ağ cihazlarını yönetmek için kullanılan bir terminal emülasyon programı olan **Telnet** ile onun güvenli alternatifi olan **SSH (Secure Shell)** protokollerini incelemektedir. Telnet'in çalışma mantığı, özellikleri ve güvenlik açıkları ele alınırken, verileri şifreleyerek koruyan SSH protokolünün avantajları açıklanmaktadır. Ayrıca bilgisayar üzerinden Telnet kullanarak yapılabilecek eğlenceli ve pratik örnekler gösterilmektedir.

## 🗂️ İşlenen Ana Başlıklar
1. Telnet Nedir ve Ne İçin Kullanılır?
2. Telnet'in Temel Özellikleri
3. Telnet'in Tarihçesi ve Güvenlik Sorunları
4. SSH (Secure Shell) Nedir?
5. Pratik Telnet Örnekleri

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. Telnet Nedir ve Ne İçin Kullanılır?
**Telnet**, uzak sunuculara erişmek için kullanılan bir **terminal emülasyon programı (terminal emulation program)** ve basit bir **komut satırı aracı (command line tool)**. Bilgisayarınızda çalışarak bir sunucuya uzaktan komutlar göndermenizi ve sanki fiziksel olarak başında oturuyormuş gibi o sunucuyu yönetmenizi sağlar. 

Uzak bir sunucuya Telnet ile bağlandığınızda klavye aracılığıyla komutlar verilir. Bu komutlar sayesinde şu işlemler gerçekleştirilebilir:
* Program çalıştırma (`Run programs`)
* Klasör oluşturma (`Create folders`)
* Dosya silme (`Delete files`)
* Dosya oluşturma (`Create files`)
* Dosya transfer etme (`Transfer files`)
* Dizinlere göz atma (`Browse directories`)
* Servisleri başlatma veya durdurma (`Start/stop services`)

Sunucularla iletişimin yanı sıra **Telnet**, yönlendiriciler (*routers*) ve anahtarlar (*switches*) gibi diğer ağ cihazlarını yönetmek ve yapılandırmak için de kullanılır. Ek olarak, bir sunucuda portların açık veya kapalı olup olmadığını kontrol etmek amacıyla da kullanılabilir. Windows ve Mac OS işletim sistemlerinde kullanılabilmesine rağmen, büyük ölçüde Linux ve Unix sistemlerinde tercih edilir.

```
Microsoft Windows
C:\Users\Admin> telnet example.com 1234
Username: Admin
Password: *******
```

### 2. Telnet'in Temel Özellikleri
Telnet, teknik yapısı gereği şu özelliklere sahiptir:
* Bir komut satırı aracıdır (`Command line tool`).
* Grafik kullanıcı arayüzü yoktur (`No graphical user interface`).
* Sadece metin odaklı çok basit bir yardımcı programdır. Çalışmak için bilgisayara bile ihtiyaç duymaz; basit bir **uç birim (dumb terminal)** ile kullanılabilir.
* Tüm komutlar klavye kullanılarak gönderilir (`All commands are sent by keyboard`).
* Grafik yerine yalnızca komut gönderdiği için oldukça hızlıdır (`It's fast`).

### 3. Telnet'in Tarihçesi ve Güvenlik Sorunları
* **Telnet**, **Teletype Network** kelimelerinin baş harflerinden türetilmiştir ve 1969 yılında geliştirilmiştir.
* İnternetin icadından önce geliştirildiği için güvenlik o dönemde bir sorun teşkil etmiyordu.
* Tüm komutlar açık metin (*clear text*) olarak gönderilir, yani **şifreleme (encryption)** yoktur.
* Günümüzde internet üzerinden bir sunucuyla iletişim kurmak için Telnet kullanılırsa, bir saldırgan kolayca dinleme (*eavesdropping*) yaparak kullanıcı adı ve şifre gibi hassas verileri ele geçirebilir.
* Şifreleme eksikliği nedeniyle Telnet eskimiş (*outdated*) bir protokoldür ve halka açık internet üzerinden kullanılmamalıdır.
* Buna rağmen bazı kişiler günümüzde hâlâ yerel ağlarda (*local area network*) veya modern protokolleri (SSH gibi) desteklemeyen eski ekipmanlarla çalışırken Telnet kullanmak zorunda kalabilmektedir.

```
Microsoft Windows
C:\Users\Admin> telnet 192.168.0.15 25
```

### 4. SSH (Secure Shell) Nedir?
**SSH (Secure Shell)**, Telnet'e kıyasla çok daha iyi bir alternatiftir. Ağ üzerinden aktarılırken verilerin saldırıya uğramasını veya çalınmasını engeller. 
* Giriş bilgileri veya şifreler gibi hassas veriler gönderilirken bir hacker bunları dinleyebilir; **SSH** bu verileri aktarım sırasında şifreleyerek olası tehditlere karşı korur.
* Şifrelemenin yanı sıra, **şifre ve açık anahtar kimlik doğrulaması (password and public key authentication)** sağlar.
* SSH, Telnet'in yaptığı her şeyi yapar ancak güvenli bir protokoldür. Günümüzde Telnet yerine tercih edilen standart protokoldür.

### 5. Pratik Telnet Örnekleri
Windows işletim sisteminde Telnet istemcisini etkinleştirmek için sırasıyla *Programs and Features* menüsüne gidilir, *Turn Windows Features On or Off* seçeneğine tıklanır ve *Telnet Client* özelliği etkinleştirilir. Ardından yönetici olarak bir komut istemi (*command prompt*) açarak Telnet komutları çalıştırılabilir:

* **Star Wars Filmi:** Komut satırına `telnet towel.blinkenlights.nl` yazıp enter tuşuna basarak filmin tam **ASCII** versiyonu izlenebilir.
* **Satranç Oyunu:** `telnet freechess.org 5000` komutu kullanılarak Telnet üzerinden satranç oyunu oynanabilir.
* **Hava Durumu Tahmini:** Belirli bir şehrin hava tahminini öğrenmek için `telnet rainmaker.wunderground.com` yazılır, ardından bir şehir kodu girilir.

## ⚡ Anahtar Kavramlar Sözlüğü
* **Telnet (Teletype Network):** Uzak sunuculara ve ağ cihazlarına komut satırı üzerinden bağlanmayı sağlayan, şifrelemesiz ve eski bir terminal emülasyon protokolü.
* **SSH / Secure Shell (Secure Shell):** Telnet'in güvenli alternatifi olan; veri transferini şifreleyen, parola ve açık anahtar kimlik doğrulaması sunan ağ protokolü.
* **Dumb Terminal (Dumb terminal):** Grafik işlem yeteneği olmayan, yalnızca metin tabanlı girdi/çıktı sağlayan basit uç birim.
* **Clear Text (Açık metin):** Herhangi bir şifreleme işlemine tabi tutulmamış, düz metin halindeki veri.
* **Encryption (Şifreleme):** Verilerin yetkisiz kişilerden korunması için okunamaz bir forma dönüştürülmesi süreci.
* **Authentication (Kimlik doğrulaması):** Kullanıcının veya sistemin kimliğinin doğrulanması (SSH'ta parola ve açık anahtar ile yapılır).

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Telnet nedir ve temel kullanım alanları nelerdir?
   * **Cevap:** Telnet, uzak sunuculara erişmek ve ağ cihazlarını yönetmek için kullanılan bir terminal emülasyon programıdır. Sunucu üzerinde komut çalıştırma, klasör oluşturma, dosya silme/transfer etme, dizinlere göz atma, servisleri başlatıp durdurma ve portların açık olup olmadığını kontrol etme gibi amaçlarla kullanılır.
2. **Soru:** Telnet neden günümüz internet ağları için güvenli değildir?
   * **Cevap:** 1969 yılında internetin ilk dönemlerinde geliştirildiği için güvenlik önceliği bulunmamaktadır. Tüm komutlar ve veriler (kullanıcı adı, parola vb.) açık metin (*clear text*) olarak, yani şifrelenmeden gönderildiği için dinlenebilir ve hassas bilgiler çalınabilir.
3. **Soru:** SSH protokolü Telnet'e göre hangi ek güvenlik avantajlarını sunar?
   * **Cevap:** SSH, veri transferi sırasında verileri şifreleyerek olası saldırı ve veri hırsızlıklarını önler. Ayrıca şifreleme yanında parola ve açık anahtar kimlik doğrulaması (*password and public key authentication*) desteği sağlar.
4. **Soru:** Hangi durumlarda günümüzde hâlâ Telnet kullanılabilmektedir?
   * **Cevap:** Genellikle halka açık internet üzerinde değil, yerel ağlarda (*local area network*) veya modern protokolleri (SSH gibi) desteklemeyen eski tip ekipmanlarla çalışılırken kullanılabilmektedir.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Windows işletim sisteminizde Telnet istemcisini etkinleştirerek videoda bahsedilen eğlenceli örnekleri (`towel.blinkenlights.nl`, `freechess.org 5000`, `rainmaker.wunderground.com`) kendi bilgisayarınızda test edebilirsiniz.
* Güvenli uzaktan yönetim standartlarını tam kavrayabilmek için SSH protokolünün çalışma mantığını, özellikle açık anahtar kimlik doğrulaması (*public key authentication*) mekanizmasını ayrıca araştırabilirsiniz.
