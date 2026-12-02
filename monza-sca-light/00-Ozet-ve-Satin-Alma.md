# Monza Mobilya Kayseri – SCA-LIGHT aydınlatma kontrolü
**Özet, satın alma kararı ve alışveriş listesi** · Hazırlanma tarihi: 2 Aralık 2026

> Bu belge elektrik ve yazılım uzmanı olmayan kişi (proje sahibi) içindir. Elektrikçiye ve yazılımcıya verilecek ayrıntılar ayrı dosyalardadır:
> `01-Elektrikci-Montaj.md`, `02-PC-Kurulum-ve-Yazilimci.md`, `03-Kabul-Testi.md`.

---

## 1. Üç net şey

### 1) Ne alayım?
**Şimdi sadece pilot seti al, 5 kartı / 20 anahtarı pilot geçince sipariş et.**

| Parça | Adet | Fiyat (2 Aralık 2026, sayfadan okundu) | Tutar |
|---|---|---|---|
| TLS Robotik AT-BA121 (4 kanallı Wi-Fi röle kartı) | 1 | 561,49 TL (kredi kartı, KDV dahil) / 550,26 TL (havale) | 561,49 TL |
| Robot Sepeti KCD1-2 (3 uçlu ON-OFF-ON) | 2 | 14,62 TL | 29,24 TL |
| **Pilot toplamı** | | | **≈ 590,73 TL** |

Tam kurulum için aynı fiyatlarla: 5 kart = 2.807,45 TL, 20 anahtar = 292,40 TL (yedek dahil 24 anahtar = 350,88 TL). Kart fiyatı KDV dahil yazıyor. Robot Sepeti sayfası KDV durumunu belirtmiyor.

**KCD1-2 hakkında net karar:** İşlev olarak yeterli. Üç konumlu (EL – 0 – OTO) iş için tek kutuplu, ortası boş bir anahtar yetiyor. Ama **mevcut kontaktör bobinine doğrudan bağlanmak için kanıtlı değil.** İlan değerleri 6 A / 250 V AC ve 10 A / 125 V AC. Bu sayı "bobin gibi endüktif yükü güvenle keser" demek değil. Ayrıca sayfa, bilgilerin "otomatik araçlarla derlendiğini ve satın almadan önce üretici veri sayfasından doğrulanmasını" söylüyor. Bu yüzden:

* Bobin **24 V (veya 50 V AC / 120 V DC altı)** ise: KCD1-2 pilotta kullanılabilir. Önce elle ve ölçüyle üç konumu doğrula.
* Bobin **230 V AC** ise: KCD1-2'nin arka uçları açıkta ve kapakta duruyor. Bu uçlara dokunulabilir şebeke gerilimi gelir. Parmak korumalı pano tipi seçiciye geç veya uçları tam yalıtılı kapakla kapat. Elektrikçi bunu onaylamadan 20'lik sipariş verme.
* Bobin **DC** ve 30 V üstündeyse: kartın röle kontağı (250 V AC / 30 V DC) de uygun değil. Dur ve elektrikçiye sor.

**KCD4:** Gerek yok. İki ayrı kutuplu (6 uç, 10 A / 250 V AC, 30,70 TL, yuva 30×21 mm). Bu işte ikinci kutba ihtiyaç yok. Belgesi KCD1-2'den iyi değil, fiyatı iki katı.

**Belgeli pano tipi seçici – bütçene uyan bulamadım.** Bulduklarım (canlı sayfaya erişemedim, arama sonucundan okudum, güncel doğrula):

| Model | Ne | Fiyat | Stok (arama sonucu) |
|---|---|---|---|
| Schneider XA2EJ33 | 22 mm, 3 konumlu, 2NA, uzun kollu | 421 TL + KDV (≈ 505 TL KDV dahil, %20 varsayımıyla) | "Stoklar tükendi" yazıyordu |
| Schneider XB5AG03 | 22 mm, 3 konum, yerinde kalan, 2NA | 1.596 TL + KDV | "Stoklar tükendi" yazıyordu |
| Schneider XA2AD33 | Senin bulduğun model | Türkiye fiyatı bulamadım | – |

