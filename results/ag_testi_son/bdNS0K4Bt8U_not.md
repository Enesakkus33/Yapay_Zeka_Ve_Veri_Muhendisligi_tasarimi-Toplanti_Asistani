# Layer 2 vs Layer 3 Switches

## 🎯 Genel Özet
Bu ders, bilgisayar ağlarında temel bir role sahip olan **Layer 2 (Katman 2)** ve **Layer 3 (Katman 3)** anahtarlarının (switch) arasındaki farkları incelemektedir. Ağ anahtarının tanımı ve OSI modelinin katmanları üzerinden temeller atılarak, Layer 2 ve Layer 3 anahtarlarının çalışma mantıkları, kullanım alanları, VLAN yönlendirmeleri ve aralarındaki performans, maliyet ve yapılandırma farkları detaylı bir şekilde ele alınmaktadır.

## 🗂️ İşlenen Ana Başlıklar
1. Ağ Anahtarı (Switch) Nedir ve OSI Modeli
2. Layer 2 Switch (Katman 2 Anahtarı)
3. Layer 3 Switch (Katman 3 Anahtarı) ve Çok Katmanlı Yapı
4. VLAN'ler ve Inter-VLAN Routing (VLAN Arası Yönlendirme)
5. Layer 2 ile Layer 3 Switch Arasındaki Temel Farklar (Özet Karşılaştırma)

## 📖 Kapsamlı Notlar ve Açıklamalar

### 1. Ağ Anahtarı (Switch) Nedir ve OSI Modeli
* **Anahtar (Switch)**: Ağ cihazlarından Ethernet bağlantılarını kabul eden birden fazla porta sahip bir cihazdır. Temel işlevi, cihazların birbiriyle konuşmasını ve veri alışverişi yapmasını sağlayarak bir ağ oluşturmaktır.
* **OSI Modeli (Open Systems Interconnection)**: Bir cihazdaki yazılımdan gelen bilginin bir ağ üzerinden diğer bir cihazdaki yazılıma nasıl ulaştığını açıklayan bir standarttır. Veri iletişiminin devasa görevini yedi farklı katmana bölerek verinin bir katmandan diğerine gönderilmesini kontrol eder.

### 2. Layer 2 Switch (Katman 2 Anahtarı)
* **Layer 2 Switch**, adından da anlaşılacağı üzere OSI modelinin **Layer 2 (Veri Bağlantı Katmanı / Data Link Layer)** katmanında çalışır.
* Bu katman **MAC adresleri (MAC addresses)** ile ilgilenir ve bir Layer 2 switch, verinin nereye gönderileceğini belirlemek için cihazların MAC adreslerini kullanır.
* Cihazlar bir Layer 2 switch'e bağlandığında, switch bu cihazların MAC adreslerini öğrenir ve tablosunda saklar.
* **Örnek Senaryo**: Bilgisayar A, Bilgisayar B ile iletişim kurmak istediğinde, Bilgisayar A, Bilgisayar B'nin MAC adresini veri paketine ekler ve switch'e gönderir. Switch, hedefin MAC adresini okur ve tablosuna bakarak hangi portun belirtilen MAC adresiyle eşleştiğini belirler. Ardından veriyi Bilgisayar B'nin bağlı olduğu o porta yönlendirir.
* **Kullanım Alanı**: Evlerde ve küçük-orta ölçekli işletmelerde bulabileceğiniz geleneksel anahtarlardır. En yaygın anahtar türüdür.

### 3. Layer 3 Switch (Katman 3 Anahtarı) ve Çok Katmanlı Yapı
* **Layer 3 Switch**, aynı zamanda **çok katmanlı anahtar (multi-layer switch)** olarak da adlandırılır ve OSI modelinin **Layer 3 (Ağ Katmanı / Network Layer)** katmanında çalışır.
* **Layer 3 (Ağ Katmanı)** yönlendirme (routing) ile ilgilidir ve IP adresleriyle çalışır. Bu nedenle bir Layer 3 switch, IP adreslerini kullanarak veri yönlendirebilir.
* Katman 3'te çalışmasının yanı sıra Layer 2'de de çalışabilir; yani hem MAC adreslerini kullanarak veri iletebilir (Layer 2) hem de IP adreslerini kullanarak veri yönlendirebilir (Layer 3).
* **Router (Yönlendirici) ile İlişkisi**: Router'lar yalnızca Layer 3'te çalışırken, Layer 3 switch'ler hem Layer 3 hem de Layer 2'de çalışır. Böylece bir router ve bir switch'in işlevselliğini birleştirirler. Ancak bir Layer 3 switch, bir router'ın yapabildiği her şeyi yapamaz; router'ın eksiksiz yönlendirme yeteneklerine sahip değildir.

