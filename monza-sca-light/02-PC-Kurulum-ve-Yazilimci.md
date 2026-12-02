# PC tarafı kurulum (kod bilmeyenler için) ve yazılımcı notu

İlan bilgileri 2 Aralık 2026'da [TLS Robotik AT-BA121 sayfasından](https://www.tlsrobotik.com/esp8266-esp-01-12v-4-kanalli-wifi-role-modulu-akilli-ev-uzaktan-kontrol-anahtari) okundu. İlanda olmayan her şey aşağıda "pilotta doğrula" diye işaretli.

---

# BÖLÜM 1 – Kod bilmeyen kişi için adım adım

## 0. Ne kullanacaksın
* Mağazanın 2,4 GHz Wi-Fi ağı. Kart sadece 2,4 GHz'de çalışır. Modemin 2,4 ve 5 GHz'i aynı isimle yayınlıyorsa telefon 5 GHz'e bağlıdır, kurulum çalışmaz. Modem ayarından 2,4 GHz için ayrı isim ver veya kurulum sırasında 5 GHz'i kapat.
* Android telefon ve ilanın adını verdiği **ESP TouchDemo** uygulaması. Uygulamayı satıcıdan iste. Güvenilir kaynaktan yükle. Aynı Wi-Fi tanıtma yöntemini kullanan Espressif'in resmi "EspTouch" uygulamasının bu kartla çalıştığı teyit edilmedi.
* PC'de bir TCP/HEX deneme programı (ücretsiz "Packet Sender" gibi) **veya** `kod/scalight_role.py` betiği. Telefonda ilanın önerdiği **Easy TCP20** de olur.
* Kart beslemesi: gerilimi satıcı yazılı teyit edene kadar **bağlama**. İlan çelişkili (12 V / 5 V).

## 1. Kartı Wi-Fi'a tanıtma (Android ile)
1. Telefonu mağazanın **2,4 GHz** ağına bağla.
2. Kartı besle. Kart üstünde yeşil LED (D6) vardır. İlana göre:
   * Sönükse: kart kendi kendine ayarlanıyor veya modemle bağlantısı yok.
   * **0,5 saniyede bir yanıp sönüyorsa:** kart Wi-Fi adı ve şifresini bekliyor. **Bu durumda başla.**
   * 2 saniyede bir yavaş yanıp sönüyorsa: Wi-Fi kuruldu, TCP bağlantısı bekliyor.
   * Sabit yanıyorsa: bir cihazla TCP bağlantısı kurulu.
3. ESP TouchDemo'da Wi-Fi şifresini yaz, gönder.
4. LED 2 saniyelik yavaş yanıp sönmeye geçtiğinde kart ağa girmiştir.
5. LED hiç değişmezse: Wi-Fi şifresi doğru mu, 2,4 GHz mi, kart modemden yeterince yakın mı kontrol et. Hâlâ olmazsa karttaki S1/S2 düğmeleri (S1 mod geçişi, S2 fabrika ayarı) ve kartın mod ışıkları ilanda anlatılmıştır. Mod ışıklarının tam anlamını **satıcıdan sor**.

> Her kartı tek tek tanıt. 5 kart varsa her birinde aynı işlemi yap. Kartlara fiziksel etiket yaz: K1, K2, K3, K4, K5.

## 2. Kartların IP adresini bulma ve sabitleme
1. Modemin web arayüzünü aç (adresi modemin altında yazar, çoğunlukla 192.168.1.1 veya 192.168.0.1).
2. "Bağlı cihazlar" veya "DHCP kiracı listesi" sayfasına bak. Kartın adı farklı olabilir (ESP, Espressif, AI-Thinker gibi). Kartı açıp kapatınca listede çıkan/kaybolan cihaz o karttır. MAC adresini (son 6 hanesini) not et.
3. Modemde **"DHCP rezervasyonu" / "Statik IP atama" / "MAC–IP bağlama"** bölümüne git. Her kartın MAC adresine sabit bir IP ver. Örnek: K1 → 192.168.1.201, K2 → .202, K3 → .203, K4 → .204, K5 → .205. Bu, kartlar yeniden başlayınca adres değişmesin diye.
4. Kartın kendisinde sabit IP ayarı AT-BA121 ilanında anlatılmamış. Modemde rezervasyon yapılamıyorsa yazılımcıya/satıcıya sor.
5. Her kartın IP'sini fiziksel etiket olarak yaz: K1 = 192.168.1.201 gibi.