Bütçen 100–120 TL, bu modeller 20 adet için yaklaşık 10.000 TL tutar. Bobine uygunluğu **belgeli** ve bütçene giren pano tipi model bulamadım. Elektrikçi bobin uygunluğunu mevcut kontaktörün veri sayfasından hesaplayabilir. Elindeki ilan genel amper değeri bunun yerine geçmez. MTS-203 ilanını okuyamadım, fiyat ve değer vermiyorum. Kontak yapısını (ON-OFF-ON) ve değerini satıcıdan teyit et.

*Bobin 230 V ve ucuz anahtar istersen:* anahtarı 24 V'luk küçük bir ara röleye bağlamak mümkün, ama her grup için ek parça gerekir. Bu seçeneği ancak elektrikçi önerirse değerlendir.

### 2) Satın almadan önce hangi bilgiyi doğrulayayım?
1. **Her grupta ayrı kontaktör var mı?** Pano fotoğrafı veya saha kontrolüyle 20 kontaktörü say. Bir kontaktör iki grubu çekiyorsa gruplar bağımsız olmaz.
2. **Kontaktör bobini:** AC mi DC mi, kaç volt, kaç VA / watt, bobin uçlarının etiketi. Panoda yazan etiketi fotoğrafla. Fotoğrafta okunmuyorsa uçlara not uydurma.
3. **AT-BA121 besleme gerilimi.** İlan kendi içinde çelişiyor. Ürün adı ve özellik tablosu "12 V / 1 A" diyor. Pin tablosunda IN+ / IN− için "5 V güç girişi" yazıyor. Satıcıya yaz: "Göndereceğiniz kartın fotoğrafını ve kart üstündeki işaretleri gönderin. IN+/IN− kaç volt?" Cevap gelmeden besleme seçme.
4. **Kartın TCP portu ve çalışma modu.** İlan port belirtmiyor. Benzer LC Technology kartlarda Mod 2 için TCP 8080 geçer. AT-BA121'de bunu **pilot kartla** ölç.
5. **Güç kesintisi sonrası röle durumu.** İlan bundan söz etmiyor. Pilotta test edilecek.
6. **5 kartın aynı seriden gelmesi.** İlanda "Kritik Stok" yazıyor. Satıcıya sor: 5 adet stokta mı, hepsi aynı revizyon mu?

### 3) Elektrikçiye ne söyleyeyim?
> "Her aydınlatma grubunun kendi kontaktörü var. Kontaktörleri ve LED sürücü / spot yüklerini olduğu gibi bırakıyorum. Sadece bobin kumandasını değiştiriyoruz.
> Her grup için kapakta 3 konumlu EL–0–OTO anahtarı olacak. EL konumu kumanda fazını doğrudan bobine verir. Wi-Fi kartına hiç bağlı olmayacak. OTO konumu bobine kartın röle kontağı üzerinden gider. 0 konumu bobini ayırır.
> Mevcut kumandalı sistem yeni düzende kullanılmayacak. Bobin devrelerinden **tamamen ayrılması** gerekiyor ki bobine iki kaynak aynı anda bağlı kalmasın.
> Önce 1 gruplu pilot kuralım. Bobin tipi, gerilimi ve VA değerini, kumanda beslemesinin hangi sigortadan geldiğini panodan okuyup bana yazın."

Ayrıntı: `01-Elektrikci-Montaj.md`.

---

