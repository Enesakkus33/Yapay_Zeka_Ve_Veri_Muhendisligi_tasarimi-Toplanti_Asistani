# Wireless Access Point vs Wi-Fi Router

## 🎯 Genel Özet
Bu video, kablosuz erişim noktası (**wireless access point**) ile Wi-Fi yönlendiricisi (**Wi-Fi router**) arasındaki temel farkları, kullanım alanlarını ve yapısal özelliklerini incelemektedir. İki cihaz benzer görünse ve benzer işlevler yapsa da ağ yönetimi, donanım özellikleri, port yapıları ve güvenlik açısından birbirlerinden ayrılmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. Wi-Fi Yönlendiricisi (**Wi-Fi Router**) Nedir?
2. Kablosuz Erişim Noktası (**Wireless Access Point**) Nedir?
3. Yönetilebilirlik (**Manageability**) ve Ağ Mimarisi Farkları
4. Bağlantı Türleri, Güvenlik Duvarı (**firewall**) ve DHCP Hizmeti
5. WAN Portu ve Sinyal Genişletme Kullanımı

## 📦 Kapsamlı Notlar ve Açıklamalar

### 1. Wi-Fi Yönlendiricisi (**Wi-Fi Router**) Nedir?
İnternet bağlantısı olan evlerin çoğunda bulunan **Wi-Fi router**, ister ayrı bir cihaz olsun ister modeme dahil edilsin, birden fazla kablolu ve kablosuz cihazın yerel alan ağında (**local area network**) bir araya gelmesini sağlar.
* Kablosuz cihazların bağlanabilmesi için bir Wi-Fi sinyali yayınlar.
* Ethernet kablolarıyla kablolu cihazların bağlanabilmesi için birkaç ağ portuna sahip yerleşik bir anahtara (**switch**) sahiptir.
* Cihazlara internet erişimi sağlamak için doğrudan bir modeme bağlanır.
* Evlerde ve küçük ofislerde ağırlıklı olarak kullanılır.

### 2. Kablosuz Erişim Noktası (**Wireless Access Point**) Nedir?
Bir kablosuz erişim noktası (**wireless AP**), kablolu bir ağ ile kablosuz cihazlar arasında veri aktarımı yapan bir röle görevi görür; temelinde, kablosuz cihazların mevcut bir kablolu ağa bağlanması için kullanılan kablosuz bir hub'dır.
* Bir kuruluşun doğrudan modeme bağlı olan yönlendiricisine bağlanarak kablosuz cihazlara internet erişimi sağlar.
* Orta ve büyük ölçekli kuruluşlar tarafından öncelikli olarak kullanılır ve binanın tamamını kapsamak için genellikle birden fazla erişim noktasına sahip olunur.
* Orta büyüklükteki bir ofis örneğinde, masaüstü bilgisayarlar Ethernet kablolarıyla yönlendiriciye bağlanırken, kablosuz dizüstü bilgisayar ve tabletler için stratejik yerlere yerleştirilen ve Ethernet kablosuyla yönlendiriciye bağlanan erişim noktaları kullanılır.

### 3. Yönetilebilirlik (**Manageability**) ve Ağ Mimarisi Farkları
Büyük kuruluşların **Wi-Fi router** yerine **wireless AP** tercih etmesinin en temel nedenlerinden biri ağ yönetimidir.
* Tüm masaüstü bilgisayarlar ve kablosuz cihazlar tek bir ağda birleşir ve bu tek ağ, tek bir yönlendirici tarafından yönetilir.
* Eğer bu ofiste **wireless AP** yerine **Wi-Fi router** kullanılsaydı sistem çalışırdı ancak yönetilebilirlik açısından sorun yaratırdı.
* Bir ağ yöneticisinin değişiklik yapabilmesi için her bir **Wi-Fi router**'da ayrı ayrı oturum açması gerekirdi; bu da zaman alıcı ve zahmetli bir süreçtir.
* **Wireless AP** kullanıldığında tüm yönetim ve yapılandırma değişiklikleri tek bir yönlendirici üzerinden yapılır, bu da ağı yönetmeyi çok daha kolay hale getirir ve tüm kablosuz cihazlar tek bir alt ağ (**subnet**) olarak ele alınır.

### 4. Bağlantı Türleri, Güvenlik Duvarı (**firewall**) ve DHCP Hizmeti
İki cihaz arasındaki diğer yapısal ve işlevsel farklar şunlardır:
* **Bağlantı Özelliği:** **Wireless AP**'ler yalnızca kablosuz cihazların bağlanması içindir. **Wi-Fi router**'lar ise hem kablosuz antene hem de Ethernet kablosu bağlantılarını kabul eden yerleşik bir anahtara sahip olduğu için her iki bağlantı türünü de kabul eder.
* **Güvenlik Duvarı (**firewall**):** **Wireless AP**'lerde güvenlik duvarı bulunmazken, **Wi-Fi router**'larda güvenlik duvarı mevcuttur.
* **DHCP Hizmeti:** **Wi-Fi router**, bağlı cihazlara otomatik olarak IP adresi atayan yerleşik bir DHCP hizmetine sahiptir. Cihazlar bağlandığında yerleşik DHCP hizmeti doğrudan bir IP adresi atar (Örn: masaüstü bilgisayarlar `10.0.0.2` ve `10.0.0.3`, dizüstü bilgisayar `10.0.0.4`). **Wireless AP**'lerde ise DHCP hizmeti yoktur; bu nedenle bağlı cihazlar IP adresini kuruluşun yönlendiricisinden alır (yönlendirici, IP'yi kablosuz erişim noktası üzerinden cihaza gönderir).

