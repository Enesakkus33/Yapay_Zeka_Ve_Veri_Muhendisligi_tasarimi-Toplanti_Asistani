# LAN, WAN, SUBNET - EXPLAINED

## 🎯 Genel Özet
Bu video, bilgisayar ağlarının temel yapı taşları olan LAN (Local Area Network), WAN (Wide Area Network) ve subnet (alt ağ) kavramlarının tanımını ve aralarındaki farkları açıklamaktadır. Ağların birbirine nasıl bağlandığını, özel ve genel ağların yapısını, işletmelerin neden alt ağlara ihtiyaç duyduğunu ele alır.

## 🗂️ İşlenen Ana Başlıklar
1. Ağ (Network) Tanımı ve Bağlantı Yöntemleri
2. LAN (Local Area Network) Nedir?
3. WAN (Wide Area Network) ve İnternet
4. Subnet (Subnetwork / Alt Ağ) Nedir ve Neden Kullanılır?
5. Özet ve Genel Değerlendirme

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. Ağ (Network) Tanımı ve Bağlantı Yöntemleri
* En temel tanımıyla bir **ağ (network)**, bilgi alışverişinde bulunmak üzere birbirine bağlanmış bilgisayarlardır. 
* Bilgisayarlar bu bağlantıyı kablolu veya kablosuz (wireless) olarak gerçekleştirebilirler.
* Bilgisayarları birbirine bağlamanın en yaygın yolu bir **switch** (anahtarlama cihazı) kullanmaktır. Bir **switch**, iki veya daha fazla bilgisayarın bir ağ oluşturmak için bağlanabileceği çok sayıda porta sahip merkezi bir kablolama noktasıdır.

### 2. LAN (Local Area Network) Nedir?
* Oluşturulan bu ağa **LAN (Local Area Network - Yerel Alan Ağı)** denir.
* Bir **LAN**, özel bir ağdır. Ev, iş yeri veya kuruluş gibi bir binanın içinde bulunan ağ türüdür.
* Bu ağdaki bilgisayarlar yalnızca kendi aralarında konuşabilir ve veri alışverişi yapabilir.
* Bu bilgisayarların internet gibi başka bir ağa erişmesi gerekirse, bir internet servis sağlayıcısına (ISP) başvurması gerekir. ISP, onlara **gateway** (ağ geçidi) adı verilen bir cihaz gönderir.
* Bir **gateway**, modem ve router (yönlendirici) kombinasyonudur. **Gateway** bağlandıktan sonra, bu yerel alan ağındaki bilgisayarlar **WAN (Wide Area Network)** erişimi kazanabilir ve bunun bir parçası olabilir.

### 3. WAN (Wide Area Network) ve İnternet
* **WAN (Wide Area Network - Geniş Alan Ağı)**; ülke, kıta veya tüm dünya gibi geniş bir coğrafi alana yayılan, milyonlarca bilgisayardan oluşan büyük bir ağdır.
* Başka bir deyişle internet, geniş alan ağının bir örneğidir.

### 4. Subnet (Subnetwork / Alt Ağ) Nedir ve Neden Kullanılır?
* Birçok işletmede servis departmanı ve satış departmanı gibi farklı bölümler bulunur. 
* İşletmeler genellikle satış departmanının servis departmanından gelen ağ trafiğini görmemesi ve tam tersi için farklı departmanların bilgisayar ağı verilerini birbirinden ayırmak ister.
* Bu amaçla işletmeler tek bir **LAN** ağını daha küçük iki ağa böler. Bu küçük ağlara **subnetwork** (alt ağ) veya daha kısa adıyla **subnet** denir.
* Bir **subnetwork** veya **subnet**, daha büyük bir ağın bölünmesidir.
* Bir ağ ile başka bir ağ arasındaki ayrımı yapan veya ayıran cihaz **router** (yönlendirici) cihazıdır. Bir **router**, bir ağa açılan kapı veya **gateway** konumundadır. Bu iki alt ağı ayıran unsur bir **router** cihazıdır.
* Bir ağ yalnızca iki alt ağla sınırlı değildir; işletmenin ihtiyaçlarına göre istendiği kadar alt ağ oluşturulabilir. Başka bir departman eklendiğinde, başka bir **router** eklenerek üçüncü bir alt ağ oluşturulabilir.
* **Subnet** oluşturmanın (subnetting) nedenleri şunlardır:
  * **Manageability (Yönetilebilirlik):** Ağda herhangi bir sorun meydana geldiğinde, tek bir büyük ağ yerine daha küçük ağlarda sorunu tespit etmek daha kolaydır.
  * **Security (Güvenlik):** Alt ağlar, belirli verilere erişime izin vermek veya erişimi engellemek için kendi ayrı güvenlik kurallarına sahip olabilir.
  * **Improve performance (Performansı artırmak):** Yayın trafiğini (broadcast traffic) kontrol ederek ağ performansını iyileştirir. Bir bilgisayar ağdaki diğer bilgisayarlarla iletişim kurmak istediğinde, ağdaki her bilgisayara bir yayın (**broadcast**) gönderir. Ağ, **subnetting** işlemiyle daha küçük alt ağlara bölündüğünde, yayınlar yalnızca aynı alt ağdaki diğer bilgisayarlar tarafından duyulur ve böylece yayın trafiğinin miktarı sınırlanmış olur.

