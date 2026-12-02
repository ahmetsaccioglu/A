# Elektrikçi için montaj tarifi – Monza Mobilya Kayseri, 20 gruplu aydınlatma kumandası

Bu belge yetkili elektrik teknisyeni içindir. Cihaz modelleri (kontaktör, LED sürücü) bu aşamada bilinmiyor. **Bağlantı numaralarını, uç etiketlerini ve değerleri sahadaki gerçek cihaz etiketinden ve veri sayfasından alın.** Aşağıda yalnızca işlev tarifi var. Çizimdeki klemens sıraları şematiktir.

## 1. Amaç ve sınırlar
* 20 bağımsız grup. Her grubun kendi kontaktörü olmalı (bkz. §2, ilk iş).
* Her grup için panoda kalıcı **EL – 0 – OTO** seçimi:
  * **EL:** kontaktör bobini panodan, doğrudan kumanda fazından beslenir. **Wi-Fi kartının enerjisine veya röle kontağına bağlı değildir.**
  * **0:** bobin ayrılır, grup kapalı.
  * **OTO:** bobin, Wi-Fi röle kartının o kanalının kontağı üzerinden beslenir (SCA-LIGHT kumandası).
* LED şerit sürücülerinin ve spotların yükünü **mevcut kontaktörler** taşır. Kartın rölesi sadece bobin akımını taşır.
* Mevcut kumandalı sistem yeni düzende kullanılmaz.
* Geri bildirim yok: yardımcı kontak, dijital giriş modülü ve akım sensörü kullanılmıyor.

## 2. Saha doğrulaması (montajdan önce, yazılı not alın)
1. **20 grubun her biri için ayrı kontaktör olduğunu** pano fotoğrafı veya sahada fiziksel kontrolle doğrulayın. İki grubu tek kontaktör çekiyorsa durumu proje sahibine bildirin.
2. Her kontaktör için bobin etiketinden: **AC/DC, anma gerilimi, çekme ve tutma VA/W değeri, uç etiketleri.** Okunamayan etiketi tahmin etmeyin, fotoğrafını gönderin.
3. Kumanda beslemesinin kaynağı ve koruma elemanı. 20 bobinin birlikte çekme akımı ve sıralı açma ihtiyacı (kartların hepsi aynı anda çalışırsa kumanda hattı yetmeyebilir; yazılım gruplara 0,3 sn aralıkla komut gönderecek).
4. **Mevcut kumandalı sistemin** bobin devresindeki bağlantıları: tamamen ayrılıp güvenceye alınacak (bobine ikinci kaynak bağlı kalmayacak).
5. Kontaktör kontaklarının LED sürücü ilk açılış akımına uygunluğu (mevcut düzende zaten çalışıyorsa değişmiyor).
6. Kapakta 20 anahtar ve pano içinde 5 kart için yer.
7. Şebeke gerilimi bobin ise (230 V AC): kapaktaki anahtar uçlarının **dokunmaya karşı korunması** (tam yalıtılı uç, kapak). Bobin ≤ 50 V AC / 120 V DC ise elektrikçi karar verir.

## 3. Bir grubun bağlantısı (işlev tarifi)

Tanımlar:
* **K-faz:** bobinin çalışma geriliminin faz (veya +) hattı. Kumanda koruması (küçük otomat veya sigorta) üzerinden gelir. Kart başına bir koruma önerilir (4 grup).
* **K-nötr:** bobinin dönüş hattı (nötr veya 0 V).
* **Selektör:** üç konumlu, kalıcı (EL–0–OTO). Tek kutuplu, ortası boş.
  * Selektörün **ortak ucu** bobine gider.
  * EL ucu K-faza, OTO ucu kart rölesine gider.
* **Kart rölesi:** AT-BA121'in bir kanalı. İlana göre her kanalın COM, NC ve NO ucu var. Kullandığımız uçlar: **COM** ve **NO**. NC kullanılmaz.

```
 K-faz ──┬───────────────────────────────► Selektör EL ucu
         │
         └─► Kart rölesi COM   Kart rölesi NO ─► Selektör OTO ucu

 Selektör ORTAK ucu ───────────────────► Kontaktör bobini (faz/+ tarafı)
 Kontaktör bobini diğer ucu ───────────► K-nötr
```

**Neden böyle çalışır:**

| Selektör konumu | Bobine ne gelir | Sonuç |
|---|---|---|
| EL | K-faz doğrudan, kart yok | Kontaktör çeker, grup yanar. PC/modem/kart enerjisi gitse de çalışır |
| 0 | Hiçbir şey | Grup kapalı |
| OTO | Kart rölesi kapalıysa K-faz, açıksa hiçbir şey | Röle komutuna göre. Kart enerjisiz ise grup kapalı |

EL ve OTO aynı anda bobine bağlanamaz çünkü ortak uç aynı anda yalnız bir yana bağlanır. Ortadaki konumda hiçbirine bağlı değildir.

**Güç hattı** (bu bağlantıyı değiştirmeyin): şebeke → kontaktör ana kontağı → LED sürücü / trafo → LED şerit; spot grupları da kendi kontaktörlerinden beslenir. Kart ve selektör güç hattına hiç dokunmaz.

