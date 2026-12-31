# Subnets vs VLANs

## 🎯 Genel Özet
Bu videoda, alt ağların (**subnets**) ve sanal yerel ağların (**VLANs - Virtual Local Area Networks**) farkları ele alınmaktadır. Her iki yöntemin de temel amacı, bir ağı daha küçük ağlara bölerek performansı artırmak, güvenliği sağlamak ve ağı daha yönetilebilir kılmaktır; ancak alt ağlar bu işlemi fiziksel olarak router'lar (yönlendiriciler) aracılığıyla yaparken, VLAN'ler sanal olarak switch (anahtar) portları üzerinden gerçekleştirir.

## 🗂️ İşlenen Ana Başlıklar
1. Alt Ağlar ve Sanal Yerel Ağların Ortak Amaçları
2. Alt Ağların (Subnets) Tanımı ve Çalışma Prensibi
3. Güvenlik Amacıyla Alt Ağ Kullanımı
4. Sanal Yerel Ağların (VLANs) Tanımı ve Çalışma Prensibi
5. İşletmelerde VLAN Kullanımının Avantajları

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. Alt Ağlar ve Sanal Yerel Ağların Ortak Amaçları
Alt ağlar ve VLAN'ler aynı işlevi yerine getirir; her ikisi de bir ağı daha küçük ağlara ayırmak veya parçalamak için kullanılır. Bu ayrımın temel üç nedeni şunlardır:
* Ağı daha iyi performanslı hale getirmek
* Ağa güvenlik eklemek
* Ağı daha yönetilebilir kılmak

### 2. Alt Ağların (Subnets) Tanımı ve Çalışma Prensibi
**Subnet**, **subnetwork** (alt ağ) kelimesinin kısaltmasıdır ve daha büyük bir ağ içindeki daha küçük bir ağ anlamına gelir. Alt ağlar, **router**'lar (yönlendiriciler) kullanılarak oluşturulur.
* Küçük bir yerel ağda bilgisayarlar bir **switch**'e bağlıdır.
* Bir bilgisayar diğeriyle iletişim kurmak istediğinde tüm ağa bir **broadcast** (yayın) gönderir ve bağlı olan her bilgisayar bu yayını alır. Bu alan **broadcast domain** (yayın alanı) olarak adlandırılır.
* Küçük ağlarda bu bir sorun yaratmaz ancak işletme büyüyüp bilgisayar sayısı arttığında broadcast trafiği artar, ağı verilerle doldurur ve potansiyel bir yavaşlamaya neden olur.
* Bu sorunu önlemenin yolu ağları **subnetting** (alt ağ oluşturma) yaparak bölmektir.
* Router'lar kullanılarak ağ fiziksel olarak küçük ağlara ayrılır. Bu sayede aşırı trafik sorunu giderilir çünkü **broadcast**'ler router'ları geçemez; yayınlar yalnızca ağın içinde kalır. Her alt ağın kendi **broadcast domain**'i vardır ve diğer ağlarla etkileşime girmez.

### 3. Güvenlik Amacıyla Alt Ağ Kullanımı
Ağların ayrılmasının bir diğer nedeni de **güvenlik**tir. 
* Örneğin, bir işletmenin Sales (Satış), IT (Bilgi İşlem) ve Service (Servis) olmak üzere üç departmanı olduğunu ve her birinde hiç kimsenin erişmemesi gereken hassas veriler içeren sunucular bulunduğunu varsayalım.
* Ağ tek bir büyük ağ olarak tutulursa, tüm departmanlardaki herkes diğerlerindeki bilgisayar ve sunucuları görebilir.
* Ağ yöneticisi, departmanlar arasındaki ağ trafiğini izole etmelidir (örneğin IT departmanı service trafiğini görmemelidir).
* Yönetici, router'lar kullanarak bu ağı üç alt ağa bölebilir, böylece her departmanın kendi ağı olur. Trafik kendi ağında kalır ve departmanlar yalnızca kendi cihazlarını görebilir.

