# ARP Spoofing | Poisoning Explained

## 🎯 Genel Özet
Bu video, bilgisayar ağlarında temel bir protokol olan ARP'nin (Address Resolution Protocol) tanımını ve nasıl çalıştığını ele almaktadır. Ağ üzerindeki cihazların birbirleriyle iletişim kurabilmek için IP adreslerini MAC adreslerine nasıl çevirdiğini açıklar. Ayrıca bir saldırganın bu süreci nasıl manipüle ederek veri ele geçirebileceğini (ARP Spoofing) detaylandırmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. ARP (Address Resolution Protocol) Nedir ve Nasıl Çalışır?
2. ARP Cache (Önbellek) Mekanizması
3. ARP Spoofing (Zehirleme) ve Man-in-the-Middle (Ortadaki Adam) Saldırıları

##  Kapsamlı Notlar ve Açıklamalar

### 1. ARP (Address Resolution Protocol) Nedir ve Nasıl Çalışır?
* **ARP (Address Resolution Protocol)**, IP adreslerini MAC adreslerine çözmek için kullanılan bir protokoldür.
* **MAC address (fiziksel adres)**, her ağ arayüz kartına (network interface card) atanmış küresel olarak benzersiz bir numaradır (Örnek ekran içeriğinde gösterilen MAC adresi formatı: `00-04-5A-63-A1-66`).
* Ağ üzerindeki bir cihaz başka bir cihaza veri göndermek istediğinde, ağ üzerindeki iletişimin temelini oluşturduğu için hedef cihazın MAC adresine ihtiyaç duyar.
* Örnek senaryo: Bir bilgisayar bir yönlendiriciyle (**router**) iletişim kurmak istediğinde, öncelikle yönlendiricinin MAC adresine ihtiyaç duyar. Bilgisayar, yönlendiricinin IP adresini kullanarak ağa bir yayın (**broadcast**) gönderir ve yönlendiricinin MAC adresini sorar (Ekran içeriğinde bu soru şu şekilde ifade edilmiştir: `Who is 192.168.0.1?`). Yönlendirici bu mesaja yanıt vererek ilgili IP adresine sahip olduğunu ve kendi MAC adresini bildirir (Ekran içeriğindeki yanıt: `I am 192.168.0.1 Here is my MAC address. 00-04-5A-63-A1-66`). Bilgisayar bu MAC adresini edindikten sonra yönlendirici ile iletişim kurabilir hale gelir.

### 2. ARP Cache (Önbellek) Mekanizması
* Bilgisayar yönlendiricinin MAC adresini aldığında, yönlendiricinin IP adresini ve karşılık gelen MAC adresini **ARP cache (ARP önbelleği)** adı verilen bir tabloda saklar.
* Bu depolama sayesinde bilgisayar, yönlendiriciyle her iletişim kurmak istediğinde yeniden sorgu yapmaya gerek duymaz; çünkü MAC adresi **ARP cache** içinde zaten kayıtlıdır (Ekran içeriğindeki tablo eşleşmesi: IP `192.168.0.1`, MAC `00-04-5A-63-A1-66`).

### 3. ARP Spoofing (Zehirleme) ve Man-in-the-Middle (Ortadaki Adam) Saldırıları
* **Spoofing**, bir şeyin sahte olması anlamına gelir; bir cihazın verileri ele geçirmek ve çalmak amacıyla başka bir cihazı taklit etmesidir (Ekran içeriği tanımı: `Spoofing is when a device impersonates another device in order to intercept and steal data`).
* Bir ağdaki hacker, bilgisayar ile yönlendirici arasındaki iletişimi ele geçirmek (intercept) istediğinde ARP spoofing gerçekleştirir.
* Saldırgan ağa katılır ve bilgisayara bir yanıt göndererek, yönlendiricinin IP adresi olan `192.168.0.1` adresinin farklı bir MAC adresine sahip olduğunu bildirir. Böylece hacker, yönlendiricinin IP adresini taklit eder (**spoofing**).
* Bilgisayar bu yanıtı alır ve güncellenen MAC adresini, yönlendiricinin gerçek MAC adresi sanarak **ARP cache** tablosuna kaydeder. Gerçekte ise bu adres hacker'ın bilgisayarının MAC adresidir.
* Bu durum sonucunda, bilgisayar yönlendiriciyle iletişim kurmak istediğinde aslında önce hacker'ın bilgisayarıyla iletişim kurar ve hacker verileri yönlendiriciye iletir (**forward**).
* Hacker her iki cihazın tam ortasında yer alır ve bilgisayar ile yönlendirici arasındaki tüm iletişimi görebilir.
* Bu saldırı **ARP Spoofing** olarak bilinir. Saldırgan iki cihazın iletişim yolunun tam ortasında yer aldığı için bu saldırıya **on-path attack** (yol üstü saldırı) veya **man-in-the-middle attack** (ortadaki adam saldırısı) denir.

## ⚡ Anahtar Kavramlar Sözlüğü
* **ARP (Address Resolution Protocol):** IP adreslerini MAC adreslerine çözmek için kullanılan protokol.
* **MAC address (fiziksel adres):** Her ağ arayüz kartına atanan küresel olarak benzersiz numara.
* **ARP cache (ARP önbelleği):** IP adresleri ile karşılık gelen MAC adreslerinin saklandığı tablo.
* **Spoofing (Taklit / Sahtecilik):** Veri çalmak veya ele geçirmek amacıyla bir cihazın başka bir cihazı taklit etmesi.
* **On-path attack / Man-in-the-middle attack (Yol üstü / Ortadaki adam saldırısı):** Saldırganın iki cihaz arasındaki iletişimin yolunda durarak trafiği izlemesi durumu.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** ARP protokolünün temel görevi nedir?
   * **Cevap:** IP adreslerini MAC adreslerine çözmektir.
2. **Soru:** Bir cihaz, hedef cihazın MAC adresini öğrendikten sonra bu bilgiyi nerede saklar?
   * **Cevap:** **ARP cache** adı verilen tabloda saklar.
3. **Soru:** ARP Spoofing nedir ve saldırgan bu yöntemi ne amaçla kullanır?
   * **Cevap:** Bir cihazın başka bir cihazın IP adresini (örneğin yönlendiriciyi) taklit etmesidir. Saldırgan, bilgisayar ile yönlendirici arasındaki verileri ele geçirmek (intercept) ve çalmak için bu yöntemi kullanır.
4. **Soru:** Saldırgan iki cihazın iletişim yolunun arasına girerek tüm iletişimi izlediğinde bu saldırı türüne ne ad verilir?
   * **Cevap:** **On-path attack** veya **man-in-the-middle attack** (ortadaki adam saldırısı).

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Ağ protokollerinin (özellikle Katman 2 ve Katman 3 iletişiminin) temel prensiplerini gözden geçirin.
* Wireshark gibi ağ analiz araçlarının ARP istek ve yanıtlarını nasıl yakaladığını inceleyin.
* Temel ağ güvenliği ve ARP zehirlenmesine karşı alınabilecek savunma mekanizmalarını (statik ARP kayıtları, Dynamic ARP Inspection vb.) araştırın.