### 5. Özet ve Genel Değerlendirme
* İnternet, tüm bilgisayarları, sunucuları ve router cihazlarıyla birlikte bir **WAN** örneğidir.
* Bu **WAN** içerisinde organizasyonlarda, işletmelerde ve evlerde bulunan özel ağlar olan **LAN**'lar bulunur.
* Bu **LAN**'ların içerisinde de daha büyük ağların bölümleri olan **subnet**'ler yer alır.

## ⚡ Anahtar Kavramlar Sözlüğü
* **Network (Ağ):** Bilgi alışverişi yapmak amacıyla kablolu veya kablosuz olarak birbirine bağlanmış bilgisayarlar bütünü.
* **Switch:** İki veya daha fazla bilgisayarın ağ oluşturması için çok sayıda porta sahip olan merkezi kablolama noktası.
* **LAN (Local Area Network):** Ev, iş yeri veya bina gibi sınırlı bir coğrafi alanda kurulan özel yerel alan ağı.
* **Gateway:** Cihazların farklı ağlara (örneğin internete) erişmesini sağlayan modem ve router kombinasyonu.
* **WAN (Wide Area Network):** Ülke, kıta veya tüm dünyaya yayılan geniş alan ağı (İnternet örneği).
* **Subnetwork / Subnet (Alt Ağ):** Daha büyük bir ağın mantıksal veya fiziksel olarak bölünmesiyle oluşan küçük ağlar.
* **Router (Yönlendirici):** Ağları birbirinden ayıran, ağ geçidi veya kapı görevi gören cihaz.
* **Subnetting (Alt Ağlara Ayırma):** Bir ağı daha küçük alt ağlara bölme işlemi.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Bir bina veya ev içerisinde kurulan, bilgisayarların kendi aralarında veri alışverişi yapmasını sağlayan özel ağ türünün adı nedir?
   * **Cevap:** LAN (Local Area Network).
2. **Soru:** Geniş bir coğrafi alana yayılan ve milyonlarca bilgisayarı birbirine bağlayan ağ yapısına (örneğin internete) ne ad verilir?
   * **Cevap:** WAN (Wide Area Network).
3. **Soru:** Farklı departmanlardaki ağ trafiğini birbirinden ayırmak ve yönetilebilirliği artırmak için büyük bir yerel ağın daha küçük parçalara bölünmesi işlemine ne denir?
   * **Cevap:** Subnetting (Alt ağlara ayırma).
4. **Soru:** İki veya daha fazla alt ağı birbirinden ayıran ve bir ağa açılan kapı/gateway görevi gören ana ağ donanımı nedir?
   * **Cevap:** Router (Yönlendirici).
5. **Soru:** İşletmelerin alt ağlar (subnet) oluşturmasının temel nedenleri nelerdir? Transkriptteki üç ana nedeni belirtiniz.
   * **Cevap:** Yönetilebilirlik (manageability), güvenlik (security) ve yayın trafiğini kontrol ederek performansı artırmak (improve performance).

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Bir **LAN** ve **WAN** mimarisinde veri paketlerinin yönlendirilmesi için **router** ve **switch** cihazlarının çalışma mantığını daha detaylı inceleyebilirsiniz.
* **Subnetting** işleminin IP adresleme ve subnet mask (alt ağ maskesi) kavramlarıyla nasıl ilişkilendirildiğine dair ek ağ temelleri araştırmaları yapabilirsiniz.
