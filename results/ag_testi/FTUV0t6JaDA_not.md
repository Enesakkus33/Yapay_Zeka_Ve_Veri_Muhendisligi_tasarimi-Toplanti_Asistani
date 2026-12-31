# NAT Explained - Network Address Translation

## 🎯 Genel Özet
Bu ders notu, yönlendiricilerde (router) kullanılan ve bir IP adresleri kümesini başka bir IP adresleri kümesine dönüştüren ağ adres çevirisi (**Network Address Translation - NAT**) hizmetini açıklamaktadır. Temel amacı, sınırlı sayıdaki genel IP sürüm 4 (**IP version 4 - IPv4**) adreslerini korumak ve gelecekte **IPv6** ile bu sınırlamaların nasıl aşılacağını göstermektir.

## 🗂️ İşlenen Ana Başlıklar
1. NAT Nedir ve Amacı Nedir?
2. IPv4 Adres Türleri: Genel ve Özel IP Adresleri
3. Özel IP Adresleri ve Çoklu Cihaz Kullanımı
4. NAT'ın Çalışma Mekanizması ve Çeviri Yönleri
5. Gelecek: IPv6 ve NAT İhtiyacının Ortadan Kalkması

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. NAT Nedir ve Amacı Nedir?
* **Ağ Adres Çevirisi (Network Address Translation - NAT)**, yönlendiricilerde (**routers**) kullanılan bir hizmettir.
* Temel amacı, bir IP adresleri kümesini başka bir IP adresleri kümesine dönüştürmektir. (Ekran içeriği: *NAT is used in routers. NAT translates a set of IP addresses to another set of IP addresses.*)
* NAT hizmetinin varlık nedeni, dünyada mevcut olan sınırlı miktardaki genel IPv4 (**public IPv4**) IP adreslerini korumaktır.
* IPv4 adresleri oluşturulduğunda mühendisler internetin bu kadar büyüyeceğini öngörememiş ve 4 milyardan fazla IPv4 adresinin yeteceğini düşünmüştür. Kıtlığı önlemek için mühendisler özel IP adresleri (**private IP addresses**) ve NAT'ı geliştirmiştir. (Ekran içeriği: *IPv4 address 67.123.45.67, There are 4,294,967,296 public IPv4 addresses available.*)

### 2. IPv4 Adres Türleri: Genel ve Özel IP Adresleri
* İki farklı IPv4 adres türü bulunmaktadır: Genel (**public**) ve Özel (**private**).
* **Genel IP Adresleri (Public IP addresses):** İnternet üzerinde herkese açık olarak kaydedilir. İnternete çıkmak için genel bir IP adresine sahip olmak zorunludur. Yaklaşık 4 milyar genel IP adresi mevcuttur, bu nedenle sayıları sınırlıdır. (Ekran içeriği: *Public 66.94.234.13, Publicly registered on the internet. Must have a public IP to access the internet.*)
* **Özel IP Adresleri (Private IP addresses):** Herkese açık olarak kaydedilmez. Özel bir IP ile doğrudan internete erişilemez. Yalnızca ev veya işletme içi gibi dahili ağlarda kullanılır ve yönlendirici (router) tarafından dahili cihazlara atanır. (Ekran içeriği: *Private 10.0.0.1, Not publicly registered. Cannot directly access the internet with a private IP. Only used internally.*)

### 3. Özel IP Adresleri ve Çoklu Cihaz Kullanımı
* Evler ve işletmeler genellikle internet erişimine ihtiyaç duyan birden fazla cihaza sahiptir. Bu cihazların internete erişmek için genel bir IP adresine ihtiyacı vardır.
* İnternet servis sağlayıcısından tüm cihazlar için ek genel IP adresleri istenebilir ancak bu durum daha pahalı, gereksiz ve genel IP adreslerinin israfı olur. (Ekran içeriği: *More expensive, Unnecessary, Waste of public IP addresses*).
* Eğer dünyadaki her cihazın kendi genel IP adresi olsaydı, genel IP adresleri çoktan tükenmiş olurdu.
* Bu yüzden yönlendirici, ev veya işletme içindeki cihazlara özel IP adresleri atar. (Ekran içeriği: *Our router can assign our devices private IP addresses.*)

