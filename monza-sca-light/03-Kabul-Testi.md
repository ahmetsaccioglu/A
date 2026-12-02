# Kabul testi – önce 1 kart + 1 anahtar (pilot grup), sonra kalan 19 grup

Testi **elektrikçi** ve **proje sahibi** birlikte yapar. Her adımda beklenen sonuç yazılı. Beklenenden farklıysa o adımda dur, sonraki aşamaya geçme.

**Pilot kurulum:** 1 grup (Grup 1) = 1 kontaktör + 1 selektör (EL–0–OTO) + AT-BA121'in 1. kanalı. Yük (LED sürücü veya spot) bağlı. Hazırlık: kartın IP'si sabit, kanal 1 elle denenmiş (`02-...md` §3).

Sonuç sütununa ✔ / ✘ ve not yaz.

## Aşama A – Kart yokken (sadece selektör + bobin)
| # | Adım | Beklenen | Sonuç |
|---|---|---|---|
| A1 | Kartın enerjisi **hiç bağlı değil**. Selektör **0**. | Kontaktör bırakmış, grup kapalı. Bobin uçlarında gerilim yok. | |
| A2 | Selektör **EL**. | Kontaktör çeker, grup yanar. Bobin gerilimi anma değerinde. | |
| A3 | Selektör **0**. | Kontaktör bırakır, grup söner. | |
| A4 | Selektör **OTO** (kart enerjisiz). | Kontaktör çekmez, grup kapalı. Bobinde gerilim yok. | |
| A5 | Selektörü elle 5 kez EL–0–OTO–0–EL döndür. | Üç konum **kalıcı**. Elini çekince yerinde kalır (yaylı değil). Konumlar arasında gerilim sıçraması veya takılma yok. | |
| A6 | Çoklu ölçerle: EL'de ortak uç ↔ EL ucu süreklilik, 0'da hiçbir uca süreklilik yok, OTO'da ortak ↔ OTO ucu. | Üç konum doğrulandı. | |

## Aşama B – Kartın enerjisi KESİKKEN EL ile açma ve 0 ile kapatma (zorunlu)
Kartın beslemesi **ayrılmış/kapalı**, Wi-Fi ışığı sönük. PC ve modem kapalı olabilir.
| # | Adım | Beklenen | Sonuç |
|---|---|---|---|
| B1 | Selektör EL. | Grup yanar. Kartın enerjisi olmadan çalışıyor. | |
| B2 | Selektör 0. | Grup söner. | |
| B3 | Aynısı modem kapalı ve PC kapalıyken. | Aynı sonuç. | |

> Bu aşama geçmezse kurulumu **kabul etme.** EL yolunun kart enerjisinden bağımsız olması projenin ana şartıdır.

