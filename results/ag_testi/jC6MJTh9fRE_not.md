# VLAN Explained

## 🎯 Genel Özet
Bu ders notu, bilgisayarların, sunucuların ve diğer ağ cihazlarının fiziksel konumlarından bağımsız olarak mantıksal olarak birbirine bağlanmasını sağlayan **sanal yerel alan ağı (Virtual Local Area Network - VLAN)** teknolojisini açıklamaktadır. VLAN'ların kullanım amaçları, güvenlik, trafik yönetimi ve ağın basitleştirilmesi olarak özetlenmekte; ayrıca bir ofis binası örneği üzerinden departman trafiğinin nasıl izole edildiği detaylandırılmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. VLAN Tanımı ve Temel Amacı
2. Fiziksel Ağ Yapısının Zorlukları ve Örnek Senaryo
3. VLAN'lar ile Ağ Trafiğinin Ayrılması ve Uygulanması
4. Trafik Yönetimi ve Yayın Etki Alanları (Broadcast Domains)

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. VLAN Tanımı ve Temel Amacı
**VLAN** (**Virtual Local Area Network**), bilgisayarların, sunucuların ve diğer ağ cihazlarının fiziksel konumlarından bağımsız olarak mantıksal olarak bağlandığı bir **yerel alan ağı (local area network)** türüdür. Bu cihazlar farklı yerlere dağılmış olsa bile, bir **VLAN** onları ayrı sanal ağlar halinde mantıksal olarak gruplayabilir. 

Bir **VLAN** oluşturmanın amaçları şunlardır:
* İyileştirilmiş güvenlik (**improved security**)
* Trafik yönetimi (**traffic management**)
* Ağı daha basit hale getirmek (**make a network simpler**)

### 2. Fiziksel Ağ Yapısının Zorlukları ve Örnek Senaryo
Üç katlı bir ofis binası örneği ele alınmıştır. Bu binada farklı departmanlara ait bilgisayarlar aynı katta birbiriyle karışık halde bulunmaktadır:
* **Kırmızı bilgisayarlar**: Muhasebe departmanı (**accounting department**)
* **Mavi bilgisayarlar**: Sevkiyat departmanı (**shipping department**)
* **Yeşil bilgisayarlar**: Destek departmanı (**support department**)

Bu bilgisayarların tümü bir **switch**'e bağlıdır, yani hepsi yerel alan ağındaki (**local area network or LAN**) tek bir segment üzerindedir. Sonuç olarak, tüm ağ yayın trafiği (**network broadcast traffic**) diğer departmanlarla karışır ve departmanlar birbirlerinin ağ trafiğini görür.

Ağ yöneticisi olarak bu yayın trafiğini ayırmak istendiğinde (örneğin muhasebe destek trafiğini görmemeli, destek sevkiyat trafiğini görmemeli vb.), aynı departmana ait bilgisayarları fiziksel olarak taşımak ve bunları aynı kata koyup ekstra ağ donanımı ve kablolama yapmak bir zahmet ve gereksiz iş yüküdür.

### 3. VLAN'lar ile Ağ Trafiğinin Ayrılması ve Uygulanması
Fiziksel taşıma zahmetine katlanmak yerine, **VLAN** yetenekli bir **switch** (**VLAN capable switch**) üzerinde **VLAN**'lar oluşturarak birkaç sanal ağ mantıksal olarak yaratılabilir ve ağ yayın trafiği ayrılabilir.

Örnek senaryoda üç farklı departman için üç **VLAN** oluşturulur:
* Muhasebe departmanı için bir **VLAN**
* Destek departmanı için bir **VLAN**
* Sevkiyat departmanı için bir **VLAN**

**VLAN**'lar uygulandıktan sonra üç departman arasındaki trafik izole edilir. Farklı departmanlardaki tüm bilgisayarlar aynı kablolamayı ve **switch**'i paylaşsa bile, diğer departmanlar tarafından oluşturulan hiçbir trafiği görmezler; yalnızca kendi ağ trafiklerini görürler.

