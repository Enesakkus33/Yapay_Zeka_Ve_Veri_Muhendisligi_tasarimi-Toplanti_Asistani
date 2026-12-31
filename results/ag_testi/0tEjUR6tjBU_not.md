# What Happens When DHCP Fails? APIPA Saves You

## 🎯 Genel Özet
Bu video, DHCP (Dynamic Host Configuration Protocol) sunucusuna ulaşılamadığı durumlarda devreye giren **APIPA (Automatic Private IP Addressing)** teknolojisinin ne olduğunu, nasıl çalıştığını ve ağ iletişimini nasıl sürdürdüğünü açıklamaktadır. Microsoft Windows çalıştıran bilgisayarların sunucu erişimi kaybolduğunda kendi IP adreslerini nasıl atadıklarını, bu adreslerin kapsamını ve ağ üzerindeki kısıtlamalarını detaylı bir şekilde ele almaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. APIPA Nedir ve Ne Zaman Devreye Girer?
2. APIPA Adres Aralığı ve Alt Ağ Maskesi (Subnet Mask) Özellikleri
3. APIPA ile Ağ İletişimi Sınırları ve ipconfig Komutu
4. APIPA Adres Atama Süreci ve Çakışma Önleme (ARP)
5. DHCP Sunucusunun Geri Gelmesi Durumu

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. APIPA Nedir ve Ne Zaman Devreye Girer?
Her bilgisayarın bir ağda iletişim kurabilmek için bir IP adresine sahip olması gerekir. Bilgisayar otomatik olarak IP adresi alacak şekilde ayarlandığında, bu adresi bir **DHCP (Dynamic Host Configuration Protocol)** sunucusundan alır. 
- Eğer **DHCP** sunucusu çökerse, sunucu ile iletişim kaybedilirse veya sunucuya ulaşılamazsa (örneğin kablo kopması, arıza veya sunucunun "yanması" gibi durumlarda) bir sorun oluşur.
- Microsoft Windows çalıştıran bilgisayarlar, **DHCP** sunucusuna ulaşamadıklarında kendi IP adreslerini kendileri atarlar (**self-assign**). Bu otomatik özel IP adresleme yöntemi **APIPA (Automatic Private IP Addressing)** olarak adlandırılır.

### 2. APIPA Adres Aralığı ve Alt Ağ Maskesi (Subnet Mask) Özellikleri
Bilgisayarlar **APIPA** mekanizması ile kendilerine otomatik olarak bir IP adresi atadıklarında belirli parametreler kullanırlar:
- Atanan IP adresleri `169.254.0.1` ile başlayan bir aralıkta yer alır.
- Buna ek olarak bilgisayarlar kendilerine 16 bitlik bir **alt ağ maskesi (subnet mask)** atarlar.

Ekran içeriğinde yer alan `ipconfig` çıktısı incelendiğinde bu durum net olarak görülmektedir:
```
Microsoft Windows
C:\Users\Admin>ipconfig

Windows IP Configuration

Ethernet adapter Local Area Connection:

Connection-specific DNS Suffix . . . . . : hdsl.fl.comcast.net.
IPv6 Address . . . . . . . . . . . . . . : 2601:589:4b01:77b0:10b1:4d31:bb81:d712
Autoconfiguration IPv4 Address . . . . . : 169.254.47.4
Subnet Mask . . . . . . . . . . . . . . : 255.255.0.0
Default Gateway . . . . . . . . . . . . :
```
Bu örnek çıktıya göre:
- Otomatik yapılandırma IPv4 adresi (**Autoconfiguration IPv4 Address**): `169.254.47.4`
- Alt ağ maskesi (**Subnet Mask**): `255.255.0.0`

### 3. APIPA ile Ağ İletişimi Sınırları ve ipconfig Komutu
Bilgisayarların **APIPA** kullanmasının temel nedeni, bir **DHCP** sunucusundan IP adresi alamasa dahi yerel ağdaki diğer bilgisayarlarla iletişim kurabilmeye devam etmesini sağlamaktır.
- **İletişim Kurulabilen Alanlar:** Aynı yerel ağ üzerinde (aynı **subnet** üzerinde) bulunan ve benzer şekilde kendi kendine IP atanmış diğer bilgisayarlar.
- **İletişim Kurulamayan Alanlar:** İnternet erişimi veya farklı bir **subnet** üzerindeki diğer cihazlar bu IP türü ile erişilemezdir.
- Bir ağ sorunu olduğundan ve internete erişilemediğinden şüphelenildiğinde, bir komut istemi (**command prompt**) açılıp `ipconfig` yazarak yapılandırma kontrol edilebilir.

