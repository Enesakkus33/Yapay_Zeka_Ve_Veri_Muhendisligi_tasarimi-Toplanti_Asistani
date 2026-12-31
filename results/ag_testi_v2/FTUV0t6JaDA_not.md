# NAT Explained - Network Address Translation

## 🎯 Genel Özet
Bu ders, **Network Address Translation (NAT)** kavramını ve yönlendiricilerdeki (**router**) işlevini ele almaktadır. Ağ Adresi Çevirme servisinin temel amacı, bir IP adresleri kümesini başka bir IP adresleri kümesine dönüştürerek dünyadaki sınırlı sayıdaki genel IPv4 adreslerini korumaktır. Konuşma, IPv4 adreslerinin tükenme riskine karşı geliştirilen çözüm yollarını, genel ve özel IP adresleri arasındaki farkları ve gelecekte IPv6 ile NAT ihtiyacının neden ortadan kalkacağını açıklamaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. NAT (Network Address Translation) Nedir ve Amacı
2. IPv4 Adreslerinin Sınırlı Olması ve Tarihsel Arka Planı
3. Genel (Public) ve Özel (Private) IP Adresleri Arasındaki Farklar
4. Çoklu Cihaz Bağlantılarında Maliyet ve Adres İsrafı Sorunu
5. Router Üzerinde NAT Çalışma Mekanizması ve Çift Yönlü Çeviri
6. Gelecekte IPv6 ile NAT ve Özel IP İhtiyacının Ortadan Kalkması

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. NAT (Network Address Translation) Nedir ve Amacı
* NAT, **Network Address Translation (Ağ Adresi Çevirme)** anlamına gelir.
* Yönlendiricilerde (**router**) kullanılan bir servistir.
* Temel amacı, bir IP adresleri kümesini başka bir IP adresleri kümesine dönüştürmektir.
* **Ekran İçeriği Notu:** NAT is used in routers. NAT translates a set of IP addresses to another set of IP addresses.

### 2. IPv4 Adreslerinin Sınırlı Olması ve Tarihsel Arka Planı
* NAT servisinin varlık nedeni, dünyada mevcut olan sınırlı miktardaki **IP version 4 public IP addresses (IP sürümü 4 genel IP adresleri)** korumaktır.
* IPv4 adresi ilk oluşturulduğunda mühendisler internetin bu kadar büyüyeceğini öngörememiştir.
* Başlangıçta 4 milyardan fazla IPv4 adresinin mevcut olması mühendislere yeterli görünmüştü ancak yanıldılar.
* Genel IPv4 adreslerinin kıtlığını önlemek için mühendisler **private IP addresses (özel IP adresleri)** ve ağ adres çevirmesini (NAT) geliştirmişlerdir.
* **Ekran İçeriği Notu:** 
  * NAT helps preserve the limited amount of IPv4 public IP addresses.
  * There are 4,294,967,296 public IPv4 addresses available.
  * Engineers developed private IP addresses and network address translation (NAT).

### 3. Genel (Public) ve Özel (Private) IP Adresleri Arasındaki Farklar
* IPv4 sürümünde iki farklı adres türü bulunur: Genel ve Özel.
* **Public IP addresses (Genel IP adresleri):** İnternet üzerinde herkese açık olarak kaydedilir. İnternete çıkmak için bir genel IP adresine sahip olmak zorunludur. Yaklaşık 4 milyar adet mevcuttur, dolayısıyla sınırlıdırlar. (Örnek: `66.94.234.13`)
* **Private IP addresses (Özel IP adresleri):** Herkese açık olarak kaydedilmez. Özel bir IP ile doğrudan internete erişilemez. Yalnızca bir ev veya işletme gibi dahili alanlarda kullanılır, kamusal internette kullanılmaz. Yönlendiriciniz dahili cihazlara özel bir IP atar. (Örnek: `10.0.0.1`)
* **Ekran İçeriği Notu:** 
  * Public IP: `66.94.234.13`, Private IP: `10.0.0.1`. Publicly registered on the internet. Must have a public IP to access the internet.
  * Public IP: `66.94.234.13`, Private IP: `10.0.0.1`. Not publicly registered. Cannot directly access the internet with a private IP. Only used internally.

### 4. Çoklu Cihaz Bağlantılarında Maliyet ve Adres İsrafı Sorunu
* Çoğu ev ve işletmede internet erişimine ihtiyaç duyan tek bir cihaz değil, birden fazla cihaz bulunur. İnternete erişmek için bu cihazların birer genel IP adresine ihtiyacı vardır.
* İnternet servis sağlayıcısından tüm cihazlar için ek genel IP adresleri istenebilir; ancak bu durum şu dezavantajları doğurur:
  * Daha pahalıdır.
  * Gereksizdir.
  * Daha da önemlisi, genel IP adreslerinin israfı anlamına gelir.
* Eğer dünyadaki her cihazın kendi genel IP adresi olsaydı, genel IP adresleri çoktan tükenmiş olurdu.
* **Ekran İçeriği Notu:** Daha pahalı (More expensive), Gereksiz (Unnecessary), Genel IP adreslerinin israfı (Waste of public IP addresses).