> Modem arayüzüne giremiyorsan Windows'ta Komut İstemi'ne `arp -a` yazarsan ağdaki cihazların IP ve MAC listesini görürsün.

## 3. Bir kanalı ilk kez deneme
**Önce** kart sadece bağlı olsun, **kontaktör bağlantısı yok** (veya test için yük tarafı kapalı). Kartın rölesi tıklamalı sesi verir. Kart üstündeki ilgili LED (D1–D4) yanar.
1. PC'den **Packet Sender** (veya benzeri) aç. Ayarlar:
   * Adres: kartın IP'si (örn. 192.168.1.201)
   * Port: **8080** (satıcıdan teyit al; benzer kartlarda bu port geçer, AT-BA121 için ilanda yazmıyor)
   * Protokol: **TCP**
   * Veri tipi: **HEX**
2. Gönder: `A0 01 01 A2` → kanal 1 **AÇ**. Kartta röle tıklar, D1 yanar.
3. Gönder: `A0 01 00 A1` → kanal 1 **KAPAT**. Röle bırakır.
4. Bağlanamıyorsa: kart LED'i yavaş yanıp sönüyor mu (TCP bekliyor)? Telefon uygulaması (Easy TCP20) kartla bağlı kalmış olabilir, kapat. Port farklı olabilir: kartın mod anahtarı (S1) ve mod ışıkları değiştirilerek denenir. Sonucu yazılımcıya bildir.
5. Kart ve kanalı sırayla dene: her kanal için tabloda AÇ/KAPAT komutu var.

## 4. 20 grubun kart ve kanal eşleştirmesi
İlanın verdiği komutlar (kanal başına AÇ / KAPAT):

| Kanal | AÇ | KAPAT |
|---|---|---|
| 1 | A0 01 01 A2 | A0 01 00 A1 |
| 2 | A0 02 01 A3 | A0 02 00 A2 |
| 3 | A0 03 01 A4 | A0 03 00 A3 |
| 4 | A0 04 01 A5 | A0 04 00 A4 |

Kural: komut = `A0` + kanal + (01 aç / 00 kapat) + toplam (son iki hane). Bu kural ilandaki 8 komutla da doğrulandı.

Varsayılan 20 grup eşleştirmesi (adlar örnektir, değiştirebilirsin; tamamı `kod/gruplar.csv` dosyasında):

| Grup | Ad (örnek) | Kart | Kanal | AÇ | KAPAT |
|---|---|---|---|---|---|
| 1 | Şerit 1 | K1 | 1 | A0 01 01 A2 | A0 01 00 A1 |
| 2 | Şerit 2 | K1 | 2 | A0 02 01 A3 | A0 02 00 A2 |
| 3 | Şerit 3 | K1 | 3 | A0 03 01 A4 | A0 03 00 A3 |
| 4 | Şerit 4 | K1 | 4 | A0 04 01 A5 | A0 04 00 A4 |
| 5 | Şerit 5 | K2 | 1 | A0 01 01 A2 | A0 01 00 A1 |
| 6 | Şerit 6 | K2 | 2 | A0 02 01 A3 | A0 02 00 A2 |
| 7 | Şerit 7 | K2 | 3 | A0 03 01 A4 | A0 03 00 A3 |
| 8 | Şerit 8 | K2 | 4 | A0 04 01 A5 | A0 04 00 A4 |
| 9 | Şerit 9 | K3 | 1 | A0 01 01 A2 | A0 01 00 A1 |
| 10 | Şerit 10 | K3 | 2 | A0 02 01 A3 | A0 02 00 A2 |
| 11 | Spot 1 | K3 | 3 | A0 03 01 A4 | A0 03 00 A3 |
| 12 | Spot 2 | K3 | 4 | A0 04 01 A5 | A0 04 00 A4 |
| 13 | Spot 3 | K4 | 1 | A0 01 01 A2 | A0 01 00 A1 |
| 14 | Spot 4 | K4 | 2 | A0 02 01 A3 | A0 02 00 A2 |
| 15 | Spot 5 | K4 | 3 | A0 03 01 A4 | A0 03 00 A3 |
| 16 | Diğer 1 | K4 | 4 | A0 04 01 A5 | A0 04 00 A4 |
| 17 | Diğer 2 | K5 | 1 | A0 01 01 A2 | A0 01 00 A1 |
| 18 | Diğer 3 | K5 | 2 | A0 02 01 A3 | A0 02 00 A2 |
| 19 | Diğer 4 | K5 | 3 | A0 03 01 A4 | A0 03 00 A3 |
| 20 | Diğer 5 | K5 | 4 | A0 04 01 A5 | A0 04 00 A4 |