### 4. APIPA Adres Atama Süreci ve Çakışma Önleme (ARP)
Adım adım örnek bir senaryo üzerinden süreç şu şekilde işler:
- Bir ofiste üç bilgisayar bir **switch** üzerinden **DHCP** sunucusuna bağlıdır.
- **DHCP** sunucusuna (arıza, kopuk kablo veya sunucunun yanması gibi nedenlerle) ulaşılamaz.
- Bilgisayarlar açıldığında **DHCP** sunucusundan IP adresi isterler ancak sunucuya ulaşılamadığı için bu aralıktan kendilerine bir IP adresi atamak zorunda kalırlar.
- Her bilgisayarın IP adresinin benzersiz olması gerekir. Bilgisayarların aynı IP adresini seçmediğinden emin olmak için ağ üzerinde bir **ARP** mesajı yayınlanır (**broadcast**), böylece başka hiçbir bilgisayarın aynı IP adresini seçmediği teyit edilir.
- Tüm bilgisayarlar IP adreslerini aldıktan sonra aynı **subnet** üzerinde birbirleriyle iletişim kurabilir duruma gelirler.

### 5. DHCP Sunucusunun Geri Gelmesi Durumu
- **APIPA** kullanan bilgisayarlar, her birkaç dakikada bir bir **DHCP** sunucusuyla iletişim kurup kuramayacaklarını (artık yanmayan bir sunucuyu) kontrol ederler.
- Eğer bir **DHCP** sunucusu tespit edilirse, bilgisayar kendi kendine atadığı (**self-assigned**) IP adresini **DHCP** sunucusundan aldığı IP adresiyle değiştirir.

## ⚡ Anahtar Kavramlar Sözlüğü
- **APIPA (Automatic Private IP Addressing):** Bilgisayarların bir DHCP sunucusuna ulaşamadığı durumlarda kendi kendilerine IP adresi atamasını sağlayan özellik.
- **DHCP (Dynamic Host Configuration Protocol):** Ağdaki cihazlara otomatik olarak IP adresi ve yapılandırma bilgileri dağıtan sunucu protokolü.
- **Subnet Mask (Alt ağ maskesi):** Bir IP adresinin hangi kısmının ağ kimliğini, hangi kısmının host kimliğini belirttiğini gösteren 32 bitlik sayı.
- **ipconfig:** Windows işletim sistemlerinde ağ yapılandırmasını ve IP adreslerini görüntülemek için kullanılan komut satırı aracı.
- **ARP (Address Resolution Protocol):** Ağdaki cihazların IP adreslerini MAC adresleriyle eşleştirmek ve çakışmaları önlemek için kullanılan protokol/mesajlaşma yöntemi.
- **Broadcast:** Ağ üzerindeki tüm cihazlara aynı anda gönderilen mesaj/yayın.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** APIPA nedir ve hangi durumlarda devreye girer?
   - **Cevap:** APIPA (Automatic Private IP Addressing), bilgisayarın bir DHCP sunucusuna ulaşamadığı (sunucu çöktüğü, kablo kopuşu veya ağ erişimi kaybı yaşandığı) durumlarda Microsoft Windows çalıştıran bilgisayarların kendi kendilerine IP adresi atamasını sağlayan bir mekanizmadır.
2. **Soru:** APIPA tarafından atanan IP adresleri hangi aralıkta başlar ve varsayılan alt ağ maskesi nedir?
   - **Cevap:** `169.254.0.1` ile başlayan bir aralıkta yer alır ve 16-bitlik alt ağ maskesi (`255.255.0.0`) atanır.
3. **Soru:** APIPA kullanan bir bilgisayar hangi ağ kaynaklarına erişebilir, hangi kaynaklara erişemez?
   - **Cevap:** Aynı yerel ağ (aynı subnet) üzerinde kendisi gibi otomatik atanmış IP'ye sahip diğer bilgisayarlarla iletişim kurabilir; ancak internete veya farklı bir subnet üzerindeki cihazlara erişemez.
4. **Soru:** Bilgisayarlar APIPA adresini seçerken aynı IP adresinin başka bir cihazda kullanılmadığından nasıl emin olurlar?
   - **Cevap:** Çakışmaları önlemek ve başka hiçbir bilgisayarın aynı IP adresini seçmediğinden emin olmak için ağ üzerinde bir ARP mesajı yayınlarlar (**broadcast**).
5. **Soru:** Bir bilgisayar APIPA adresindeyken ağda çalışan bir DHCP sunucusu tespit edilirse ne olur?
   - **Cevap:** Bilgisayar her birkaç dakikada bir DHCP sunucusunu kontrol eder; bir sunucu tespit ettiğinde kendi kendine atadığı IP adresini DHCP sunucusundan aldığı yeni IP adresiyle değiştirir.

## 🚀 Sonraki Adımlar và Tavsiyeler
- Kendi bilgisayarınızda komut istemini (`cmd`) açarak `ipconfig` komutunu çalıştırın ve mevcut IP yapılandırmanızı inceleyin.
- Yerel ağ ve **DHCP** çalışma mantığı üzerine ek okumalar yaparak otomatik IP atama süreçlerini pekiştirin.
- **ARP** protokolünün çalışma prensiplerini ve ağ iletişimindeki yerini araştırın.