## 2. Neden bu düzen?
* **EL yolu Wi-Fi kartına bağlı değil.** PC, modem veya kart enerjisi gitse de mağaza elektriği ve kontaktör kumanda beslemesi varsa 20 grubu ayrı ayrı panodan açıp kapatabilirsin.
* **OTO yolu kartın röle kontağından geçer.** Kart enerjisiz kalırsa röle düşer, bobin enerjisiz kalır, OTO'daki gruplar kapanır. Bu istediğin güvenli yöndür ama kartın enerjisi gidince OTO'daki ışıklar da gider. EL'e alınan grup yanmaya devam eder.
* **Ortada boş konum (0) var.** EL ile OTO yolu aynı anda bobine bağlanamaz.
* **Yük kontaktörlerde kalır.** Kartın rölesi yalnızca küçük bobin akımını taşır. LED sürücü ve spot akımını mevcut kontaktör taşır.

## 3. Yazılım ne gösterir, ne göstermez?
Yardımcı kontak, dijital giriş ve akım sensörü olmadığı için yazılım **gerçek lamba durumunu bilmez** ve selektörün EL/0/OTO konumunu da bilmez. Panelde "son gönderilen komut" ve "kart ulaşılabilir mi" gösterilir. "Yanıyor" yazılmaz. Ekran metin örnekleri: `02-PC-Kurulum-ve-Yazilimci.md`.

Raspberry Pi veya ayrı ESP32 şimdi gerekmiyor. Bunlar ancak şu ihtiyaçlar çıkarsa değerlendirilir: PC kapalıyken saatli otomatik açma-kapama, PC'siz uzaktan erişim, ya da gerçek durum geri bildirimi.

---

## 4. Alışveriş listesi (5 kartlık tam kurulum)

### A. Sayfadan fiyatı okunanlar
| # | Parça | Adet | Birim | Toplam | Not |
|---|---|---|---|---|---|
| 1 | TLS Robotik AT-BA121 | 5 (önce 1) | 561,49 TL | 2.807,45 TL | KDV dahil. Havale 550,26 TL → 2.751,30 TL. "Kritik Stok" |
| 2 | Robot Sepeti KCD1-2 (T33423) | 20 + 4 yedek | 14,62 TL | 350,88 TL | Havale fiyatı 14,18 TL. Sadece bobin koşulu sağlanırsa (bkz. §1) |

### B. Alınacak ama fiyatı araştırılmadı, doğrulamadan sonra sipariş
| Parça | Adet | Doğrulanacak bilgi |
|---|---|---|
| Kart besleme adaptörü / DIN raylı güç kaynağı | 1 veya 2 (5 kart için ortak; pilotta 1 küçük) | Gerilim (12 V mi 5 V mu: satıcı onayı), akım (kart başına ilan 1 A, 5 kart için yeterli pay) |
| Kumanda hattı koruması (küçük otomat veya sigorta) | Kart başına 1 (5 adet) | Bobin VA değerine göre elektrikçi seçer |
| DIN ray klemens (kumanda fazı ve nötr dağıtımı) | ~40 adet, gruplar ve baralar için | Elektrikçi kesit ve sayıyı belirler |
| Kumanda kablosu (0,75–1,0 mm²) ve kablo yüksüğü | Sayıya göre | Elektrikçi |
| Parmak korumalı kart muhafazası / DIN ray kutusu | 5 | Kart boyutu ilanda yok. Kart gelince ölçülür |
| Tam yalıtılı 6,3 mm (veya uyan) kablo ucu | 60 | KCD1-2 uç genişliği ilanda yok. Parça gelince ölçülür |
| Etiketler: kapak üstü 20 adet (1–20) ve kablo işaretleri (K1–K5 / kanal 1–4) | 20 + kablo seti | Bu görseldeki yerleşime göre |
| Kapak delme/yuva ölçüsü | – | KCD1-2 yuva ölçüsü ilanda yok (sadece dış ölçü 23×25 mm). Parça gelince ölç. KCD4 yuvası 30×21 mm |
| USB-TTL dönüştürücü (3,3 V, yedek) | 1 | Normal kullanımda gerekmiyor, kurtarma için. Fiyat doğrulanmadı |