Bu tabloyu panoya ve kartların yanına da yapıştır. Kapaktaki numara = grup numarası = bu tablo.

## 5. Normal kullanımda USB veya seri kablo gerekir mi?
İlana göre **hayır:** Wi-Fi tanıtma Android uygulamasıyla, kumanda yerel ağdan TCP ile yapılıyor. İlan aynı zamanda "UART üzerinden yapılandırma gerektirir" ve SSS'de "USB-TTL dönüştürücü ile AT komutları" diyor. Bu iki ifade çelişkili. İlk kartta Android ile tanıtma çalışırsa USB gerekmez. Çalışmazsa kurtarma için 3,3 V USB-TTL gerekir. Pilot sonucuna göre karar ver. Kartın 5V/GND/TX/RX pinleri bu iş içindir.

## 6. Mağaza dışından telefonla erişim (ayrı seçenek)
Bu, yerel kumandadan **ayrıdır** ve ilk kurulumun parçası değildir.
* Kartlara internetten doğrudan erişim **açma** (modemde port yönlendirme yapma). Kartın bu TCP bağlantısında şifre/kimlik doğrulaması olduğu ilanda yazmıyor. Ağa girebilen herkes ışıkları açıp kapatabilir. Wi-Fi şifren güçlü olsun ve misafir ağıyla karıştırma.
* Güvenli yol: mağaza PC'sine **VPN** (örn. WireGuard/Tailscale) veya uzak masaüstü ile bağlanıp SCA-LIGHT'ı oradan kullanmak. Böylece sadece PC internete açık olur.
* PC kapalıyken uzaktan erişim veya saatli otomasyon istenirse Raspberry Pi/ESP32 değerlendirilir. Şimdilik gerek yok.

---

# BÖLÜM 2 – Yazılımcı notu

## 1. Protokol (ilandan, pilotta doğrulanacak)
* Taşıma: Wi-Fi (ESP-01 / ESP8266) üzerinden **TCP, ham baytlar** (ASCII değil).
* Port: ilanda yok. LC Technology benzer kartların kılavuzunda Mod 2 için **TCP 8080** geçer. AT-BA121'de **ölç**: `nmap -p 8080 <ip>` veya `Test-NetConnection <ip> -Port 8080`. Kartın mod düğmesi (S1, varsayılan Mod 1) ve D7 (kırmızı, Mod 1) / D5 (mavi, Mod 2) ışıkları hangi modun aktif olduğunu gösteriyor. Hangi modun TCP sunucu olduğu ilanda açıkça yok.
* Kart TCP **sunucu** gibi davranıyor görünüyor: ilan "TCP bağlantısı kurulmayı bekliyor" diyor (D6 ışığı). Yani istemci PC.
* Komut çerçevesi (4 bayt): `A0 | kanal(1..4) | durum(01 aç, 00 kapat) | (A0+kanal+durum) & 0xFF`. İlandaki 8 komutun hepsi bu kuralla doğrulandı (`kod/test_fake_card.py`).
* Kartın **cevap** döndürüp döndürmediği ilanda yok. Pilotta kaydet (Easy TCP20 veya Wireshark). **Cevap yoksa bunu hata sayma.** Cevap varsa baytları günlüğe yaz ama anlamını doğrulanmadan kullanma.
* Aynı anda kaç TCP istemcisi bağlanabilir: ilanda yok. ESP8266 tabanlı kartlarda tek bağlantı sık görülür. Bu yüzden: kart başına komutları **sırala** (kuyruk), aynı karta paralel bağlantı açma, telefon uygulamasının bağlantısını kapat. Pilotta doğrula.
* Kimlik doğrulama / şifreleme: ilanda yok, varsayma. Ağ güvenliği Wi-Fi şifresine bağlı.

