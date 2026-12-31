# What Happens When DHCP Fails? APIPA Saves You

## 🎯 Genel Özet
Bu videoda, bir bilgisayarın DHCP sunucusuna ulaşamadığı durumlarda devreye giren **APIPA (Automatic Private IP Addressing)** mekanizması ele alınmaktadır. Bilgisayarların kendi kendine IP adresi atama süreci, kullanılan IP aralığı, alt ağ maskesi (subnet mask) ve bu durumun yerel ağ iletişimi üzerindeki etkileri detaylı bir şekilde açıklanmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. APIPA (Automatic Private IP Addressing) Nedir ve Ne Zaman Kullanılır?
2. APIPA IP Adresi Aralığı ve Alt Ağ Maskesi
3. APIPA Kullanarak Ağ Sorunlarını Tespit Etme
4. Adım Adım APIPA Süreci ve ARP Mekanizması
5. DHCP Sunucusunun Geri Gelmesi Durumu

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. APIPA (Automatic Private IP Addressing) Nedir ve Ne Zaman Kullanılır?
Her bilgisayarın bir ağda iletişim kurabilmesi için bir **IP adresi (IP address)** sahibi olması gerekir. Bilgisayar otomatik olarak IP adresi alacak şekilde ayarlandığında, bu adresi bir **DHCP sunucusundan (DHCP server)** alır. 

Ancak şu senaryolarda bilgisayar sunucuya ulaşamaz:
* DHCP sunucusunun devre dışı kalması (çökmesi)
* Sunucuyla iletişimin kopması (örneğin kablonun çıkması veya sunucunun arızalanması)

Bu gibi durumlarda, **Microsoft Windows** çalıştıran bilgisayarlar kendilerine otomatik olarak bir IP adresi atarlar. Bu otomatik kendi kendine atanan IP adresleme türüne **otomatik özel IP adresleme (Automatic Private IP Addressing - APIPA)** denir.

### 2. APIPA IP Adresi Aralığı ve Alt Ağ Maskesi
Bilgisayarlar APIPA durumundayken şu yapılandırmayı kullanır:
* **IP Adresi Aralığı:** `169.254.0.1` ile `169.254.255.254` arasında başlar ve bu aralıktan bir adres seçilir (ilk atama örneği olarak `169.254.0.1` vurgulanmıştır).
* **Alt Ağ Maskesi (Subnet Mask):** 16-bit uzunluğunda bir alt ağ maskesi (`255.255.0.0`) atanır.

Ekran içeriğindeki tanımlar ve ağ yapılandırması:
```text
Automatic Private IP Addressing. (169.254.0.1 - 169.254.255.254) Subnet Mask: 255.255.0.0
```

Bu yapılandırmanın sağladığı yetenekler ve kısıtlamalar şunlardır:
* **Avantaj:** Bilgisayarlar DHCP sunucusundan adres alamasa bile, aynı yerel ağ üzerinde (aynı alt ağda) bulunan ve benzer şekilde kendi kendine IP atamış diğer bilgisayarla iletişim kurmaya devam edebilir.
* **Kısıtlama:** Bu IP adresi türüyle bilgisayarlar internete erişemez veya farklı bir alt ağdaki diğer cihazlara erişemez.

### 3. APIPA Kullanarak Ağ Sorunlarını Tespit Etme
Bir kullanıcının bilgisayarında ağ sorunu olduğundan ve internete erişemediğinden şüphelendiği durumlarda izleyebileceği adım:
1. Komut istemcisi (command prompt) açılır.
2. `ipconfig` komutu yazılır ve yapılandırma kontrol edilir.

Ekran içeriğindeki örnek komut satırı çıktısı:
```text
Microsoft Windows
C:\Users\Admin>ipconfig
Windows IP Configuration
Ethernet adapter Local Area Connection:
Connection-specific DNS Suffix . . . . . : hdsl.fl.comcast.net.
IPv6 Address . . . . . . . . . . . . . . : 2601:589:4b01:77b0:10b1:4d31:bb81:d712
Autoconfiguration IPv4 Address . . . . . : 169.254.47.4
Subnet Mask . . . . . . . . . . . . . . . : 255.255.0.0
Default Gateway . . . . . . . . . . . . .
```
Çıktıda `Autoconfiguration IPv4 Address` kategorisinin yanında `169.254.47.4` IP adresinin ve `255.255.0.0` alt ağ maskesinin otomatik olarak yapılandırıldığı görülmektedir.