### 5. WAN Portu ve Sinyal Genişletme Kullanımı
* **WAN Portu:** **Wi-Fi router**, modemden gelen ağ kablosunun takıldığı ve cihaza internet bağlantısı sağlayarak diğer cihazlara aktarmasına olanak tanıyan bir WAN portuna veya internet portuna sahiptir. **Wireless AP**'de WAN veya internet portu yoktur, bu nedenle doğrudan modeme bağlanamaz, bunun yerine doğrudan bir yönlendiriciye bağlanmak zorundadır.
* **Sinyal Genişletme:** **Wireless AP**'ler genellikle bir ağın mevcut kablosuz sinyalini daha da genişletmek için kullanılır. Örneğin, bir evdeki Wi-Fi sinyalini evin uzak noktalarına ulaştırmak için, **Wi-Fi router**'a bir ağ kablosuyla **wireless AP** bağlanarak uzak cihazların Wi-Fi sinyaline bağlanması sağlanabilir.

## ⚡ Anahtar Kavramlar Sözlüğü
* **Wireless Access Point (Kablosuz Erişim Noktası):** Kablolu bir ağ ile kablosuz cihazlar arasında veri aktarımı sağlayan, tek bir yönlendirici tarafından yönetilen kablosuz hub cihazı.
* **Wi-Fi Router (Wi-Fi Yönlendiricisi):** Birden fazla kablolu ve kablosuz cihazı yerel ağda birleştiren, yönlendirme, DHCP, güvenlik duvarı ve anahtarlama özelliklerini barındıran cihaz.
* **Local Area Network (Yerel Alan Ağı):** Birden fazla kablolu ve kablosuz cihazın bir araya geldiği ağ yapısı.
* **Switch (Anahtar):** Kablolu cihazların Ethernet kablolarıyla bağlanmasını sağlayan ağ donanımı bileşeni.
* **Firewall (Güvenlik Duvarı):** Ağ trafiğini denetleyen ve güvenliği sağlayan **Wi-Fi router** bileşeni.
* **DHCP Service (DHCP Hizmeti):** Ağa bağlanan cihazlara otomatik olarak IP adresi atayan servis.
* **WAN Port / Internet Port (WAN Portu / İnternet Portu):** Modemden gelen kablonun takıldığı, internet bağlantısını sağlayan port.
* **Subnet (Alt Ağ):** Ağın daha küçük mantıksal bölümlere ayrılmış parçası.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Bir Wi-Fi yönlendiricisi (**Wi-Fi router**) ile kablosuz erişim noktası (**wireless access point**) arasındaki en temel kullanım amacı farkı nedir?
   * **Cevap:** Wi-Fi yönlendiricisi evler ve küçük ofislerde birden fazla kablolu ve kablosuz cihazı bir araya getirip doğrudan modeme bağlanarak internet sunarken; kablosuz erişim noktası orta ve büyük organizasyonlarda mevcut kablolu bir ağa kablosuz cihazların bağlanmasını sağlar ve geniş alanlarda sinyal kapsaması oluşturur.
2. **Soru:** Büyük organizasyonlar neden birden fazla Wi-Fi yönlendiricisi yerine kablosuz erişim noktası kullanmayı tercih eder?
   * **Cevap:** Yönetilebilirlik (**manageability**) açısından. Wi-Fi yönlendiricileri kullanıldığında her bir cihaza ayrı ayrı bağlanıp değişiklik yapmak gerekirken, kablosuz erişim noktaları tek bir yönlendirici tarafından yönetilir ve tüm yapılandırma değişiklikleri bu tek merkezden kolayca yapılır.
3. **Soru:** Hangi cihaz doğrudan bir modeme bağlanmak için bir WAN veya internet portuna sahiptir?
   * **Cevap:** **Wi-Fi router** bir WAN veya internet portuna sahip olup doğrudan modeme bağlanabilir; **wireless AP**'nin ise WAN portu yoktur ve doğrudan bir yönlendiriciye bağlanmak zorundadır.
4. **Soru:** Ağa bağlanan cihazlara IP adresi atama sürecinde **Wi-Fi router** ile **wireless AP** arasındaki fark nedir?
   * **Cevap:** **Wi-Fi router** yerleşik DHCP hizmetine sahip olduğu için bağlanan cihazlara doğrudan IP adresi atar. **Wireless AP**'lerin DHCP hizmeti yoktur; bu nedenle cihazlar IP adresini doğrudan organizasyonun yönlendiricisinden (erişim noktası aracılığıyla) alır.
5. **Soru:** Güvenlik duvarı (**firewall**) ve port türleri bakımından bu iki cihaz arasındaki farklar nelerdir?
   * **Cevap:** **Wi-Fi router**'da güvenlik duvarı ve WAN portu bulunur, ayrıca hem kablolu (Ethernet portlu anahtar ile) hem kablosuz bağlantıları kabul eder. **Wireless AP**'lerde ise güvenlik duvarı ve WAN portu yoktur, ayrıca yalnızca kablosuz cihazların bağlantısı için kullanılır.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Ev veya kurumsal ağ mimarilerini inceleyerek yönlendirici, modem ve erişim noktası fiziksel bağlantı şemalarını çizin.
* Büyük ölçekli ağlarda tek merkezden yönetim (**centralized management**) kavramını ve DHCP protokolünün çalışma mantığını araştırın.
* Bir ev ağında ölü noktaları (**dead zones**) ortadan kaldırmak için kablosuz erişim noktalarının nasıl konumlandırıldığını pratik senaryolar üzerinden inceleyin.