### 4. VLAN'ler ve Inter-VLAN Routing (VLAN Arası Yönlendirme)
* **İşletme Senaryosu**: Bir işletmede destek departmanı ile satış departmanının ağ trafiğinin birbirini görmemesi istenebilir (destek departmanı satışın trafiğini görmez, tersi de geçerlidir). Bunu yapmanın en iyi ve en kolay yolu birkaç **VLAN (Virtual Local Area Network)** oluşturmaktır.
* **VLAN**: Bir ağı ayrı yayın alanlarına (broadcast domains) böler.
* Destek departmanı için bir VLAN oluşturulur, bir IP adres grubu verilir ve **VLAN 10** adlandırılır. Satış departmanı için farklı bir IP adres grubuyla **VLAN 20** yapılandırılır.
* VLAN'ler sayesinde her departman kendi alt ağındadır (subnet) ve her VLAN'deki cihazlar diğer VLAN'deki cihazları göremez veya iletişim kuramaz.
* **Inter-VLAN Routing (VLAN Arası Yönlendirme)**: İki VLAN arasında iletişim kurulması istenirse, VLAN'lerin farklı IP adres grupları olması nedeniyle bu işlem bir Layer 3 cihazı gerektirir. Bu amaçla bir router kullanılabilir, ancak daha iyi ve kolay yol bir Layer 3 Switch kullanmaktır.
* **SVI (Switch Virtual Interfaces)**: Layer 3 switch üzerinde oluşturulan sanal arabirimlerdir. Bu sanal arabirimler, varsayılan ağ geçitleri (default gateways) oluşturarak verilerin VLAN'ler arasında yönlendirilmesini sağlar.
* **Örnek**: VLAN 10 üzerindeki Bilgisayar A, VLAN 20 üzerindeki Bilgisayar D ile iletişim kurmak istediğinde, veriyi VLAN 10'a atanmış SVI olan varsayılan ağ geçidine gönderir. Layer 3 switch, tıpkı bir router gibi yönlendirme tablosunu (routing table) kontrol eder ve paketi VLAN 20'nin SVI'sına, ardından da Bilgisayar D'ye iletir.

### 5. Layer 2 ile Layer 3 Switch Arasındaki Temel Farklar (Özet Karşılaştırma)
* **Çalışma Prensibi**: Layer 2 switch'ler verileri MAC adreslerine göre iletir; Layer 3 switch'ler ise verileri IP adreslerine göre yönlendirir, ayrıca MAC adreslerine göre de iletebilir.
* **VLAN Yönlendirme**: Layer 2 switch'ler VLAN'ler arasında veri yönlendiremez; Layer 3 switch'ler yönlendirebilir.
* **Yapılandırma**: Layer 2 switch'ler çok az yapılandırma gerektirir veya hiç gerektirmez; Layer 3 switch'ler daha karmaşık bir yapılandırma gerektirir.
* **Fiyat**: Layer 2 switch'ler nispeten ucuzdur; Layer 3 switch'ler ise belirgin şekilde daha pahalıdır.
* **Hız**: Layer 2 switch'ler çok hızlıdır; Layer 3 switch'ler daha yavaştır.

