# ARP Spoofing | Poisoning Explained

## 🎯 Genel Özet
Bu videoda **ARP spoofing** (ARP zehirlenmesi) kavramının temelleri ele alınmaktadır. İlk olarak **ARP** protokolünün ne olduğu ve IP adreslerini **MAC** adreslerine nasıl çözdüğü açıklanmakta, ardından bir saldırganın bu mekanizmayı manipüle ederek verileri nasıl araya girip çalabileceği detaylandırılmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. ARP (Address Resolution Protocol) Nedir?
2. ARP İletişim Süreci ve ARP Önbelleği (ARP Cache)
3. ARP Spoofing ve Man-in-the-Middle (Ortadaki Adam) Saldırıları

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. ARP (Address Resolution Protocol) Nedir?
* **ARP** (**Address Resolution Protocol**), IP adreslerini **MAC adresine (MAC address)** çözmek için kullanılan bir protokoldür.
* **MAC address**, bir cihazın fiziksel adresidir ve her ağ arayüz kartına (network interface card) atanmış küresel olarak benzersiz bir numaradır.
* Ağ üzerindeki bir cihaz başka bir cihazla iletişim kurmak istediğinde, cihazların birbiriyle iletişim kurmasının nihai yolu olduğu için hedef cihazın **MAC address** değerine ihtiyaç duyar.
* *Ekran İçeriği Bilgisi:* ADDRESS RESOLUTION PROTOCOL: ARP, IP adreslerini MAC adreslerine çözmek için kullanılır. **MAC address**, bir cihazın fiziksel adresidir.

### 2. ARP İletişim Süreci ve ARP Önbelleği (ARP Cache)
* Örneğin, bir bilgisayar bir yönlendiriciyle (router) iletişim kurmak istediğinde, bilgisayar öncelikle yönlendiricinin **MAC address** değerine ihtiyaç duyar.
* Bilgisayar, yönlendiricinin IP adresini kullanarak ağa bir yayın (**broadcast**) gönderir ve yönlendiricinin **MAC address** değerini ister.
* Yönlendirici geri yanıt vererek bilgisayara o IP adresinin kendisine ait olduğunu bildirir ve kendi **MAC address** değeriyle yanıt gönderir.
* Bilgisayar **MAC address** değerini aldıktan sonra yönlendirici ile iletişim kurabilir.
* Bilgisayar **MAC address** değerini aldığında, yönlendiricinin IP adresini ve karşılık gelen **MAC address** değerini **ARP cache** adı verilen tablosunda saklar.
* Böylece bilgisayar yönlendiriciyle ne zaman konuşmak isterse, **ARP cache** içinde depolandığı için **MAC address** değerini zaten bilir.
* *Ekran İçeriği Bilgisi:* ARP CACHE tablosunda `192.168.0.1` IP adresi ile `00-04-5A-63-A1-66` **MAC address** eşleşmesi yer alır.

### 3. ARP Spoofing ve Man-in-the-Middle (Ortadaki Adam) Saldırıları
* Bir hacker bu ağdaki bilgisayar ile yönlendirici arasında iletilen verileri ele geçirmek isterse, **ARP spoofing** yapabilir.
* **Spoofing**, bir şeyin sahte olması anlamına gelir; bir cihazın verileri ele geçirmek ve çalmak amacıyla başka bir cihazı taklit etmesidir (impersonate).
* Süreç şu şekilde gerçekleşir: Bir hacker ve bilgisayarı ağa katılır, ardından hacker'ın bilgisayarı ağa bir yanıt göndererek bilgisayara yönlendiricinin IP adresi olan `192.168.0.1` adresine sahip cihazın farklı bir **MAC address** değerine sahip olduğunu bildirir. Böylece hacker yönlendiricinin IP adresini **spoofing** (taklit/sahtecilik) yapmaktadır.
* Bilgisayar yanıtı alır ve güncellenmiş **MAC address** değerini yönlendiricinin **MAC address** değeri zannederek **ARP cache** içine kaydeder. Ancak gerçekte bu, hacker'ın bilgisayarının **MAC address** değeridir.
* Sonuç olarak bilgisayar yönlendiriciyle ne zaman iletişim kurmak istese, aslında önce hacker'ın bilgisayarıyla iletişim kurar ve ardından hacker'ın bilgisayarı verileri yönlendiriciye iletir.
* Hacker her iki cihazın arasında oturur ve artık bilgisayar ile yönlendirici arasındaki tüm iletişimi görebilir.
* Bu durum **ARP spoofing** olarak bilinir. Hacker bu iki cihazın yolunun üzerinde yer aldığı için bu saldırı aynı zamanda **on-path attack** (yol üstü saldırısı) veya **man-in-the-middle attack** (ortadaki adam saldırısı) olarak da adlandırılır.
* *Ekran İçeriği Bilgisi:* ARP CACHE tablosunda ilk kayıt (`192.168.0.1` - `00-04-5A-63-A1-66`) üstü çizili olarak gösterilir ve güncellenen kayıt (`192.168.0.1` - `20-12-C3-54-B3-13`) tabloya eklenir.

## ⚡ Anahtar Kavramlar Sözlüğü
* **ARP (Address Resolution Protocol):** IP adreslerini fiziksel **MAC address** değerlerine çeviren protokol.
* **MAC address (Fiziksel Adres):** Her ağ arayüz kartına atanmış, küresel olarak benzersiz fiziksel adres.
* **Broadcast:** Ağ üzerindeki tüm cihazlara aynı anda gönderilen yayın mesajı.
* **ARP Cache:** Cihazların IP adresleri ile bunlara karşılık gelen **MAC address** değerlerini eşleştirip sakladığı önbellek tablosu.
* **Spoofing:** Bir cihazın, veri çalmak veya ele geçirmek amacıyla başka bir cihazı taklit etmesi.
* **Man-in-the-Middle Attack (On-path Attack):** İki cihaz arasındaki iletişimi gizlice dinleyen veya değiştiren saldırı türü.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** ARP protokolünün temel işlevi nedir?
   * **Cevap:** IP adreslerini cihazların fiziksel adresleri olan **MAC address** değerlerine çözmektir.
2. **Soru:** Bilgisayar, hedef cihazın **MAC address** değerini öğrendikten sonra bu bilgiyi nerede saklar?
   * **Cevap:** **ARP cache** adı verilen önbellek tablosunda saklar.
3. **Soru:** "Spoofing" terimi ağ güvenliği bağlamında ne anlama gelir?
   * **Cevap:** Bir cihazın verileri ele geçirmek ve çalmak amacıyla başka bir cihazı taklit etmesi anlamına gelir.
4. **Soru:** ARP spoofing gerçekleştiren bir saldırgan ağ üzerinde hangi pozisyonda bulunur ve bu saldırının alternatif adı nedir?
   * **Cevap:** İki cihazın (örneğin bilgisayar ve yönlendirici) iletişim yolu arasında oturur. Bu saldırı aynı zamanda **on-path attack** veya **man-in-the-middle attack** olarak adlandırılır.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* ARP protokolünün paket yapısını ve istek/yanıt (request/reply) mesajlarının detaylarını inceleyebilirsiniz.
* Ağ güvenliği laboratuvarlarında Wireshark gibi araçlar kullanarak normal ARP trafiği ile sahte ARP yanıtlarının ağ üzerindeki izlerini gözlemleyebilirsiniz.
* ARP zehirlenmesine karşı alınabilecek savunma mekanizmalarını (örneğin Statik ARP Girişleri veya Dynamic ARP Inspection - DAI) araştırabilirsiniz.
