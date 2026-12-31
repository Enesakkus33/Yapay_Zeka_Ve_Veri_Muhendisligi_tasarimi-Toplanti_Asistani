# LAN, WAN, SUBNET - EXPLAINED

## 🎯 Genel Özet
Bu video, bilgisayar ağlarının temel yapı taşları olan **LAN (Local Area Network)**, **WAN (Wide Area Network)** ve **subnet** kavramlarının arasındaki farkları açıklamaktadır. Bir ağın tanımı, **switch** ve **gateway** gibi cihazların rolleri, yerel ağların geniş alan ağlarına nasıl bağlandığı ve işletmelerin ağlarını neden küçük alt ağlara böldüğü detaylı bir şekilde ele alınmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. Ağ Tanımı ve Switch Kullanımı
2. LAN (Local Area Network) ve Özel Ağlar
3. WAN (Wide Area Network) ve Gateway (Ağ Geçidi)
4. Subnet (Alt Ağ) Kavramı ve Router (Yönlendirici) Rolü
5. Subnet Oluşturmanın Nedenleri
6. Genel Özet

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. Ağ Tanımı ve Switch Kullanımı
Ağın en temel tanımı, bilgi alışverişinde bulunmak üzere birbirine bağlanmış bilgisayarlardır. Bu bilgisayarlar kablolu veya kablosuz (wireless) bir bağlantı kullanarak bağlanabilir. Bilgisayarların birbirine bağlanmasındaki en yaygın yol bir **switch** (anahtar) kullanmaktır. **Switch**, birden fazla porta sahip merkezi bir kablolama bileşenidir ve iki veya daha fazla bilgisayarın birbirine bağlanarak bir ağ oluşturmasını sağlar.

### 2. LAN (Local Area Network) ve Özel Ağlar
Bir ağ oluşturulduğunda buna **LAN (Local Area Network)** yani Yerel Alan Ağı denir. **LAN**, özel bir ağdır (private network). Ev, iş yeri veya organizasyon gibi bir binanın içinde bulunabilecek bir ağ türüdür. Bu ağdaki bilgisayarlar yalnızca kendi aralarında konuşabilir ve veri alışverişi yapabilir.

### 3. WAN (Wide Area Network) ve Gateway (Ağ Geçidi)
Bilgisayarlar internet gibi başka bir ağa erişmek ihtiyaç duyduğunda, bir internet servis sağlayıcısı ile (internet service provider) iletişim kurmaları gerekir. ISP onlara **gateway** (ağ geçidi) adı verilen bir cihaz gönderir. **Gateway**, modem ve yönlendiricinin (router) birleşimidir (modem router combo). Bu gateway bağlandıktan sonra, **LAN** (yerel alan ağı) içerisindeki bilgisayarlar **WAN (Wide Area Network)** yani Geniş Alan Ağı'na erişebilir ve ağın bir parçası olabilir. **WAN**, bir ülke, kıta veya tüm dünya gibi geniş bir coğrafi alana yayılmış milyonlarca bilgisayardan oluşan büyük bir ağdır (örneğin internet).

### 4. Subnet (Alt Ağ) Kavramı ve Router (Yönlendirici) Rolü
İşletmelerde genellikle hizmet departmanı (service department) ve satış departmanı (sales department) gibi farklı departmanlar bulunur. Bir işletme, satış departmanının hizmet departmanından gelen ağ trafiğini görmemesi ve tam tersi için bilgisayar ağ verilerini ayırmak isteyebilir. Bu amaçla işletmeler tek bir yerel ağlarını iki küçük ağa bölerler. Bu küçük ağlara **subnetwork** denir ve daha kısa adıyla **subnet** olarak adlandırılır. 
- **Subnetwork / Subnet**: Daha büyük bir ağın bölünmesidir. Bu ağ hala bir **LAN**'dır ancak içinde iki alt ağ barındırır.
- Bir ağı diğer bir ağdan ayıran şey **router** (yönlendirici) cihazıdır. **Router**, bir ağın kapısı veya ağ geçididir. İki subneti ayıran şey bu **router**'dır. İşletmelerin ihtiyaçlarına bağlı olarak iki veya daha fazla subnet oluşturulabilir (örneğin üçüncü bir departman eklendiğinde yeni bir **router** eklenerek üçüncü bir subnet oluşturulabilir).