### 4. NAT'ın Çalışma Mekanizması ve Çeviri Yönleri
* Cihazların internete erişmesi gerektiğinde, özel IP adresleri yönlendiricideki NAT tarafından sahip olunan tek genel IP adresine dönüştürülür.
* NAT yalnızca özelden genele çeviri yapmaz; aynı zamanda genelden özelde de çeviri yapar. (Ekran içeriği: *NAT translates: Private to public, Public to private*).
* İnternet üzerindeki bir bilgisayar özel ağdaki bir bilgisayarla iletişim kurmak istediğinde, genel IP adresi NAT tarafından o bilgisayarın özel IP adresine dönüştürülmelidir.

### 5. Gelecek: IPv6 ve NAT İhtiyacının Ortadan Kalkması
* Gelecekte NAT veya özel IP adreslerine ihtiyaç duyulmayacaktır. Bunun nedeni **IPv6** adı verilen yeni nesil IP adresidir. (Ekran içeriği: *In the future, we won't need NAT or private IP addresses. New generation of IP address, called IPv6 76DC:4F59:34CF:71CD:9DC6:89CD:45D6:67A2*).
* IPv6 ile dünyadaki her cihaz kendi genel IP adresine sahip olacaktır, bu nedenle IP adresi çevirisine gerek kalmayacaktır.
* IPv6, 340 undesilyondan (undecillion) fazla IP adresi üretebilme kapasitesine sahiptir (36 basamaklı devasa bir sayı). Bu sayede IP adreslerinin asla tükenmeyeceği öngörülmektedir. (Ekran içeriği: *Capable of producing over 340 undecillion IP addresses. 340,282,366,920,938,463,463,374,607,431,768,211,456*).

## ⚡ Anahtar Kavramlar Sözlüğü
* **Ağ Adres Çevirisi (Network Address Translation - NAT):** Yönlendiricilerde çalışan ve bir IP adresleri kümesini başka bir IP adresleri kümesine dönüştüren hizmet.
* **Genel IP Adresi (Public IP address):** İnternet üzerinde herkese açık olarak kaydedilen ve internete erişim için zorunlu olan IP adresi.
* **Özel IP Adresi (Private IP address):** İnternete doğrudan erişimi olmayan, yalnızca ev veya işletme içi dahili ağlarda kullanılan IP adresi.
* **Yönlendirici (Router):** Ağlar arasında veri paketlerini ileten ve dahili cihazlara özel IP adresleri atayan ağ cihazı.
* **IPv6 (IP version 6):** Her cihaza kendi genel IP adresini sağlayabilen, 340 undesilyondan fazla adres kapasitesine sahip yeni nesil IP adresi sistemi.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** NAT nedir ve temel amacı nedir?
   * **Cevap:** NAT, yönlendiricilerde kullanılan ve bir IP adresleri kümesini başka bir IP adresleri kümesine dönüştüren bir hizmettir. Temel amacı, sınırlı sayıdaki genel IPv4 adreslerini korumaktır.
2. **Soru:** Genel IP adresleri ile özel IP adresleri arasındaki temel fark nedir?
   * **Cevap:** Genel IP adresleri internet üzerinde herkese açık olarak kayıtlıdır ve internete çıkmak zorunludur. Özel IP adresleri ise herkese açık değildir, doğrudan internete erişemez ve yalnızca ev/işletme içi dahili ağlarda kullanılır.
3. **Soru:** NAT hangi iki yönlü çeviri işlemini gerçekleştirir?
   * **Cevap:** Özel IP adreslerini genel IP adreslerine (private to public) ve genel IP adreslerini özel IP adreslerine (public to private) dönüştürür.
4. **Soru:** Gelecekte neden NAT ve özel IP adreslerine ihtiyaç duyulmayacaktır?
   * **Cevap:** Yeni nesil IP adresi olan IPv6 sayesinde dünyadaki her cihaz kendi benzersiz genel IP adresine sahip olabilecektir. IPv6, 340 undesilyondan fazla adres üretme kapasitesine sahip olduğu için adresler tükenmeyecektir.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* IPv4 ve IPv6 adres yapıları arasındaki farkları detaylı inceleyin.
* Evinizdeki veya yerel ağınızdaki cihazların özel IP adreslerini (`ipconfig` veya `ifconfig` komutlarıyla) inceleyerek pratik yapın.
* Yönlendiricilerin paket yönlendirme mantığını ve NAT tablolarının çalışma prensibini araştırın.
