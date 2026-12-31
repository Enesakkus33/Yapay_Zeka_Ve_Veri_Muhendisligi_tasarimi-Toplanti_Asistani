# NAS vs SAN - Network Attached Storage vs Storage Area Network

## 🎯 Genel Özet
Bu video, verilerin depolanması ve ağ üzerinden erişilmesi amacıyla kullanılan iki temel teknoloji olan NAS (**Network Attached Storage**) ve SAN (**Storage Area Network**) arasındaki farkları incelemektedir. Çalışmada sırasıyla NAS sistemlerinin tanımı, bileşenleri, kullanım alanları ve dezavantajları ele alınmakta, ardından SAN mimarisinin yapısı, hız özellikleri, bağlantı protokolleri ve avantajları detaylandırılmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. NAS (Network Attached Storage) Nedir?
2. SAN (Storage Area Network) Nedir?
3. Fiber Channel ve iSCSI Protokolleri
4. SAN Kullanım Nedenleri ve Maliyet Faktörü

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. NAS (Network Attached Storage) Nedir?
* **Ağ Bağlı Depolama (Network Attached Storage - NAS)**, verilerin merkezi bir konumda depolanmasını ve ağ üzerindeki tüm cihazlardan erişilebilmesini sağlayan bir depolama cihazıdır. Cihaz, veri depolama dışında başka bir işlem gerçekleştirmez.
* **Donanımsal ve Mimari Özellikler:** Tipik olarak yedekliliğin (redundancy) sağlanması amacıyla **RAID (Redundant Array of Independent Disks)** konfigürasyonuna sahip birden fazla sabit disk barındıran bir kutu formundadır. Ayrıca verilerin ağ üzerinden erişilebilmesi için doğrudan bir switch veya router'a bağlanan bir **ağ arayüz kartı (network interface card)** içerir.
* **Erişim ve Kullanım Alanları:** Ağa bağlandıktan sonra masaüstü bilgisayarlar, dizüstü bilgisayarlar ve sunucular tarafından paylaşılan bir sürücü (shared drive) olarak erişilebilir. Genellikle evlerde ve küçük ile orta ölçekli işletmelerde (small to medium-sized businesses) kullanılır.
* **Dezavantajlar:** NAS sistemlerinin en büyük dezavantajlarından biri **tek hata noktası (single point of failure)** içermesidir. Örneğin, NAS üzerindeki güç kaynağı gibi bir bileşen arızalandığında, diğer tüm cihazlar verilerine erişemez hale gelir.

### 2. SAN (Storage Area Network) Nedir?
* **Depolama Alanı Ağı (Storage Area Network - SAN)**, büyük miktarlarda veriyi depolayan ve bu verilere erişim sağlayan özel, yüksek hızlı bir ağdır. Temelde veri depolama için ayrılmış özel bir ağdır.
* **Bileşenler ve Hata Toleransı:** Bu ağ; birden fazla disk dizisi (disk arrays), switch'ler ve sunuculardan oluşur. Birden fazla cihaza sahip olduğu için **hata toleransına (fault tolerant)** sahiptir ve veriler birkaç disk dizisi arasında paylaşılır. Bu sayede bir switch, disk dizisi veya sunucu çökse bile verilere erişilmeye devam edilebilir.
* **İşletim Sistemi Algısı:** Bir sunucu SAN üzerindeki veriye eriştiğinde, işletim sistemleri bunu paylaşımlı bir ağ sürücüsü olarak değil, yerel olarak bağlı bir sabit disk (local hard drive) gibi algılar.
* **Ölçeklenebilirlik:** SAN'ler son derece **ölçeklenebilirdir (scalable)**; ağda herhangi bir kesinti yaşanmadan kolayca daha fazla depolama alanı eklenebilir.

### 3. Fiber Channel ve iSCSI Protokolleri
* **Fiber Channel:** SAN sistemleri yüksek hızlı ağlardır çünkü tüm cihazlar birbirine **Fiber Channel** kullanılarak bağlanmıştır (interconnected). Fiber Channel, fiber optik kullanan bir SAN standardıdır ve saniyede **2 gigabit ile 128 gigabit** arasında hızlara sahiptir. Son derece hızlı olmasının yanı sıra oldukça da pahalıdır. Günümüzdeki SAN'lerin çoğunluğu Fiber Channel kullanmaktadır.
* **iSCSI:** Fiber Channel'a bir alternatif olarak bazı SAN'ler **iSCSI (Internet Small Computer System Interface)** kullanır. iSCSI, Fiber Channel'a kıyasla daha ucuz bir alternatiftir ancak Fiber Channel kadar hızlı değildir.