## 2. Önerilen davranış
* **Yapılandırma:** `kod/config.example.json` (kart → IP/port, grup → kart/kanal). Kod değiştirmeden tablo güncellenebilsin.
* **Gönderim:** `socket.create_connection((ip, port), timeout=2)`, 4 baytı gönder, ≤ 0,5 sn cevap bekle, kapat. İstersen kalıcı bağlantı tut ama kopma ve yeniden bağlanma yönet.
* **Yeniden deneme:** 2 deneme, kısa artan bekleme (0,4 sn, 0,8 sn). Başarısızsa kullanıcıya hata göster.
* **Komutlar arası boşluk:** ~150 ms (pilotta uygunluğu doğrula).
* **"Hepsini aç":** gruplar arası 0,3 sn aralıkla sırayla. Aynı anda 20 kontaktör bobini çekmesin. Bu aralığı elektrikçiyle belirle.
* **Başlangıç:** PC açıldığında kart durumu **bilinmiyor**. Yazılım açılışta otomatik komut basmasın (EL'deki gruba etkisi olmaz, OTO'dakileri bilmeden değiştirirsin). Kullanıcı komut verince gönder. Otomatik senkronizasyon istenirse ayrı bir ayar olsun.
* **Bağlantı geri geldiğinde:** karttaki röle durumu enerji kesintisinden sonra ne oluyor, pilot testiyle öğrenilecek (ilanda yok). Gerekirse yazılım "istenen durum"u tekrar gönderir.

## 3. Panelde ne yazılacak (kullanıcıyı yanıltmama kuralı)
Yazılım lambanın yanıp yanmadığını **ölçmez** ve selektörün EL/0/OTO konumunu **bilmez.** Bu yüzden:

| Durum | Gösterilecek metin |
|---|---|
| Komut gitti | "Grup 3: son komut AÇ (14:32:10). Kart bağlandı. Lamba durumu ölçülmüyor." |
| Komut gitmedi | "Grup 3: komut GÖNDERİLEMEDİ – kart (K1, 192.168.1.201) ulaşılamıyor. Gruba panodan EL ile kumanda edebilirsiniz." |
| Hiç komut yok | "Grup 3: durum bilinmiyor." |
| Tüm ekranda sabit uyarı | "Bu panel yalnızca son gönderilen komutu gösterir. Panodaki EL–0–OTO konumu ve lambanın gerçek durumu bilinmez." |

Yasak: yeşil "AÇIK" / gri "KAPALI" gibi **gerçek durum** izlenimi veren simgeler. Kartın cevabı varsa bile "röle çekildi" demek lambanın yandığı anlamına gelmez (EL/0 konumu, sigorta, kontaktör arızası).

Referans: `kod/scalight_role.py` içindeki `label()` bu metinleri üretir.

## 4. PC açılışında servis
SCA-LIGHT'ın mimarisi (masaüstü uygulaması / arka plan servisi) bilinmiyor. İki yol:
* **Arka plan servisi/komut satırı:** Windows Görev Zamanlayıcı'da "Bilgisayar başlatıldığında" tetikleyicisi, "Kullanıcı oturum açmış olsun olmasın çalıştır" ve "en yüksek ayrıcalıkla" seçeneği. Betik hata verirse yeniden başlatma: "Başarısız olursa 1 dakika sonra yeniden başlat, 3 kez". İsteyen NSSM ile gerçek Windows servisi yapar.
* **Masaüstü paneli:** Windows'u mağaza PC'sinde otomatik oturum açacak şekilde ayarla ve SCA-LIGHT'ı Başlangıç klasörü veya "Oturum açıldığında" görevi ile aç. Elektrik kesilince PC'nin kendiliğinden açılması için BIOS'ta "AC power loss → Power On" ayarını etkinleştir. Aksi halde elektrik gittikten sonra panele yine EL ile kumanda edilir.
* Her iki durumda kartlar kendi kendine Wi-Fi'a bağlanır. Elektrik gelince PC, modem ve kartlar farklı sürede açılır. İlk komutta "kart ulaşılamıyor" görürsen 1–2 dakika bekleyip yeniden dene.

## 5. Test araçları (bu klasörde)
* `kod/scalight_role.py` – istemci ve komut satırı (`python scalight_role.py set 3 on`, `all on`, `hex`).
* `kod/test_fake_card.py` – sahte kartla doğru baytları ve hata davranışını sınar. Gerçek kart olmadan çalıştı: 8 komut ilan tablosuyla eşleşti, kapalı kart "GÖNDERİLEMEDİ" olarak göründü. **Gerçek kartla doğrulanmadı.**
* `kod/make_config.py` – eşleştirme tablosunu ve örnek yapılandırmayı üretir.
