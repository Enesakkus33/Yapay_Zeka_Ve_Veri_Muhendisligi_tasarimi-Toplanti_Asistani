# Hub, Switch, & Router Explained - What's the difference?

## 🎯 Genel Özet
Bu video, ağ iletişiminde temel rol oynayan **hub**, **switch** ve **router** cihazları arasındaki farkları açıklamaktadır. Her üç cihazın da ağ cihazlarını birbirine bağlamaya benzediğini ancak verileri ele alma ve yönlendirme biçimlerinin farklı olduğunu ele alır.

## 🗂️ İşlenen Ana Başlıklar
1. Hub Nedir?
2. Switch Nedir?
3. Hub ve Switch Karşılaştırması ve Kullanım Alanları
4. Router Nedir?
5. Router Çalışma Mantığı ve Ağlararası İletişim

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. Hub Nedir?
* **Hub**, tüm ağ cihazlarını dahili bir ağ üzerinde birbirine bağlamak amacıyla kullanılan bir cihazdır.
* Birden fazla porta sahip olup ağ cihazlarından Ethernet bağlantılarını kabul eder.
* **Akıllı olmayan (not to be intelligent)** bir cihaz olarak kabul edilir çünkü veri filtrelemez veya verinin nereye gitmesi gerektiğine dair bir zekaya sahip değildir. Bildiği tek şey, bir cihazın portlarından birine bağlı olup olmadığıdır.

```text
HUB TABLE
PORT: 1, 2, 3, 4
DEVICE: DETECTED, DETECTED, DETECTED, DETECTED
```

* Bir veri paketi portlardan birine ulaştığında, paket diğer tüm portlara kopyalanır (rebroadcast). Ağ üzerindeki tüm cihazlar bu veri paketini görür.
* Örnek: Bir bilgisayar başka bir bilgisayarla iletişim kurmak istediğinde bile, hedef olmayan diğer tüm bilgisayarlar da veriyi alır. Bu durum **güvenlik endişeleri** yaratır, gereksiz trafik oluşturur ve **bant genişliğini (bandwidth)** boşa harcar.

### 2. Switch Nedir?
* **Switch**, hub'a çok benzer; birden fazla porta sahip olup ağ cihazlarından Ethernet bağlantılarını kabul eder.
* Hub'ın aksine **switch akıllıdır**. Kendisine bağlı cihazların fiziksel adreslerini öğrenebilir.
* Bu fiziksel adresleri, yani **MAC adreslerini (MAC addresses)** tablosunda depolar.

```text
SWITCH TABLE
PORT: 1, 2, 3, 4
DEVICE: DETECTED, DETECTED, DETECTED, DETECTED
MAC ADDRESS: 00-04-5A-63-A1-66, 90-02-7B-C2-C0-67, 32-07-9A-92-A2-00, 72-00-FA-63-A9-66
```

* Bir veri paketi switch'e gönderildiğinde, hub gibi her porta yeniden yayınlamak yerine yalnızca hedef porta yönlendirilir.
* Örnek: Bir bilgisayar başka bir bilgisayarla iletişim kurmak istediğinde, veri paketi switch'e varır; switch MAC adresleri ve eşleşen portlar tablosuna bakar, veriyi doğru porta teslim eder ve veri paketi yalnızca ilgili bilgisayara gider.
* Sonuç olarak switch'ler, ağdaki gereksiz trafiği azalttığı için hub'lara göre çok daha fazla tercih edilir.

### 3. Hub ve Switch Karşılaştırması ve Kullanım Alanları
* **Özetle:** Hub yalnızca bir cihazın kendisine fiziksel olarak bağlı olduğunu algılar. Switch ise bu cihazların MAC adreslerinin kaydını tuttuğu için belirli cihazları algılayabilir.
* Hub'lar ve switch'ler, ev ağı veya işletme gibi **yerel alan ağı (local area network)** içinde veri alışverişi yapmak için kullanılır.
* Kendi ağlarının dışına (örneğin internete) veri alışverişi yapmak için kullanılmazlar. Çünkü bir veriyi başka bir ağa yönlendirmek için cihazların **IP adreslerini** okuyabilmesi gerekir; hub ve switch'ler IP adreslerini okumaz.