## Aşama C – OTO'da PC'den aç/kapat
Kart enerjili, Wi-Fi bağlı, PC açık. Selektör **OTO**.
| # | Adım | Beklenen | Sonuç |
|---|---|---|---|
| C1 | SCA-LIGHT'tan Grup 1 AÇ. | Kart rölesi tıklar, kontaktör çeker, grup yanar. Panelde "son komut AÇ" görünür, "yanıyor" yazmaz. | |
| C2 | Grup 1 KAPAT. | Kontaktör bırakır, grup söner. | |
| C3 | Ardışık 10 kez AÇ/KAPAT, kısa aralıkla. | Her komut karşılık bulur, takılma yok. | |
| C4 | Başka bir kartın/kanalın komutunu gönder (varsa). | Diğer grup etkilenmez. | |
| C5 | Selektör 0'dayken SCA-LIGHT'tan AÇ gönder. | Grup yanmaz (0 kapatır). Panel yine "son komut AÇ" der; **lamba durumu bilinmiyor** uyarısı görünür. | |
| C6 | Selektör EL'deyken SCA-LIGHT'tan KAPAT gönder. | Grup yanmaya devam eder (EL, SCA-LIGHT'ı devre dışı bırakır). Panel yine yalnız "son komut KAPAT" der. | |

## Aşama D – Kesintiler
| # | Adım | Beklenen | Sonuç |
|---|---|---|---|
| D1 | OTO'da grup AÇIKken **Wi-Fi'ı kes** (modemi kapat). | Kart bağlantıyı kaybeder (D6 LED sönük/yanıp söner). Röle durumu **ne oluyor** not et: açık mı kalıyor, kapanıyor mu? *(ilanda yok)* | |
| D2 | Wi-Fi'ı geri aç. | Kart kendisi yeniden bağlanır (D6 yavaş yanıp söner). Bağlanma süresi: ____ sn. PC yeniden komut verebilir. | |
| D3 | Wi-Fi kesikken SCA-LIGHT'tan komut gönder. | Panel "GÖNDERİLEMEDİ – kart ulaşılamıyor" der, ve EL ile açılabileceğini söyler. | |
| D4 | OTO'da grup AÇIKken **PC'yi kapat**. | Grup durumu: ________ (not et). EL/0 hâlâ çalışır. | |
| D5 | **Kart beslemesini kes** (OTO'da grup açıkken). | Röle düşer, grup **kapanır** (OTO). Selektörü EL'e al: grup açılır. | |
| D6 | **Mağaza elektriğini kes ve geri ver** (OTO'da grup AÇIKken). Sonra grup AÇIK/KAPALI? | Kontaktör düştü. Elektrik geldiğinde kartın rölesi **açılıyor mu, kapalı mı kalıyor?** Sonucu yaz: ________ . Ilanda yok. Sonuca göre "PC açılışında durumu tekrar gönder" kararı alınır. | |
| D7 | D6'dan sonra **PC kendiliğinden açılıyor mu** (BIOS ayarı) ve SCA-LIGHT kendiliğinden başlıyor mu? | Evet / Hayır: ____ | |
| D8 | Elektrik geldikten sonra kart Wi-Fi'a ne zaman bağlanıyor? | ____ sn. İlk komut o süreden sonra gitmeli. | |

## Aşama E – EL → OTO geçişinde ışık ne yapar
Selektör ortadan (0) geçerek EL'den OTO'ya döner. Bobin **kısa süre** enerjisiz kalır.
| # | Başlangıç | İşlem | Beklenen | Sonuç |
|---|---|---|---|---|
| E1 | EL (yanıyor), kart rölesi **kapalı** | EL → 0 → OTO | Grup söner ve **sönük kalır** | |
| E2 | EL (yanıyor), kart rölesi **açık** (SCA-LIGHT AÇ gönderilmiş) | EL → OTO (0'dan hızlıca geç) | Kontaktör kısa bırakıp yeniden çekebilir. Grup **yanık görünür** ama kısa kesinti, kontaktör sesi, LED sürücüde yeniden açılış olabilir. Süre: ____ sn | |
| E3 | OTO, rölesi açık | OTO → EL | Kesintisiz, grup yanık kalır | |
| E4 | EL'de grup yanıyor | SCA-LIGHT'tan KAPAT gönder, sonra EL → OTO | Grup söner (röle kapalı) | |

Bu davranış normal. Kullanıcıya şunu söyle: **"EL'den OTO'ya dönünce ışık, SCA-LIGHT'ta en son gönderilen komuta göre açık veya kapalı olur."** Bunu panodaki ve ekrandaki kısa notta belirt.

## Aşama F – Kabul kriteri (pilot)
Hepsi ✔ ise pilot kabul. Özellikle:
* B1–B3 (kart enerjisiz EL/0) **zorunlu**.
* C1–C2 (OTO'da PC ile aç/kapat).
* D3 (hata mesajı doğru) ve D5 (kart enerjisi gidince OTO'da grup kapanır, EL ile açılır).
* D1, D4, D6 sonuçları **not edildi** (ilanda olmayan davranışlar).

## Kalan 19 gruba geçiş planı
1. Pilot kabul edilir. Sonuçları (özellikle D1, D4, D6, E2) yazıya dök. Kart besleme gerilimi, port ve mod kesinleşir.
2. **Kart 1'in kalan 3 kanalı (Grup 2–4):** her grup için Aşama A–B (kart yokken veya kart enerjisizken), sonra C ve E. Aşama D'yi kart başına bir kez tekrarla.
3. **Kart 2–5 (Grup 5–20):** her kart için: kartı kur, IP rezerve et, etiketle, kanal kanal Aşama B ve C. Her kartın D5'ini (kart enerjisi kesikken EL/0) ve D3'ünü bir kez uygula.
4. **Her grup bittiğinde:** kapak etiketi, kart/kanal eşleştirme tablosu ve kablo işareti doğru mu kontrol et.
5. **Son kontrol:** tüm gruplar 0'dayken "Hepsini aç" → hiçbir grup yanmaz. Tüm gruplar OTO'dayken "Hepsini aç" (0,3 sn aralıkla) → 20 grup yanar, kumanda hattı sigortası atmaz. Sonra tüm gruplar EL ile ayrı ayrı aç/kapat.
6. **Ayrı kart kayıt tablosu:** her kartın MAC, IP, besleme noktası, test tarihi.

## Tutanak
Tarih: ____ · Test eden: ____ · Pilot grup: ____ · Kontaktör bobini: ____ · Kart besleme gerilimi: ____ · TCP port/mod: ____ · D1: ____ · D4: ____ · D6: ____ · E2: ____