Bu işlem, **switch** üzerindeki belirli **port**'ların belirlenmesi ve bu **port**'ların belirli bir **VLAN**'a atanmasıyla gerçekleştirilir:
* **Switch** üzerinde destek departmanı için bir **VLAN** oluşturulur ve destek departmanına ait tüm bilgisayarlar bu **port**'lara takılır.
* Ardından **switch** üzerinde başka bir **port** seti belirlenerek muhasebe departmanı için başka bir **VLAN** oluşturulur.
* Son olarak, sevkiyat departmanındaki başka bir **VLAN** için **switch** üzerinde başka bir **port** seti belirlenir.

### 4. Trafik Yönetimi ve Yayın Etki Alanları (Broadcast Domains)
**VLAN** oluşturmanın ana nedenlerinden biri trafik yönetimidir. Bir yerel alan ağı büyüdükçe ve daha fazla ağ cihazı eklendikçe, yayınların (**broadcasts**) sıklığı artar ve ağ verilerle yoğun bir şekilde sıkışır (**heavily congested with data**).

Ağı daha küçük yayın etki alanlarına (**smaller broadcast domains**) bölen **VLAN**'lar oluşturmak, yayın trafiğini hafifletmeye yardımcı olur.

---

## ⚡ Anahtar Kavramlar Sözlüğü
* **VLAN (Virtual Local Area Network - Sanal Yerel Alan Ağı):** Bilgisayarların, sunucuların ve diğer ağ cihazlarının fiziksel konumlarından bağımsız olarak mantıksal olarak bağlandığı yerel alan ağı.
* **LAN (Local Area Network - Yerel Alan Ağı):** Cihazları birbirine bağlayan yerel bilgisayar ağı.
* **Switch:** Cihazları bir ağ üzerinde birbirine bağlayan ve VLAN yapılandırmasına olanak tanıyan ağ donanımı.
* **Port:** Switch üzerinde cihazların kablolarıyla bağlandığı fiziksel giriş noktası.
* **Network Broadcast Traffic (Ağ Yayın Trafiği):** Ağdaki tüm cihazlara gönderilen veri trafiği.
* **Broadcast Domains (Yayın Etki Alanları):** Bir ağ paketinin yayın yoluyla erişebileceği mantıksal alan.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** VLAN nedir ve cihazların fiziksel konumuyla nasıl bir ilişkisi vardır?
   * **Cevap:** VLAN, bilgisayarlar, sunucular ve diğer ağ cihazlarının fiziksel konumlarından bağımsız olarak mantıksal olarak bağlandığı bir yerel alan ağıdır. Cihazlar farklı yerlerde dağınık olsa bile bir VLAN onları ayrı sanal ağlar halinde mantıksal olarak gruplayabilir.
2. **Soru:** Bir ağda VLAN oluşturulmasının temel amaçları nelerdir?
   * **Cevap:** İyileştirilmiş güvenlik, trafik yönetimi ve ağı daha basit hale getirmektir.
3. **Soru:** VLAN'lar switch üzerinde pratik olarak nasıl yapılandırılır?
   * **Cevap:** Switch üzerindeki belirli portlar atanarak ve bu portlar belirli bir VLAN'a yönlendirilerek oluşturulur. Örneğin, bir departmanın bilgisayarları o departman için ayrılmış portlara takılır.
4. **Soru:** Ağlar büyüdüğünde yayın trafiği (broadcast traffic) neden bir sorun haline gelir ve VLAN bu sorunu nasıl çözer?
   * **Cevap:** Ağ büyüdükçe yayınların sıklığı artar ve ağ verilerle yoğun bir şekilde sıkışır. VLAN'lar ağı daha küçük yayın etki alanlarına bölerek bu yayın trafiğini hafifletmeye yardımcı olur.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Bir ağ switch'i üzerinde port tabanlı VLAN (Port-based VLAN) yapılandırmasının mantığını pekiştirin.
* Farklı departmanların neden fiziksel olarak taşınmak yerine mantıksal olarak ayrılması gerektiğinin maliyet ve yönetim avantajlarını inceleyin.
* Yayın etki alanlarının (broadcast domains) ağ performansı üzerindeki etkilerini araştırın.