### 4. Sanal Yerel Ağların (VLANs) Tanımı ve Çalışma Prensibi
Bir **VLAN** (**Virtual Local Area Network** - Sanal Yerel Ağ) da aynı işi yapar; ağı parçalara ayırır ve ayrı ağlar oluşturur, ancak bunu **sanal olarak** yapar.
* VLAN'ler, **VLAN enabled switch** (VLAN destekli switch) üzerinde oluşturulur.
* Switch üzerindeki portlar, router kullanmadan ağ trafiğini ayırmak için yapılandırılabilir.
* Üç departman örneğine dönecek olursak; ağı departmanlara göre ayırmak için bilgisayarları ve kabloları hareket ettirmeye veya ek router'lar eklemeye gerek yoktur. Yapılması gereken tek şey switch üzerinde üç VLAN yapılandırmaktır.
* Örneğin, switch üzerinde Sales departmanı için 4 port yapılandırılır ve buna **VLAN 1** denir; Sales cihazları bu portlara takılır. Service departmanı için 4 port yapılandırılır (**VLAN 2** denir) ve cihazlar buraya takılır. IT departmanı için 4 port yapılandırılır (**VLAN 3** denir) ve cihazlar buraya bağlanır.
* Bu işlem tamamlandığında, 3 ayrı **broadcast domain**'ine sahip 3 ayrı ağ elde edilmiş olur. Her departman kendi ağ trafiğini ve cihazlarını görür.

### 5. İşletmelerde VLAN Kullanımının Avantajları
VLAN'ler orta ve büyük ölçekli işletmeler arasında çok popülerdir çünkü:
* Router, güvenlik duvarı (firewall), kablo eklemeden, ekipmanları yerleştirmeden veya IP adreslerini yeniden yapılandırmadan ağları ayırabilirler.
* Ağları tamamen **sanal olarak** ayırma imkanı sunarlar.

## ⚡ Anahtar Kavramlar Sözlüğü
* **Subnet (Subnetwork):** Daha büyük bir ağ içerisindeki daha küçük ağ, alt ağ.
* **VLAN (Virtual Local Area Network):** Fiziksel değişiklik yapmadan, switch portları üzerinden sanal olarak oluşturulan yerel alan ağı.
* **Router (Yönlendirici):** Ağlar arasında veri yönlendirmesi yapan ve broadcast trafiğinin geçişini engelleyen fiziksel ağ cihazı.
* **Switch (Anahtar):** Cihazları yerel ağda birbirine bağlayan ağ bileşeni.
* **Broadcast:** Ağdaki tüm cihazlara aynı anda gönderilen veri yayını.
* **Broadcast Domain:** Bir ağda broadcast mesajlarının ulaştığı sınır veya alan.
* **Subnetting:** Bir ağın daha küçük alt ağlara bölünmesi işlemi.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Subnet ile VLAN arasındaki temel fark nedir?
   * **Cevap:** Subnetler ağları **fiziksel olarak** ve router'lar aracılığıyla ayırırken, VLAN'ler ağları **sanal olarak** VLAN destekli switch portları üzerinden ayırır.
2. **Soru:** Bir ağın alt ağlara veya VLAN'lere bölünmesinin temel üç nedeni nedir?
   * **Cevap:** Performansı artırmak, güvenliği sağlamak ve ağı daha yönetilebilir kılmak.
3. **Soru:** Aşırı broadcast trafiğinin bir ağda yavaşlamaya yol açmasını engellemek için router'lar nasıl bir rol oynar?
   * **Cevap:** Broadcast'ler router'ları geçemez; yalnızca bulundukları ağın içinde (broadcast domain) kalırlar, bu sayede diğer ağların performansını olumsuz etkilemezler.
4. **Soru:** Orta ve büyük ölçekli işletmeler neden VLAN kullanımını tercih eder?
   * **Cevap:** Yeni router, kablo, firewall eklemeden veya fiziksel ekipmanları ve IP adreslerini değiştirmeden ağları sanal olarak kolayca ayırabildikleri için.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Ev veya laboratuvar ortamında kullanılabilen ucuz bir **VLAN switch** edinerek bizzat port yapılandırması deneyimi yaşayın.
* Farklı departman senaryoları kurgulayarak hangi portların hangi VLAN'lere atanması gerektiğini kağıt üzerinde veya simülatörlerde (örneğin Cisco Packet Tracer) test edin.
* Broadcast domain ve router sınırlarının mantığını IP adresleme mantığıyla birlikte inceleyin.
