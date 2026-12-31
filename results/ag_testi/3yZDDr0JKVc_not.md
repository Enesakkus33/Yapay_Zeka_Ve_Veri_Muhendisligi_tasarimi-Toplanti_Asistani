# NAS vs SAN - Network Attached Storage vs Storage Area Network

## 🎯 Genel Özet
Bu videonun amacı, NAS (**Network Attached Storage**) ve SAN (**Storage Area Network**) sistemleri arasındaki farkları açıklamaktır. Konuşmada her iki depolama çözümünün tanımı, nasıl çalıştığı, kullanım alanları, avantajları ve dezavantajları detaylı bir şekilde ele alınmıştır.

## 🗂️ İşlenen Ana Başlıklar
1. NAS (Network Attached Storage) Nedir?
2. SAN (Storage Area Network) Nedir?
3. SAN Teknolojisi, Bağlantı Türleri ve Maliyet / Kullanım Alanları

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. NAS (Network Attached Storage) Nedir?
* **NAS (Network Attached Storage)**, verilerin merkezi bir konumda depolanmasını sağlayan ve ağ üzerindeki tüm cihazlar tarafından erişilebilmesine imkan tanıyan bir depolama cihazıdır.
* Tek amacı veri depolamak olan bu cihazlar başka herhangi bir işlem yapmaz.
* Genellikle yedeklilik için **RAID (Redundant Array of Independent Disks)** konfigürasyonuna sahip birden fazla sabit disk barındıran bir kutu şeklindedir.
* Verilerin bir ağ üzerinden erişilebilmesi için doğrudan bir switch veya router'a (yönlendiriciye) bağlanan bir **network interface card (ağ arabirim kartı)** içerir.
* Ağ üzerindeki masaüstü bilgisayarlar, dizüstü bilgisayarlar ve sunucular tarafından paylaşılan bir sürücü (shared drive) olarak erişilebilir.
* Tipik olarak evlerde ve küçük ile orta ölçekli işletmelerde (small to medium-sized businesses) kullanılır.
* **Dezavantaj:** Tek bir hata noktasına (**single point of failure**) sahiptir. Örneğin, NAS'ın güç kaynağı gibi bir bileşeni arızalanırsa, diğer tüm cihazlar verilerine erişemez hale gelir.
* *Ekran İçeriği Özetleri:* Ağ üzerinde veri depolamak için merkezi depolama cihazıdır, RAID konfigürasyonunda çoklu sabit diskler barındırır, ağ üzerindeki switch veya router'a doğrudan bağlanır, evlerde ve küçük-orta ölçekli işletmelerde kullanılır.

### 2. SAN (Storage Area Network) Nedir?
* **SAN (Storage Area Network)**, büyük miktarda veriyi depolayan ve bu verilere erişim sağlayan özel, yüksek hızlı bir ağdır. Temelde veri depolama için kullanılan adanmış bir ağdır (dedicated network).
* Bu ağ; birden fazla disk dizisi (disk arrays), switch ve sunucudan oluşur.
* Birden fazla cihaza sahip olduğu için **fault tolerant (hata toleranslı)** bir yapıdadır ve veriler birkaç disk dizisi arasında paylaşılır. 
* Bu sayede bir switch, disk dizisi veya sunucu çökse bile verilere hala erişilebilir.
* Bir sunucu SAN üzerindeki veriye eriştiğinde, işletim sistemleri tarafından paylaşılan bir ağ sürücüsü olarak değil, **lokal olarak bağlı bir sabit disk (local hard drive)** gibi algılanır ve erişilir.
* Ağ kesintisi yaşanmadan ek depolama alanı kolayca eklenebildiği için **highly scalable (yüksek oranda ölçeklenebilir)** bir yapıdadır.
* *Ekran İçeriği Özetleri:* Büyük miktarda veriyi depolayan ve erişim sağlayan özel, yüksek hızlı ağdır; SAN'lar hata toleranslıdır ve veri birkaç disk dizisi arasında paylaşılır; sunucular bu verilere sanki yerel bir sabit sürücüymüş gibi erişir.