### 4. SAN Kullanım Nedenleri ve Maliyet Faktörü
* **Trafik Bağımsızlığı:** SAN kullanımının temel nedenlerinden biri, yerel alan ağındaki (local area network) tıkanıklıklar (bottlenecks) gibi ağ trafiğinden etkilenmemeleridir. Bunun nedeni, SAN'lerin yerel alan ağının bir parçası olmayıp kendi başına ayrı bir ağ (partitioned off / a network all by itself) olmalarıdır.
* **Özet Avantajlar:** Yüksek düzeyde ölçeklenebilir ve çok yüksek yedekliliğe (redundant) sahiptirler.
* **Maliyet:** SAN'ler ucuz değildir; maliyetleri çok yüksektir. Bu nedenle ağırlıklı olarak büyük şirketler ve büyük kuruluşlar tarafından tercih edilirler.

## ⚡ Anahtar Kavramlar Sözlüğü
* **NAS (Network Attached Storage - Ağ Bağlı Depolama):** Verilerin merkezi olarak saklanmasını ve ağdaki cihazlarca ortak erişilmesini sağlayan tek amaçlı depolama aygıtı.
* **SAN (Storage Area Network - Depolama Alanı Ağı):** Veri depolama ve erişimi için tasarlanmış, yüksek hızlı, özel ve bağımsız ağ mimarisi.
* **RAID (Redundant Array of Independent Disks):** Veri güvenliği ve yedeklilik sağlamak için birden fazla sabit diskin birleştirildiği konfigürasyon.
* **Tek Hata Noktası (Single Point of Failure):** Sistemi oluşturan bir bileşenin arızalanması durumunda tüm sistemin erişilemez hale gelmesi durumu.
* **Hata Toleransı (Fault Tolerant):** Bir bileşen arızalansa bile sistemin çalışmaya ve veri sunmaya devam edebilme yeteneği.
* **Ölçeklenebilirlik (Scalability):** Sistemin kapasitesinin performansı düşürmeden ve kesinti yaratmadan artırılabilmesi.
* **Fiber Channel:** SAN mimarilerinde kullanılan, saniyede 2 ile 128 gigabit arası hız sunan fiber optik tabanlı standart bağlantı teknolojisi.
* **iSCSI (Internet Small Computer System Interface):** Fiber Channel'a göre daha ucuz bir alternatif sunan depolama protokolü.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** NAS ve SAN arasındaki temel mimari ve erişim farkı nedir?
   * **Cevap:** NAS, mevcut ağa (switch/router) doğrudan bağlanan ve işletim sistemleri tarafından paylaşılan bir sürücü olarak görülen merkezi depolama cihazıdır. SAN ise disk dizileri, switch ve sunuculardan oluşan özel ve yüksek hızlı ayrı bir ağdır; işletim sistemleri tarafından yerel olarak bağlı bir sabit disk gibi algılanır.
2. **Soru:** NAS sistemlerinin en büyük dezavantajı nedir?
   * **Cevap:** Tek hata noktasına (single point of failure) sahip olmasıdır; örneğin güç kaynağı gibi bir bileşen bozulduğunda tüm cihazlar veriye erişimi kaybeder.
3. **Soru:** SAN sistemleri neden yerel alan ağı (LAN) trafiğindeki tıkanıklıklardan etkilenmez?
   * **Cevap:** Çünkü SAN'ler LAN'in bir parçası değildir; tamamen ayrı, izole edilmiş (partitioned off) kendi başına bir ağ yapısıdır.
4. **Soru:** SAN bağlantılarında kullanılan Fiber Channel teknolojisinin hız aralığı nedir ve dezavantajı nedir?
   * **Cevap:** Hızları saniyede 2 gigabit ile 128 gigabit arasında değişir. Dezavantajı ise maliyetinin çok yüksek olmasıdır.
5. **Soru:** iSCSI nedir ve hangi amaçla tercih edilir?
   * **Cevap:** iSCSI (Internet Small Computer System Interface), Fiber Channel'a kıyasla daha ucuz bir alternatif olarak bazı SAN'lerde kullanılan bir bağlantı seçeneğidir.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* RAID seviyelerinin (RAID 0, 1, 5, 10 vb.) veri yedekliliği ve performansa etkilerini ayrıca araştırınız.
* Fiber Optik kablolama mantığı ve ağ anahtarlama (networking switches) temellerini gözden geçiriniz.
* Küçük ölçekli bir ev ağı (SOHO) senaryosu ile kurumsal veri merkezi mimarilerini karşılaştıran pratik senaryolar inceleyiniz.