### 4. Adım Adım APIPA Süreci ve ARP Mekanizması
Ofiste bir switch'e bağlı üç bilgisayarın ve bir DHCP sunucusunun bulunduğu senaryo üzerinden süreç şu şekilde işler:
1. DHCP sunucusuna ulaşılamaz (arıza, kopuk kablo vb.).
2. Bilgisayarlar açıldığında DHCP sunucusundan IP adresi ister.
3. Sunucuya ulaşılamadığı için bilgisayarlar APIPA IP aralığından kendi IP adreslerini seçer (kendi kendine atar).
4. Her bilgisayarın IP adresinin benzersiz olması gerektiğinden, çakışmayı önlemek için ağ üzerinde bir **ARP (Address Resolution Protocol) mesajı** yayınlanır (broadcast). Bu sayede başka hiçbir bilgisayarın aynı IP adresini seçmediğinden emin olunur.
5. IP adresleri kesinleştikten sonra bilgisayarlar aynı alt ağ üzerinde birbirleriyle iletişim kurabilir.

### 5. DHCP Sunucusunun Geri Gelmesi Durumu
* Bilgisayarlar her birkaç dakikada bir DHCP sunucusuyla iletişim kurup kuramayacaklarını kontrol eder.
* Eğer aktif bir DHCP sunucusu algılanırsa, bilgisayar kendi kendine atadığı APIPA IP adresini bırakır ve DHCP sunucusundan aldığı yeni IP adresini kullanmaya başlar.

## ⚡ Anahtar Kavramlar Sözlüğü
* **APIPA (Automatic Private IP Addressing):** DHCP sunucusuna ulaşılamadığında Windows bilgisayarların kendilerine otomatik olarak özel bir IP adresi atamasını sağlayan özellik.
* **IP Adresi (IP address):** Bir ağ üzerindeki cihazların birbirini tanımasını ve iletişim kurmasını sağlayan sayısal kimlik.
* **DHCP Sunucusu (DHCP server):** Ağdaki cihazlara otomatik olarak IP adresi ve ağ yapılandırması dağıtan sunucu.
* **Alt Ağ Maskesi (Subnet mask):** Bir IP adresinin hangi kısmının ağ kimliğini, hangi kısmının host (cihaz) kimliğini belirttiğini gösteren 32 bitlik sayı (`255.255.0.0` gibi).
* **ipconfig:** Windows işletim sistemlerinde IP yapılandırma ayarlarını görüntülemek için kullanılan komut satırı aracı.
* **ARP (Address Resolution Protocol) Mesajı:** Ağdaki cihazların IP adreslerinin benzersizliğini doğrulamak veya MAC adreslerini bulmak için gönderdiği yayın (broadcast) mesajı.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Bir bilgisayar neden `169.254.x.x` aralığında bir IP adresi alır?
   * **Cevap:** Bilgisayar ağda otomatik IP alacak şekilde ayarlanmışsa ancak bir nedenden ötürü (sunucu çökmesi, kablo kopması vb.) DHCP sunucusuna ulaşamıyorsa, APIPA mekanizmasını devreye sokarak bu aralıktan kendi kendine IP adresi atar.
2. **Soru:** APIPA kullanan bir bilgisayar internete çıkabilir mi veya farklı bir alt ağdaki cihaza erişebilir mi?
   * **Cevap:** Hayır, APIPA adresleri yalnızca aynı yerel ağ (aynı alt ağ) içindeki cihazlarla iletişime izin verir; internete veya farklı alt ağlara erişim sağlanamaz.
3. **Soru:** Komut satırında APIPA adresinin atandığını görmek için hangi komut kullanılır ve çıktıdaki hangi alana bakılır?
   * **Cevap:** `ipconfig` komutu kullanılır ve çıktıdaki `Autoconfiguration IPv4 Address` alanına bakılır.
4. **Soru:** Bilgisayarlar APIPA adresini seçerken aynı IP adresinin başka bir cihazda olmadığını nasıl garanti eder?
   * **Cevap:** Ağ üzerinde bir ARP mesajı yayınlayarak (broadcast) hiçbir bilgisayarın aynı IP adresini seçmediğinden emin olurlar.
5. **Soru:** DHCP sunucusu tekrar erişilebilir duruma geldiğinde APIPA kullanan bilgisayar ne yapar?
   * **Cevap:** Bilgisayarlar her birkaç dakikada bir DHCP sunucusunu kontrol eder; bir sunucu algıladıklarında kendi kendine atadıkları APIPA adresini iptal edip DHCP'den aldıkları adresi kullanmaya başlarlar.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* Kendi bilgisayarınızda komut istemcisini (`cmd`) açarak `ipconfig` komutunu çalıştırın ve mevcut IP yapılandırmanızı inceleyin.
* DHCP ve APIPA arasındaki geçiş mekanizmalarını daha iyi anlamak için TCP/IP protokol yığını ve yerel ağ (LAN) topolojileri üzerine okumalar yapın.