### Görselde gösterilen kablo renkleri
Renkler **şematik anlatım içindir.** Sahada yürürlükteki renk standardına göre seçin.

| Renk (görselde) | Anlamı |
|---|---|
| Kahverengi ince | K-faz (kumanda fazı): koruma elemanından kart röle COM ucuna |
| Turuncu | EL yolu: K-faz → selektör EL ucu |
| Mor | OTO yolu: kart röle NO → selektör OTO ucu |
| Beyaz | Selektör ortak ucu → kontaktör bobini |
| Mavi | K-nötr → bobin diğer ucu |
| Kalın siyah/kahverengi | Aydınlatma güç hattı (kontaktör → LED sürücü) |
| İnce kırmızı/siyah | Kart besleme (gerilim doğrulanana kadar belirsiz) |

## 4. Kart (AT-BA121) için notlar
* İlan: kart beslemesi 12 V / 1 A. Aynı ilanda IN+ / IN− "5 V" yazıyor. **Kart eline geçince kart üstündeki yazıyı, röle gövdesindeki bobin gerilimini okuyun ve satıcıdan yazılı teyit alın.** Yanlış gerilim kartı yakabilir.
* İlana göre röle kontağı: 250 V AC / 30 V DC, 10 A. Bobin DC ve 30 V üstündeyse kartı kullanmayın.
* Kart çıplak PCB'dir. Röle kontak klemenslerine bobin gerilimi gelecek. **Parmak korumalı muhafazaya** alın. Kart ölçüsü ilanda yok. Gelince ölçün.
* Metal pano içinde Wi-Fi zayıflar. Kartı kapağa yakın veya anten tarafı serbest yerleştirin, gerekirse pilotta sinyali deneyin.
* ESP-01 tarafı 3,3 V mantık. Normal kullanımda USB-TTL gerekmiyor. UART pinleri (5V, GND, TX, RX) kurtarma içindir.
* Kartın iki rezerv jumper kapağı var. İlan, normal kullanımda alt uca (RX–RX1, TX–TX1) takılı olmasını söylüyor. Bu ayara dokunmayın.
* Bobin AC ise kart rölesi ve selektör kontağı küçük bobin akımını anahtarlar. Bobin DC ise kontak ömrü için bobinin kendi söndürme elemanı (diyot/varistör) var mı kontrol edin.

## 5. Selektör için notlar
* Seçilen model KCD1-2 ise: üç ucun hangisinin ortak olduğunu ilan söylemiyor. **Çoklu ölçerle süreklilik konumunda bulun:** ortak uç, kol bir yana çevrilince bir uçla, diğer yana çevrilince diğer uçla temas eder, ortada hiçbiriyle temas etmez.
* Üç konumun **kalıcı** (yaylı olmayan) olduğunu elle deneyin. İlan "ON-OFF-ON rocker" diyor, kalıcı veya yaylı olduğunu yazmıyor.
* Anahtarın bobin gerilimi ve akımında yeterli olduğunu **üretici veri sayfasından** teyit edin. İlandaki 6 A / 250 V AC (10 A / 125 V AC) tek başına kanıt değildir.
* Kapak yuva ölçüsü ilanda yok (dış ölçü 23×25 mm). Parça gelince ölçün.
* Pano tipi 22 mm seçiciye geçilirse (örn. 2NA, 3 konumlu, kalıcı): EL için bir kontak, OTO için ikinci kontak kullanılır. Bu durumda "ortak uç" yoktur: kontak 1 → K-faz ile bobin arası, kontak 2 → kart NO ile bobin arası. Kontak değerini (AC-15 / DC-13) üretici belgesinden doğrulayın.

## 6. Montaj sırası
1. Enerjiyi kesin, kilitleyin, gerilim yokluğunu ölçün.
2. §2 doğrulamasını tamamlayın.
3. **Pilot grup:** önce yalnızca selektör + bobin (kart yok): EL'de çeker, 0'da bırakır, OTO'da bobine hiçbir şey gelmez. Bunu ölçüyle doğrulayın.
4. Kartı besleyin ve muhafazaya alın. Kablo bağlantısı: COM'a K-faz, NO'dan selektör OTO ucuna.
5. `03-Kabul-Testi.md` Aşama A–E'yi pilot grupta geçin.
6. Geçerse kalan 19 grubu aynı bağlantıyla yapın. Her kart bittikçe testini tekrarlayın.
7. Kapakta etiketleyin (görseldeki yerleşim). Kart/kanal eşleştirme tablosunu panoya asın: `kod/gruplar.csv`.

## 7. Bu tarifte olmayan, sizin doğrulayacağınız şeyler
* Bobin uç etiketleri ve gerçek klemens numaraları (genellikle A1/A2 yazar ama etikete bakın).
* Kumanda hattı koruması değeri ve eğrisi.
* Kart ve kapak muhafaza ölçüleri.
* Kontaktör kontaklarının LED yükü için uygunluğu.
