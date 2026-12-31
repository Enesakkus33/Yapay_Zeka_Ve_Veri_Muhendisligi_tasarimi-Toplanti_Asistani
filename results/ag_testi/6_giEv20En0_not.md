# Subnets vs VLANs

## 🎯 Genel Özet
Bu videoda alt ağlar (**subnets**) ve sanal yerel alan ağları (**VLANs**) arasındaki farklar ele alınmaktadır. Her iki yöntem de bir ağı daha küçük ağlara bölmek amacıyla kullanılmakta olup, temel hedefleri ağ performansını artırmak, güvenlik sağlamak ve ağ yönetimini kolaylaştırmaktır. Ancak alt ağlar bu işlemi fiziksel olarak yaparken, VLAN'ler sanal olarak gerçekleştirmektedir.

## 🗂️ İşlenen Ana Başlıklar
1. Alt Ağlar ve Sanal Yerel Alan Ağlarına Giriş
2. Alt Ağlar (Subnets)
3. VLAN (Virtual Local Area Network - Sanal Yerel Alan Ağları)

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. Alt Ağlar ve Sanal Yerel Alan Ağlarına Giriş
* Hem **subnets** (alt ağlar) hem de **VLANs** (sanal yerel alan ağları) aynı işlevi görür; bir ağı daha küçük ağlara ayırmak veya parçalamak için kullanılırlar.
* Bu ayrımın yapılmasındaki temel nedenler şunlardır:
  * Ağı daha iyi performans gösterir hale getirmek (**Improve performance**)
  * Ağa güvenlik eklemek (**Security**)
  * Ağı daha yönetilebilir kılmak (**Manageability**)
* Ancak alt ağlar ve VLAN'ler bu hedeflere farklı yöntemlerle ulaşır: Alt ağlar ağları **fiziksel** olarak, VLAN'ler ise **sanal** olarak ayırır.

### 2. Alt Ağlar (Subnets)
* **Subnet**, alt ağ anlamına gelen *subnetwork* kelimesinin kısaltmasıdır ve daha büyük bir ağ içindeki daha küçük bir ağı ifade eder.
* Alt ağlar **routers** (yönlendiriciler) kullanılarak oluşturulur.
* Küçük bir yerel alan ağında bilgisayarlar bir **switch** (anahtarlama cihazı) üzerinden bağlanır. Bilgisayarlar diğer bilgisayarlarla iletişim kurmak istediklerinde tüm ağ üzerinden bir **broadcast** (yayın) gönderir ve bu yayını switch'e bağlı her bilgisayar alır; bu durum **broadcast domain** (yayın alanı) olarak bilinir.
* Küçük ağlarda bu bir sorun yaratmazken, işletme büyüdükçe ve bilgisayar sayısı arttıkça yayın trafiği artar, ağı veriyle doldurarak potansiyel bir yavaşlamaya yol açar.
* Bu sorunu önlemenin bir yolu **subnetting** (alt ağ oluşturma) yapmaktır. Alt ağlar, ağın yönlendiriciler kullanılarak fiziksel olarak daha küçük ağlara bölünmesini sağlar. Yayınlar yönlendiricileri aşmaz, yalnızca bir ağ içinde kalır; böylece aşırı trafik sorunu hafifletilir ve her alt ağın diğer ağlarla karışmayan kendi yayın alanı oluşur.
* Ağları ayırmanın bir diğer nedeni de **security** (güvenlik) sağlamaktır. Örneğin, Satış (Sales), Bilgi İşlem (IT) ve Servis (Service) olmak üzere üç departmanı ve her departmanda hassas veriler içeren sunucuları olan bir işletmede, tüm cihazlar tek bir büyük ağda bağlıysa herkes diğer departmanlardaki tüm bilgisayar ve sunucuları görebilir. Ağ yöneticisinin departmanlar arasındaki ağ trafiğini izole etmesi gerekir. Yönetici, yönlendiricileri kullanarak ağı üç alt ağa bölebilir, böylece her departman kendi ağına sahip olur ve yalnızca kendi cihazlarını görebilir.