### C. Mevcut panoda doğrulanacak (satın alma değil, bilgi)
* Her gruba ayrı kontaktör var mı (20 adet).
* Kontaktör bobin tipi (AC/DC), gerilimi, VA değeri ve bobin uç etiketleri.
* Kumanda beslemesi nereden geliyor ve hangi sigortayla korunuyor. Tüm bobinler aynı anda çekilirse bu hat yeter mi.
* Mevcut kumandalı sistemin bobin devresine bağlı parçaları (sökülecek).
* Pano içinde ve kapakta yeni 20 anahtar ve 5 kart için yer.
* LED sürücülerin kontaktör kontağı yüklenmesi (ilk açılış akımı) mevcut kontaktör için uygun mu. Bu değişmiyor ama şimdiden çalışıyorsa sorun yok.
* Kartları koyacağın yerde Wi-Fi çekiyor mu (metal pano içi sinyali zayıflatır).

---

## 5. Kurulum sırası (özet)
1. **Hafta 0 – Bilgi:** §2'deki 6 maddeyi tamamla. Satıcıya kart fotoğrafı için yaz.
2. **Pilot sipariş:** 1 kart + 2 KCD1-2.
3. **Elektrikçi, 1 grupta kart olmadan test:** anahtar EL ve 0 ile kontaktörü çeksin. (`03-Kabul-Testi.md` Aşama A)
4. **Kartı mağaza Wi-Fi'ına tanıt, IP'yi sabitle, bir kanalı dene.** (`02-...md`)
5. **Pilot kabul testi:** kartın enerjisi kesikken EL/0, OTO'da PC, Wi-Fi/güç kesintileri. (`03-...md`)
6. **Pilot geçerse** 4 kart + 18 anahtar sipariş et ve kalan 19 grubu sırayla kur. Her grup kendi testinden geçsin.
7. **Etiketleme ve teslim:** 20 grubun kart/kanal eşleştirme tablosunu panoya ve PC'ye bırak.

## 6. Görseller
* `gorseller/panel_closeup.png` ve `gorseller/panel_closeup_etiketli.png` – kapaktaki anahtar, Wi-Fi kartı, kontaktör, LED sürücü ve kablo yolları.
* `gorseller/kapak_20_anahtar.png` – kapakta numaralı 20 anahtar yerleşimi.

**Önemli:** Bunlar bilgisayarda hazırlanmış 3B referans modelidir. Gerçek ürün fotoğrafı değildir. Bu klasöre gerçek cihaz fotoğrafı eklenmedi. Kontaktör, LED sürücü ve kart ölçüleri genel/yaklaşıktır. Klemens numarası yazılmadı. Terminal sırası şematiktir. Elektrikçi bağlantıyı cihazın gerçek etiketine ve veri sayfasına göre yapar.

## 7. Kaynaklar (2 Aralık 2026'da okundu)
* [TLS Robotik AT-BA121](https://www.tlsrobotik.com/esp8266-esp-01-12v-4-kanalli-wifi-role-modulu-akilli-ev-uzaktan-kontrol-anahtari)
* [Robot Sepeti KCD1-2](https://www.robotsepeti.com/kcd1-2-on-off-on-uc-konumlu-isiksiz-anahtar)
* [Robot Sepeti KCD4](https://www.robotsepeti.com/kcd4-on-off-on-uc-konumlu-isiksiz-anahtar)
* [Schneider eShop: XA2EJ33](https://eshop.se.com/tr/secici-buton-o22-uzun-mandalli-3-konumlu-2na-xa2ej33.html) ve [XB5AG03](https://eshop.se.com/tr/harmony-xb5-anahtar-selektor-plastik-siyah-22-anahtar-455-3-pozisyonlu-yerinde-kal-2-no-xb5ag03.html): bu iki sayfaya doğrudan erişemedim, fiyat ve stok arama sonucundan.
