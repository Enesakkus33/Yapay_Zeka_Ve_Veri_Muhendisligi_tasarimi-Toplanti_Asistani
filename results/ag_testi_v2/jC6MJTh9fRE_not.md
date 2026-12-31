# VLAN Explained

## 🎯 Genel Özet
Bu ders, **Sanal Yerel Alan Ağı (Virtual Local Area Network - VLAN)** kavramını, amacını ve çalışma mantığını açıklamaktadır. Bilgisayar, sunucu ve ağ cihazlarının fiziksel konumlarından bağımsız olarak mantıksal bir şekilde gruplandırılmasını sağlayan VLAN teknolojisi; gelişmiş güvenlik, trafik yönetimi ve ağ basitleştirmesi gibi temel avantajlar sunmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. VLAN Nedir ve Amacı Nedir?
2. Örnek Senaryo: Bölümlere Ayrılmış Ağ Yapısı
3. VLAN Uygulama ve Mantıksal Ayırma Yöntemi
4. Trafik Yönetimi ve Yayın Alanları (Broadcast Domains)

## 📦 Kapsamlı Notlar ve Açıklamalar

### 1. VLAN Nedir ve Amacı Nedir?
* **VLAN (Virtual Local Area Network)**, bilgisayarların, sunucuların ve diğer ağ cihazlarının fiziksel konumlarından bağımsız olarak mantıksal bir şekilde birbirine bağlandığı bir yerel alan ağıdır (**local area network**).
* Cihazlar farklı yerlerde dağınık halde bulunsa bile, bir VLAN onları ayrı sanal ağlar halinde mantıksal olarak gruplayabilir.
* **VLAN oluşturmanın temel amaçları şunlardır:**
  * Gelişmiş güvenlik (**improved security**)
  * Trafik yönetimi (**traffic management**)
  * Ağı daha basit hale getirmek (**make a network simpler**)

### 2. Örnek Senaryo: Bölümlere Ayrılmış Ağ Yapısı
* Üç katlı bir ofis binası örneği ele alınmıştır. Bu binada farklı departmanlara ait bilgisayarlar aynı katta birbiriyle karışık durmaktadır:
  * **Kırmızı bilgisayarlar**: Muhasebe departmanı (**accounting department**)
  * **Mavi bilgisayarlar**: Sevkiyat departmanı (**shipping department**)
  * **Yeşil bilgisayarlar**: Destek departmanı (**support department**)
* Bu bilgisayarların tümü aynı switch'e (anahtar) bağlıdır ve böylece aynı yerel alan ağı (LAN) segmenti üzerinde yer alırlar.
* Tüm ağ yayın trafiği (**network broadcast traffic**) diğer departmanlarla karışır ve departmanlar birbirlerinin ağ trafiğini görür.
* Bir ağ yöneticisi olarak, muhasebe departmanının destek departmanından, desteğin sevkiyattan trafik görmemesi için bu yayın trafiğini ayırmak istediğinizde, bilgisayarları fiziksel olarak taşımak ve ek ağ donanımı/kablolama yapmak zahmetli ve gereksiz bir iştir.

### 3. VLAN Uygulama ve Mantıksal Ayırma Yöntemi
* Fiziksel taşıma yapmak yerine, VLAN özellikli bir switch üzerinde VLAN'lar oluşturarak ağ yayın trafiğini mantıksal olarak ayırmak daha kolaydır.
* Örnek senaryoda üç farklı departman için üç adet VLAN oluşturulmuştur:
  * Muhasebe departmanı için VLAN
  * Destek departmanı için VLAN
  * Sevkiyat departmanı için VLAN
* VLAN'lar uygulandıktan sonra üç departman arasındaki trafik izole edilir. Cihazlar aynı kablolama ve switch'i paylaşmasına rağmen, diğer departmanların oluşturduğu trafiği görmezler, yalnızca kendi ağ trafiklerini görürler.
* Bu işlem, switch üzerinde belirli portların atanması ve bu portların belirli bir VLAN'a tahsis edilmesiyle gerçekleştirilir:
  * Destek departmanına ait tüm bilgisayarlar switch üzerindeki ilgili portlara takılır.
  * Muhasebe departmanı için switch üzerinde başka bir port seti belirlenir ve bir VLAN oluşturulur.
  * Sevkiyat departmanı için de switch üzerinde ayrı bir port seti belirlenerek bir başka VLAN oluşturulur.

### 4. Trafik Yönetimi ve Yayın Alanları (Broadcast Domains)
* VLAN oluşturmanın ana nedenlerinden biri **trafik yönetimi**dir.
* Bir yerel alan ağı büyüdükçe ve daha fazla ağ cihazı eklendiğinde, yayınların (**broadcasts**) sıklığı artar ve ağ verilerle yoğun bir şekilde tıkanır (**heavily congested**).
* Ağı daha küçük yayın alanlarına (**broadcast domains**) bölen VLAN'lar oluşturmak, yayın trafiğini hafifletmeye yardımcı olur.

## ⚡ Anahtar Kavramlar Sözlüğü
* **VLAN (Virtual Local Area Network - Sanal Yerel Alan Ağı):** Bilgisayar, sunucu ve ağ cihazlarının fiziksel konumlarından bağımsız olarak mantıksal olarak bağlandığı yerel alan ağı.
* **LAN (Local Area Network - Yerel Alan Ağı):** Cihazların aynı coğrafi segmentte bağlandığı yerel ağ.
* **Switch (Anahtar):** Cihazları birbirine bağlayan ve VLAN port atamalarının yapıldığı ağ donanımı.
* **Broadcast Traffic (Yayın Trafiği):** Ağdaki tüm cihazlara iletilen ağ trafiği.
* **Broadcast Domains (Yayın Alanları):** Bir ağda yayın trafiğinin ulaştığı sınır veya alan.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** VLAN kısaltmasının açılımı nedir ve temel tanımı nasıldır?
   * **Cevap:** VLAN, Virtual Local Area Network (Sanal Yerel Alan Ağı) anlamına gelir. Cihazların fiziksel konumlarından bağımsız olarak mantıksal bir şekilde bağlandığı bir yerel alan ağıdır.
2. **Soru:** VLAN kullanımının temel amaçları nelerdir?
   * **Cevap:** Gelişmiş güvenlik, trafik yönetimi ve ağı daha basit hale getirmektir.
3. **Soru:** Bir switch üzerinde VLAN'lar fiziksel olarak ayrı cihazları taşımadan nasıl oluşturulur?
   * **Cevap:** Switch üzerindeki belirli portlar özel olarak belirlenir ve bu portlar belirli bir VLAN'a atanarak yapılır.
4. **Soru:** Ağ büyüdükçe VLAN oluşturmak yayın trafiğini (broadcast traffic) nasıl etkiler?
   * **Cevap:** Ağı daha küçük yayın alanlarına (broadcast domains) bölerek yayın trafiğini hafifletmeye yardımcı olur ve ağın veri nedeniyle aşırı tıkanmasını engeller.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* VLAN konseptini pekiştirmek için ağ switch'leri üzerindeki port tabanlı VLAN (Port-based VLAN) yapılandırmalarını inceleyin.
* Yayın trafiği (broadcast traffic) ve yayın alanları (broadcast domains) kavramlarının OSI modeli içerisindeki yerini gözden geçirin.