### 3. VLAN (Virtual Local Area Network - Sanal Yerel Alan Ağları)
* **VLAN** (Virtual Local Area Network - Sanal Yerel Alan Ağları), bir ağı tıpkı alt ağlar gibi böler ve ayırır ancak bunu **sanal** olarak yapar.
* VLAN'ler, **VLAN enabled switch** (VLAN destekli switch) üzerinde oluşturulur.
* VLAN switch üzerindeki portlar, yönlendirici kullanmadan ağ trafiğini ayırmak için yapılandırılabilir.
* Üç departman örneğine geri dönersek; ağı departmanlara göre ayırmak için bilgisayarları ve kabloları hareket ettirmeye veya ek yönlendiriciler eklemeye gerek yoktur. Yapılması gereken tek şey switch üzerinde üç VLAN yapılandırmaktır:
  * Satış departmanı için switch üzerinde dört port yapılandırılır ve buna **VLAN 1** denir; satış departmanının tüm cihazları bu portlara takılır.
  * Servis departmanı için dört port yapılandırılır ve buna **VLAN 2** denir; servis departmanının cihazları bu portlara takılır.
  * Bilgi İşlem (IT) departmanı için dört port yapılandırılır ve buna **VLAN 3** denir; IT departmanının cihazları bu portlara takılır.
* Bu işlem tamamlandığında ortada 3 ayrı yayın alanına sahip 3 ayrı ağ bulunur. Her departman yalnızca kendi ağ trafiğini ve kendi cihazlarını görür.
* Bu nedenle VLAN'ler, yönlendirici, güvenlik duvarı, kablo eklemeden, ekipman taşımadan veya IP adreslerini yapılandırmadan ağları sanal olarak ayırabilmeleri sayesinde orta ve büyük ölçekli işletmeler arasında çok popülerdir.

## ⚡ Anahtar Kavramlar Sözlüğü
* **Subnet (Subnetwork):** Daha büyük bir ağ içindeki daha küçük ağ; yönlendiriciler kullanılarak fiziksel olarak oluşturulur.
* **VLAN (Virtual Local Area Network):** Bir ağı yönlendirici kullanmadan, VLAN destekli switch'ler üzerinde sanal olarak ayıran yapı.
* **Broadcast:** Bir ağdaki tüm cihazlara aynı anda gönderilen veri yayını.
* **Broadcast Domain:** Bir yayın mesajının ulaştığı ağ alanı.
* **Router (Yönlendirici):** Ağları birbirine bağlayan ve yayınların geçişini engelleyerek fiziksel alt ağlar oluşturan cihaz.
* **Switch:** Yerel ağdaki cihazları birbirine bağlayan donanım birimi.
* **Subnetting:** Bir ağın alt ağlara bölünmesi işlemi.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Subnet ve VLAN arasındaki temel fark nedir?
   **Cevap:** Subnetler (alt ağlar) ağları fiziksel olarak yönlendiriciler vasıtasıyla ayırırken, VLAN'ler ağları VLAN destekli switch'ler üzerinde sanal olarak ayırır.
2. **Soru:** Bir ağın alt ağlara veya VLAN'lere bölünmesinin üç temel nedeni nedir?
   **Cevap:** Performansı artırmak (improve performance), güvenliği sağlamak (security) ve ağ yönetimini kolaylaştırmak (manageability).
3. **Soru:** Alt ağlar (subnets) hangi ağ cihazı kullanılarak oluşturulur?
   **Cevap:** Yönlendiriciler (**routers**).
4. **Soru:** Orta ve büyük ölçekli işletmelerin VLAN'leri tercih etmesinin ardındaki en önemli avantajlar nelerdir?
   **Cevap:** Ek yönlendirici, güvenlik duvarı, kablo eklemeye, fiziksel ekipman taşımaya veya IP adreslerini yeniden yapılandırmaya gerek kalmadan ağ trafiğinin sanal olarak ayrılabilmesini sağlamasıdır.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Küçük bir ev tipi VLAN switch edinerek farklı VLAN yapılandırmalarını bizzat test edebilir ve pratik yapabilirsiniz.
* Yayın alanlarının (**broadcast domains**) yönlendiriciler ve switch portları ile nasıl sınırlandırıldığını ağ simülasyon araçları üzerinden inceleyebilirsiniz.
