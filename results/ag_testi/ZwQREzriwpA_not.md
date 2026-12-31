# MAC Flooding Attack Explained

## 🎯 Genel Özet
Bu video, bilgisayar ağlarında gerçekleştirilen MAC Adresi Taşkını (**MAC Flooding**) saldırısının amacını, çalışma mekanizmasını ve bu saldırıya karşı alınabilecek güvenlik önlemlerini açıklamaktadır. Temel ağ bileşenleri olan anahtarların (**switch**) ve dağıtıcıların (**hub**) işleyiş mantığı ele alınarak, saldırının anahtarı nasıl savunmasız hale getirdiği detaylandırılmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. MAC Adresi Nedir?
2. Anahtar (**Switch**) Nasıl Çalışır?
3. Dağıtıcı (**Hub**) ve Anahtar Arasındaki Farklar
4. MAC Taşkını (**MAC Flooding**) Saldırısı Nasıl Gerçekleşir?
5. MAC Taşkınına Karşı Korunma Yöntemleri

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. MAC Adresi Nedir?
* **MAC adresi (Media Access Control Address)**, her ağ cihazının ağ üzerinde benzersiz bir şekilde tanımlanmasını sağlayan bir kimliktir. 
* Dünyada hiçbir cihazın MAC adresi diğeriyle aynı değildir.
* **6 baytlık** bir **onaltılık (hexadecimal)** sayıdır ve üreticisi tarafından her **ağ arabirim kartına (network interface card - NIC)** kalıcı olarak işlenmiştir (burned into).

### 2. Anahtar (**Switch**) Nasıl Çalışır?
* Bir cihaz ağa katılmak istediğinde bir anahtara bağlanır. Anahtar, ağdaki tüm cihazları birbirine bağlayan bir ağ cihazıdır.
* Anahtarlar akıllı cihazlar olarak kabul edilir çünkü kendilerine bağlı cihazların MAC adreslerini öğrenebilir ve bu adresleri tablosunda saklayabilirler.
* Anahtara veri gönderildiğinde, bu veri yalnızca amaçlanan hedef porta yönlendirilir. 
* Örneğin, bilgisayarlar arası iletişimde çerçeve (**frame**) anahtara ulaşır, anahtar MAC adresleri ve eşleşen portlar tablosuna bakarak çerçeveyi ilgili porta teslim eder.
* *Ekran İçeriği Örneği (Tablo):*
  * `PORT 2 | DEVICE DETECTED | MAC ADDRESS 00-04-5A-63-A1-66`
  * `PORT 3 | DEVICE DETECTED | MAC ADDRESS 90-02-7B-C2-C0-67`
  * `PORT 10 | DEVICE DETECTED | MAC ADDRESS 32-07-9A-92-A2-00`
  * `PORT 11 | DEVICE DETECTED | MAC ADDRESS 72-00-FA-63-A9-52`

### 3. Dağıtıcı (**Hub**) ve Anahtar Arasındaki Farklar
* Anahtarlardan önce ağlarda **dağıtıcılar (hub)** kullanılırdı.
* Hublar anahtarlara benzer ancak akıllı değildirler; çünkü bir tablo kullanmazlar ve MAC adreslerini saklamazlar. Hangi portta hangi cihazın bağlı olduğu hakkında hiçbir fikirleri yoktur.
* Bir hub'ın portuna çerçeve geldiğinde, hangi porta göndereceğini bilmediği için çerçeveyi **her porta iletir (forward)**.
* Bu durum ağda gereksiz trafiğe ve güvenlik endişelerine yol açar. Bu nedenle hub'lar artık kullanılmamakta veya üretilmemektedir.

### 4. MAC Taşkını (**MAC Flooding**) Saldırısı Nasıl Gerçekleşir?
* Bir hacker ağdaki hassas verileri ifşa etmek istiyorsa MAC taşkını saldırısını kullanabilir.
* Hacker ağa katılır ve anahtarı aşırı yüklemek amacıyla sahte MAC adreslerine sahip sahte veri akışıyla bir taşkın başlatır.
* Anahtar bu girdileri aldığında, hafızası trafik taşkınını işleyemediği için tablosu aşırı yüklenir.
* Bunun sonucunda anahtar **Açık Kalma Modu'na (Fail Open Mode)** geçer. Açık Kalma Modu, temelde anahtarın bir hub'a dönüşmesi ve trafiği her porta iletmeye başlaması demektir.
* Bu moddayken anahtar, hacker'ın ağ verilerini yakalamak ve hassas bilgileri çalmak için **paket yakalayıcı (packet sniffer)** gibi bir program kullanmasına kapı aralar.
* MAC taşkını, daha gelişmiş saldırıların gerçekleşmesine kapı açtığı için genellikle bir hacker'ın kullandığı ilk adımlardan biridir.