### 5. Router Üzerinde NAT Çalışma Mekanizması ve Çift Yönlü Çeviri
* Bunun yerine yönlendiricimiz, evimiz veya işletmemiz içindeki cihazlara özel IP adresleri atayabilir. Cihazlar internete erişmesi gerektiğinde, özel IP adresleri yönlendiricideki NAT tarafından bize verilmiş olan tek genel IP adresine dönüştürülür.
* NAT, yalnızca özel adresleri genele değil, aynı zamanda geneli özele de çevirir.
* İnternet üzerindeki bir bilgisayar, özel ağdaki bir bilgisayarla iletişim kurmak isterse, genel IP adresi NAT tarafından o bilgisayarın özel IP adresine çevrilmelidir.
* NAT ne çevirir: Özelden genele (Private to public), Genelden özele (Public to private).
* **Ekran İçeriği Notu:** 
  * Our router can assign our devices private IP addresses.
  * The private IP addresses will be translated by NAT to the public IP address.
  * NAT translates: Private to public, Public to private.

### 6. Gelecekte IPv6 ile NAT ve Özel IP İhtiyacının Ortadan Kalkması
* Gelecekte NAT veya özel IP adreslerine ihtiyaç duyulmayacaktır. Bunun nedeni **IP version 6 (IPv6)** adı verilen yeni nesil bir IP adreslemesidir.
* IPv6 ile dünyadaki her bir cihaz kendi genel IP adresine sahip olacaktır, bu nedenle IP adresi çevirisine gerek kalmayacaktır.
* IPv6, 340 undesilyondan fazla IP adresi üretebilmektedir (yani arkasında 36 basamak bulunan 340 sayısı). Bu denli devasa bir sayı ile IP adreslerinin asla tükenmeyeceği belirtilmektedir.
* **Ekran İçeriği Notu:** 
  * In the future, we won't need NAT or private IP addresses. New generation of IP address, called IPv6.
  * Every device will have its own public IP address. Capable of producing over 340 undecillion IP addresses. `340,282,366,920,938,463,463,374,607,431,768,211,456`

## ⚡ Anahtar Kavramlar Sözlüğü
* **NAT (Network Address Translation):** Bir IP adresleri kümesini başka bir IP adresleri kümesine dönüştüren, genellikle yönlendiricilerde çalışan servis.
* **IPv4 (IP version 4):** Yaklaşık 4 milyar adres kapasitesine sahip, sınırlı sayıda genel adresi bulunan önceki nesil IP protokolü.
* **Public IP (Genel IP Adresi):** İnternet üzerinde herkese açık olarak kaydedilen ve internete erişmek için zorunlu olan IP adresi.
* **Private IP (Özel IP Adresi):** İnternete doğrudan erişemeyen, yalnızca ev veya işletme gibi dahili ağlarda yönlendiriciler tarafından atanan IP adresi.
* **IPv6 (IP version 6):** Her cihaza benzersiz bir genel IP adresi sağlayabilen, 340 undesilyondan fazla adres üretebilen yeni nesil IP protokolü.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** NAT nedir ve temel amacı nedir?
   * **Cevap:** NAT (Network Address Translation), yönlendiricilerde kullanılan ve bir IP adresleri kümesini başka bir IP adresleri kümesine çeviren bir servistir. Temel amacı, sınırlı sayıdaki genel IPv4 adreslerini korumaktır.
2. **Soru:** Genel IP adresi ile özel IP adresi arasındaki temel fark nedir?
   * **Cevap:** Genel IP adresleri internet üzerinde herkese açık olarak kaydedilir ve internete çıkmak için zorunludur; özel IP adresleri ise herkese açık değildir, doğrudan internete erişemez ve yalnızca ev veya işletme içi dahili ağlarda kullanılır.
3. **Soru:** Her cihaza ayrı bir genel IP adresi almak neden dezavantajlıdır?
   * **Cevap:** Daha pahalıdır, gereksizdir ve en önemlisi genel IP adreslerinin israfına yol açarak adreslerin hızla tükenmesine neden olur.
4. **Soru:** NAT hangi yönlerde çeviri işlemi gerçekleştirebilir?
   * **Cevap:** Özel IP adreslerini genel IP adresine (Private to public) ve genel IP adreslerini özel IP adresine (Public to private) olmak üzere çift yönlü çeviri yapar.
5. **Soru:** Gelecekte neden NAT ve özel IP adreslerine ihtiyaç duyulmayacaktır?
   * **Cevap:** IPv6'nın dünyadaki her cihaza kendi genel IP adresini verebilecek kapasitede olması (340 undesilyondan fazla adres üretebilmesi) sayesinde gelecekte IP adresi çevirisine gerek kalmayacaktır.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Evinizdeki yönlendiricinin arayüzüne bağlanarak yerel ağınızdaki cihazlara atanan özel IP adreslerini inceleyin.
* IPv4 ve IPv6 protokollerinin başlık yapıları (header structures) arasındaki temel farkları araştırarak ağ mimarisi bilginizi derinleştirin.
* Port yönlendirme (Port Forwarding) ve PAT (Port Address Translation) kavramlarının NAT ile olan ilişkisini inceleyerek pratik senaryolar üzerinde çalışın.