## ⚡ Anahtar Kavramlar Sözlüğü
* **Switch (Anahtar)**: Ethernet bağlantılarını kabul eden, cihazların ağ içinde birbirleriyle iletişim kurmasını sağlayan çok portlu cihaz.
* **OSI Modeli (Open Systems Interconnection)**: Ağ iletişimini 7 katmana bölen standart model.
* **Layer 2 Switch (Katman 2 Anahtarı)**: MAC adreslerini kullanarak veri ileten ağ anahtarı (Veri Bağlantı Katmanı).
* **Layer 3 Switch (Katman 3 Anahtarı / Multi-layer Switch)**: Hem MAC adresleriyle veri iletebilen hem de IP adresleriyle yönlendirme yapabilen anahtar (Ağ Katmanı).
* **VLAN (Virtual Local Area Network)**: Bir fiziksel ağı ayrı mantıksal yayın alanlarına (broadcast domains) bölen yapı.
* **Inter-VLAN Routing (VLAN Arası Yönlendirme)**: Farklı VLAN'ler arasında iletişim kurulmasını sağlayan yönlendirme süreci.
* **SVI (Switch Virtual Interfaces)**: Layer 3 switch üzerinde VLAN'ler arası yönlendirme için varsayılan ağ geçidi oluşturan sanal arabirimler.
* **Router (Yönlendirici)**: Yalnızca Layer 3'te (Ağ Katmanı) çalışarak IP adreslerine göre yönlendirme yapan cihaz.

## ❓ Olası Sınav / Mülakat Soruları
1. **Soru:** Layer 2 bir switch veriyi hedefe ulaştırmak için hangi adresi kullanır ve bu süreç nasıl işler?
   * **Cevap:** Layer 2 bir switch, veriyi iletmek için **MAC adreslerini** kullanır. Gönderici cihaz, alıcının MAC adresini veri paketine ekler. Switch, bu MAC adresini okur, kendi tablosunda hangi portla eşleştiğine bakar ve veriyi doğrudan o porta bağlı olan cihaza yönlendirir.
2. **Soru:** Layer 3 switch ile standart bir router arasındaki temel benzerlik ve farklar nelerdir?
   * **Cevap:** Benzerlik olarak her ikisi de OSI modelinin **Layer 3 (Ağ Katmanı)** katmanında çalışır ve IP adreslerine göre yönlendirme yapabilirler. Fark olarak, router yalnızca Layer 3'te çalışırken; Layer 3 switch hem Layer 3 (IP yönlendirme) hem de Layer 2 (MAC tabanlı iletim) katmanlarında çalışabilir. Ancak Layer 3 switch, tam bir router'ın sahip olduğu tüm gelişmiş yönlendirme yeteneklerine sahip değildir.
3. **Soru:** Farklı VLAN'ler arasındaki iletişimi sağlamak için Layer 3 switch üzerinde hangi yapılar kullanılır ve nasıl çalışırlar?
   * **Cevap:** Farklı VLAN'ler arası iletişim için **SVI (Switch Virtual Interfaces)** adı verilen sanal arabirimler kullanılır. Bu sanal arabirimler varsayılan ağ geçitleri (default gateways) oluşturur; bir VLAN'den gelen paket önce ilgili SVI'ya gelir, ardından Layer 3 switch yönlendirme tablosunu kontrol ederek paketi hedef VLAN'in SVI'sına ve oradan hedef cihaza iletir.
4. **Soru:** Layer 2 ve Layer 3 switch'ler maliyet, hız ve yapılandırma karmaşıklığı açısından nasıl kıyaslanır?
   * **Cevap:** Layer 2 switch'ler nispeten ucuzdur, çok hızlı çalışır ve çok az yapılandırma gerektirir (veya hiç gerektirmez). Layer 3 switch'ler ise belirgin şekilde daha pahalıdır, daha yavaştır ve daha karmaşık bir yapılandırma gerektirir.

## 🚀 Sonraki Adımlar ve Tavsiyeler
* OSI modelinin 7 katmanını ve her katmanda hangi protokoller/cihazların çalıştığını detaylıca gözden geçirin.
* VLAN ve alt ağ oluşturma (subnetting) mantığını pekiştirmek için pratik senaryolar inceleyin.
* Bir simülatör (örneğin Cisco Packet Tracer) üzerinden Layer 2 ve Layer 3 switch yapılandırmalarını (SVI tanımlama ve Inter-VLAN routing konfigürasyonu) uygulamalı olarak test edin.