### 5. Subnet Oluşturmanın Nedenleri
Bir organizasyonun veya işletmenin **subnet** oluşturmasının nedenleri şunlardır:
- **Manageability (Yönetilebilirlik)**: Ağda herhangi bir sorun meydana geldiğinde, tek bir büyük ağ yerine daha küçük ağlarda sorunun yerini tespit etmek daha kolaydır.
- **Security (Güvenlik)**: Subnet'ler, belirli verilere erişime izin vermek veya erişimi engellemek için kendi ayrı güvenlik kurallarına sahip olabilir.
- **Improve performance (Performansı artırmak) / Yayın trafiğini kontrol etme**: Bir bilgisayar ağdaki diğer bilgisayarlarla iletişim kurmak istediğinde, ağdaki her bilgisayara bir yayın (broadcast) gönderir. Ağın **subnetting** adı verilen daha küçük alt ağlara bölünmesiyle, yayınlar yalnızca aynı subnet üzerindeki diğer bilgisayarlar tarafından duyulur, böylece yayın trafiğinin miktarı sınırlanmış olur.

*(Ekran İçeriği Notu)*: Ekran içeriğinde subnet oluşturma nedenleri şu şekilde listelenmiştir:
* Manageability
* Security
* Improve performance

### 6. Genel Özet
İnternet, tüm bilgisayarları, sunucuları (servers) ve **router**'ları ile bir **WAN** örneğidir. Bu **WAN** içerisinde organizasyonlarda, işletmelerde ve evlerde bulunan özel ağlar olan **LAN**'lar yer alır. Bu **LAN**'ların içinde de daha büyük ağların bölümleri olan **subnet**'ler bulunur.

## ⚡ Anahtar Kavramlar Sözlüğü
- **LAN (Local Area Network / Yerel Alan Ağı)**: Ev, iş yeri veya bina gibi sınırlı bir coğrafi alanda kurulan özel bilgisayar ağı.
- **WAN (Wide Area Network / Geniş Alan Ağı)**: Ülkeleri, kıtaları veya tüm dünyayı kapsayan, milyonlarca bilgisayarı birbirine bağlayan büyük ağ (İnternet gibi).
- **Switch (Anahtar)**: Bilgisayarların kablolu veya kablosuz olarak birbirine bağlanıp bir ağ oluşturmasını sağlayan, birden fazla porta sahip merkezi cihaz.
- **Gateway (Ağ Geçidi)**: Yerel bir ağın internet gibi başka bir geniş ağa bağlanmasını sağlayan modem ve router birleşimi cihaz.
- **Subnet (Subnetwork / Alt Ağ)**: Daha büyük bir ağın yönetim, güvenlik ve performans amacıyla bölümlere ayrılmış küçük versiyonu.
- **Router (Yönlendirici / Yöneltici)**: Farklı ağları veya subnet'leri birbirine bağlayan ve aralarındaki ağ trafiğini yöneten cihaz.
- **Subnetting**: Bir ağın daha küçük alt ağlara (subnet) bölünmesi işlemi.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** **LAN** ve **WAN** arasındaki temel fark nedir?
   **Cevap:** **LAN** (Local Area Network), ev veya bina gibi küçük ve sınırlı bir alanda kurulan özel bir ağdır. **WAN** (Wide Area Network) ise ülkeleri ve tüm dünyayı kapsayan, milyonlarca bilgisayarı birbirine bağlayan çok daha geniş coğrafi alana sahip bir ağdır (örneğin internet).
2. **Soru:** Bir işletme ağını neden departmanlara göre bölmek (**subnetting**) ister?
   **Cevap:** İşletmeler yönetilebilirlik (**manageability**), güvenlik (**security**) ve performans artışı/yayın trafiğinin kontrolü (**improve performance**) amacıyla ağlarını subnet'lere bölerler.
3. **Soru:** Farklı iki alt ağ (subnet) arasında ağ trafiğini ayıran ve yönlendiren cihazın adı nedir?
   **Cevap:** **Router** (Yönlendirici).
4. **Soru:** Bilgisayarların bir **LAN** içinde birbirine bağlanmasını sağlayan merkezi portlu cihaz nedir?
   **Cevap:** **Switch** (Anahtar).

## 🚀 Sonraki Adımlar ve Tavsiyeler
- Ağ topolojileri (Ağ topolojileri ve mimarileri) üzerine okumalar yapın.
- IP adresleme ve alt ağ maskeleri (subnet mask) mantığını araştırarak subnetting hesaplamalarını inceleyin.
- Temel ağ donanımları olan switch ve router'ların OSI modeli üzerindeki katmanlarını ve çalışma prensiplerini gözden geçirin.