### 4. Router Nedir?
* **Router**, adının gereğini yerine getirir; verileri bir ağdan diğerine **IP adreslerine (IP address)** göre yönlendiren veya ileten bir cihazdır.
* Router bir veri paketi aldığında, verinin IP adresini inceler ve paketin kendi ağı için mi yoksa başka bir ağ için mi olduğunu belirler.
* Eğer paket kendi ağı içinse onu kabul eder; kendi ağı için değilse başka bir ağa gönderir. Bu nedenle router, esasen bir **ağın geçidi (gateway)** niteliğindedir.
* Örnek: Kırmızı renkli ekranlarla belirtilen özel bir ağ ve onun router'ı düşünülsün. İnternetten farklı renklerle (farklı IP adreslerini temsil eden sarı, mavi, yeşil vb.) veri paketleri gelir. Router yalnızca bu ağ için amaçlanan kırmızı veri paketlerini kabul eder; IP adresleri bu ağ için olmadığı için diğer tüm veri paketlerini reddeder.

### 5. Router Çalışma Mantığı ve Ağlararası İletişim
* Genişletilmiş görünümde, her biri kendi router'ına, hub veya switch'lerine ve bilgisayarlarına sahip farklı renklerle belirtilmiş ağlar bulunur.
* Her ağ başlangıçta kendi içinde bilgi alışverişi yapar; verileri internete çıkmaz.
* Farklı ağlar arasında veri alışverişi gerektiğinde (örneğin kırmızı ağdaki bir bilgisayar mavi ağdaki bir bilgisayarla iletişim kurmak istediğinde):
  1. Veri paketi kendi ağından ayrılıp internete çıkmak zorundadır.
  2. Bilgisayar veriyi gönderir ve veri ağın router'ına ulaşır.
   3. Router verinin IP adresine bakar, veriyi internet üzerinden sonraki router'a iletir; oradan mavi ağın router'ına ve nihayetinde hedef bilgisayara ulaşır.
* **Sonuç olarak:** Hub'lar ve switch'ler ağlar **oluşturmak**, router'lar ise ağları **birbirine bağlamak** için kullanılır.

## ⚡ Anahtar Kavramlar Sözlüğü
* **Hub**: Ağ cihazlarını dahili bir ağda birleştiren, gelen veriyi filtrelemeden tüm portlara kopyalayan akıllı olmayan cihaz.
* **Switch**: Kendisine bağlı cihazların fiziksel MAC adreslerini öğrenen ve veriyi yalnızca hedef porta yönlendiren akıllı ağ cihazı.
* **MAC Adresi (MAC address)**: Switch'lerin tablolarında depoladığı, cihazların fiziksel adresleri.
* **Yerel Alan Ağı (local area network)**: Ev veya iş yerlerinde veri alışverişi yapılan yerel ağ.
* **IP Adresi (IP address)**: Ağdaki cihazları ve ağları tanımlayan, router'ların veri yönlendirmede kullandığı adres türü.
* **Router**: Verileri bir ağdan diğerine IP adreslerine göre yönlendiren veya ileten ağ geçidi cihazı.
* **Bant Genişliği (bandwidth)**: Ağın taşıyabileceği veri kapasitesi/trafik.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Hub ve switch arasındaki temel çalışma farkı nedir?
   * **Cevap:** Hub, gelen veriyi filtrelemeden tüm portlarına kopyalar (rebroadcast). Switch ise akıllıdır, MAC adreslerini bir tabloda depolar ve gelen veriyi yalnızca hedef porta yönlendirir.
2. **Soru:** Hub ve switch'ler neden internet gibi kendi ağlarının dışındaki ağlarla veri alışverişi yapmak için doğrudan kullanılamaz?
   * **Cevap:** Çünkü hub ve switch'ler IP adreslerini okuyamazlar; ağlar arası yönlendirme için IP adreslerini okuyabilen bir cihaza (router) ihtiyaç vardır.
3. **Soru:** Bir router, kendi ağına gelen dış verileri nasıl işler?
   * **Cevap:** Gelen verinin IP adresini inceler. Eğer paket kendi ağı için anlam ifade ediyorsa kabul eder; başka bir ağ içinse reddeder veya diğer ağa iletir.
4. **Soru:** Hub kullanımının ağ üzerinde yarattığı başlıca olumsuzluklar nelerdir?
   * **Cevap:** Güvenlik endişeleri yaratır ve hedef dışı cihazların da veriyi alması sebebiyle ağda gereksiz trafik oluşturarak bant genişliğini boşa harcar.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* OSI modeli katmanlarını (özellikle Katman 1, 2 ve 3) inceleyerek hub, switch ve router'ların hangi katmanlarda çalıştığını araştırabilirsiniz.
* MAC tablosunun (MAC address table / ARP tablosu) switch tarafından dinamik olarak nasıl doldurulduğunu inceleyebilirsiniz.