### 5. MAC Taşkınına Karşı Korunma Yöntemleri
* MAC taşkını saldırısını önlemek için yapılabilecek şeyler vardır:
  * **Port Güvenliği (Port Security):** Anahtarın tablosuna eklenebilecek yeni MAC adresi miktarını sınırlandırarak anahtarın meşru MAC adreslerini depolamasını ve sahte olanları reddetmesini sağlar.
  * **MAC Adresi Filtreleme (MAC Address Filtering):** Anahtarı yalnızca meşru MAC adreslerinden gelen verileri kabul edecek şekilde yapılandırır.

## ⚡ Anahtar Kavramlar Sözlüğü
* **MAC adresi (Media Access Control Address):** Ağ cihazlarının ağ üzerinde benzersiz kimliklendirilmesi için kullanılan 6 baytlık onaltılık tanımlayıcı.
* **Ağ arabirim kartı (network interface card - NIC):** Bilgisayarların bir bilgisayar ağında iletişim kurmasını sağlayan devre kartı.
* **Anahtar (Switch):** Ağ cihazlarını birbirine bağlayan ve MAC adreslerini öğrenerek veriyi sadece hedefe yönlendiren akıllı ağ cihazı.
* **Dağıtıcı (Hub):** Tablo kullanmayan, gelen veriyi tüm portlara yayınlayan eski tip ağ cihazı.
* **Çerçeve (Frame):** Veri bağlantı katmanında iletilen veri birimi.
* **MAC Taşkını (MAC Flooding):** Bir anahtarın tablosunu sahte MAC adresleriyle doldurarak aşırı yükleme ve hub gibi çalışmasını sağlama saldırısı.
* **Açık Kalma Modu (Fail Open Mode):** Anahtarın hafızası dolduğunda trafiği tüm portlara yönlendiren hub benzeri çalışma moduna geçmesi.
* **Paket yakalayıcı (Packet sniffer):** Ağ trafiğini izlemek ve veri paketlerini yakalamak için kullanılan program.
* **Port Güvenliği (Port Security):** Anahtar tablosuna eklenebilecek yeni MAC adresi sayısını sınırlayan güvenlik önlemi.
* **MAC Adresi Filtreleme (MAC Address Filtering):** Anahtarın yalnızca meşru MAC adreslerinden veri kabul etmesini sağlayan yapılandırma.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Bir MAC adresi teknik olarak kaç bayttır ve hangi sayı sistemini kullanır?
   * **Cevap:** 6 bayt uzunluğundadır ve onaltılık (hexadecimal) bir sayı sistemini kullanır.
2. **Soru:** Anahtarlar (switch) ile dağıtıcılar (hub) arasındaki temel fark nedir?
   * **Cevap:** Anahtarlar akıllıdır; MAC adreslerini bir tabloda saklar ve veriyi yalnızca hedef porta yönlendirir. Hub'lar ise tablosuz çalışır, MAC adresi saklamaz ve gelen veriyi her porta (yayın yaparak) iletir.
3. **Soru:** MAC taşkını (MAC flooding) saldırısı başarılı olduğunda anahtar hangi moda geçer ve bu modun sonucu nedir?
   * **Cevap:** **Açık Kalma Modu'na (Fail Open Mode)** geçer. Bu modda anahtar bir hub gibi davranmaya başlar, tüm trafiği her porta iletir ve saldırganın paket yakalayıcı kullanarak hassas verileri çalmasına olanak tanır.
4. **Soru:** MAC taşkını saldırılarını önlemek için hangi iki yöntem kullanılabilir?
   * **Cevap:** **Port Güvenliği (Port Security)** ve **MAC Adresi Filtreleme (MAC Address Filtering)** yöntemleri kullanılabilir.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* OSI modelinin 2. katman (Veri Bağı Katmanı) protokolleri ve anahtarlama (switching) mantığı üzerine okumalar yapabilirsiniz.
* Ağ güvenliği laboratuvarlarında port güvenliği (port security) yapılandırmalarını pratik yaparak inceleyebilirsiniz.
* ARP zehirlemesi (ARP poisoning) ve diğer katman 2 saldırı türlerini araştırarak MAC taşkınının ağ güvenliğindeki yerini daha geniş bir perspektiften değerlendirebilirsiniz.