### 3. SAN Teknolojisi, Bağlantı Türleri ve Maliyet / Kullanım Alanları
* **Bağlantı ve Hız:** SAN, yüksek hızlı bir ağdır çünkü tüm cihazlar birbirine bağlıdır (**interconnected**). SAN'lar için standart olan **Fiber Channel** (Fiber Optik) kullanılarak birbirlerine bağlanırlar. **Fiber Channel**, 2 gigabit per second ile 128 gigabit per second arasında değişen hızlara sahiptir. Son derece hızlı ve aynı zamanda oldukça pahalıdır. Günümüzdeki SAN'ların çoğu Fiber Channel kullanır.
* **Alternatif:** Fiber Channel'a alternatif olarak bazı SAN'lar daha ucuz ancak Fiber Channel kadar hızlı olmayan **iSCSI** (Internet Small Computer System Interface) kullanır.
* **Ağ Trafiğinden Etkilenmeme:** SAN kullanılmasının ana nedenlerinden biri, yerel alan ağlarında (LAN) meydana gelebilecek darboğazlar (bottlenecks) gibi ağ trafiğinden etkilenmemeleridir. Bunun nedeni SAN'ların gerçek anlamda bir yerel alan ağının parçası olmaması, kendi başına ayrılmış (partitioned off) bir ağ olmasıdır.
* **Maliyet ve Kullanım:** SAN'lar ucuz değildir; maliyetleri çok yüksektir. Bu nedenle ağırlıklı olarak büyük şirketler ve büyük kuruluşlar tarafından kullanılırlar.
* *Ekran İçeriği Özetleri:* Fiber Channel kullanılarak birbirine bağlanır; 2 Gbit/s ile 128 Gbit/s arasında hızlar sunar; iSCSI (Internet Small Computer System Interface) Fiber Channel'a daha ucuz bir alternatiftir; yerel alan ağlarındaki darboğazlar gibi ağ trafiğinden etkilenmezler; ucuz değildirler ve mainly used by large companies (esas olarak büyük şirketler tarafından kullanılır).

## ⚡ Anahtar Kavramlar Sözlüğü
* **NAS (Network Attached Storage):** Evlerde ve küçük-orta ölçekli işletmelerde kullanılan, ağ üzerinden erişilen merkezi veri depolama cihazı.
* **SAN (Storage Area Network):** Büyük veri depolama için kullanılan, disk dizileri, switch ve sunuculardan oluşan özel, yüksek hızlı ve hata toleranslı ağ.
* **RAID (Redundant Array of Independent Disks):** Veri güvenliği (yedeklilik) sağlamak amacıyla birden fazla sabit diskin bir arada çalışmasını sağlayan konfigürasyon.
* **Single Point of Failure (Tek Hata Noktası):** Bir sistemde arızalandığında tüm sistemin veya servisin çalışmasını durduran bileşen veya nokta.
* **Fault Tolerant (Hata Toleranslı):** Bir bileşen arızalandığında bile çalışmaya devam edebilen sistem özelliği.
* **Fiber Channel:** SAN'larda cihazları birbirine bağlamak için kullanılan, 2 Gbps ile 128 Gbps arasında hız sunan fiber optik tabanlı standart.
* **iSCSI (Internet Small Computer System Interface):** Fiber Channel'a göre daha ucuz bir alternatif olan SAN bağlantı teknolojisi.
* **Bottleneck (Darboğaz):** Ağ trafiğinde veri akışını yavaştıran veya tıkayan nokta.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** NAS ve SAN arasındaki temel mimari fark nedir?
   * **Cevap:** NAS, ağ üzerinde paylaşılan bir sürücü olarak görünen tek bir depolama cihazıdır; SAN ise disk dizileri, switch ve sunuculardan oluşan, sunucular tarafından yerel bir disk gibi algılanan özel ve bağımsız bir yüksek hız ağıdır.
2. **Soru:** SAN sistemlerinin lokal alan ağı (LAN) trafiğinden etkilenmeme sebebi nedir?
   * **Cevap:** Çünkü SAN'lar yerel alan ağının bir parçası olmayıp, tamamen ayrı (partitioned off) bir ağ olarak yapılandırılmıştır.
3. **Soru:** SAN sistemlerinde cihazları birbirine bağlamak için kullanılan standart nedir ve hız aralığı nedir?
   * **Cevap:** **Fiber Channel** kullanılır ve hızları 2 gigabits per second ile 128 gigabits per second arasındadır.
4. **Soru:** NAS cihazlarının en büyük dezavantajı nedir?
   * **Cevap:** Tek bir hata noktasına (single point of failure) sahip olmasıdır; örneğin güç kaynağı gibi bir bileşen arızalandığında verilere erişilemez.
5. **Soru:** iSCSI teknolojisi ne amaçla kullanılır ve Fiber Channel'a göre durumu nedir?
   * **Cevap:** iSCSI, SAN sistemlerinde Fiber Channel'a ucuz bir alternatif olarak kullanılır ancak Fiber Channel kadar hızlı değildir.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* RAID seviyelerinin (RAID 0, RAID 1, RAID 5 vb.) çalışma mantığını ve NAS sistemlerindeki veri koruma rollerini inceleyin.
* Fiber Channel protokolü ile iSCSI protokolünün altyapı gereksinimleri (örn. kablolama, anahtarlama donanımları) açısından detaylı karşılaştırmalarını araştırın.
* Küçük bir işletme senaryosu için NAS kurulumunun maliyet ve yönetim açısından avantajlarını pratik vakalar üzerinden değerlendirin.
