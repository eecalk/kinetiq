# KinetIQ — genişletilmiş malzeme listesi (bench rig v0.2 taslağı)

Gerçek pompa olmadan tekrarlanabilir, düşük voltajlı motor/titreşim test platformu. Aşağıdaki miktarlar başlangıç laboratuvarı içindir; elektronik ve enerji hasadı tasarımı henüz fiziksel olarak doğrulanmamıştır.

## A. Kontrol, ölçüm, ağ

| Adet | Parça | Kullanım |
|---:|---|---|
| 3 | ESP32-WROOM-32 DevKit, USB-C ve veri destekli | Motor kontrolcü, sensör düğümü, ağ geçidi |
| 2 | ADXL345 GY-291, lehimli pinli 3.3 V uyumlu breakout | Motor gövdesi ve test plakası / ikinci düğüm |
| 1 | DRV8833 DC motor sürücü breakout | 3.3 V lojik kontrollü PWM; gerçek kartın pinout ve akım değerleri doğrulanmalı |
| 1 | INA219 akım/gerilim ölçüm modülü | Motor besleme hattı ortalama güç eğilimi; mikrovat enerji hasadı/ESP32 RF ani akım için tek başına yeterli değil |
| 1 | 10 kΩ lineer potansiyometre | Motor kontrol komutu |
| 1 | DS18B20 sıcaklık sensörü, 4.7 kΩ pull-up | Gövde sıcaklığını takip etmek (isteğe bağlı) |
| 2 | 830 nokta breadboard | Kontrol ve ayrı ölçüm prototipleri |
| 3 set | 20 cm jumper (erkek-erkek, dişi-erkek, dişi-dişi) | Bağlantı |
| 3 | Veri destekli USB kablosu, karta uygun | Programlama ve güç |

## B. Mekanik test sehpası

| Adet | Parça | Kullanım |
|---:|---|---|
| 1 | FC260 3–6 V DC titreşim motoru, fabrika eksantrikli | Ana titreşim kaynağı |
| 1 | FF-030 3–6 V DC titreşim motoru, fabrika eksantrikli | Farklı titreşim kaynağı; isteğe bağlı yedek |
| 1 | 5 V akım sınırlamalı, güvenilir DC besleme; motorun kalkış akımıyla uyumlu | Motorun bağımsız beslenmesi |
| 1 | DC aç/kapa anahtarı ve uygun akım koruması | Fiziksel kesme |
| 1 | 200 × 150 mm civarı alüminyum test plakası, yaklaşık 3–5 mm kalınlık | Örnek başlangıç boyutu; rezonans ölçülmeli |
| 1 | Rijit taban, kauçuk ayak, uygun motor tutucu, montaj vidaları | Sabit/düşük hareketli kurulum |
| 1 | Sağlam koruyucu muhafaza, kablo geçişleri ve terminal | Fabrika eksantriğinin ve dönen parçaların bütünüyle korunması |

Motoru doğrudan GPIO'ya bağlama. Fabrika ağırlığını değiştirme, yeni ağırlık ekleme veya kapaksız döndürme. Kapak yalnızca güç kesildikten sonra açılabilir. PWM duty cycle gerçek RPM değildir; mil hızını ayrı doğrulamadan RPM olarak raporlama. Motoru düşük duty cycle'da durdurup zorlamamak, sıcaklık ve akım sınırlarını veri sayfasına göre doğrulamak gerekir.

## C. Enerji hasadı ve depolama (ayrı prototip)

| Adet | Parça | Kullanım |
|---:|---|---|
| 4 | 27 mm kablolu pasif piezo diski | Düşük maliyetli deney; aynı tipten tekrar ölçümleri |
| 2 | 5.5 V 0.1 F süperkapasitör | Daha hızlı şarj eğrisi deneyi |
| 1 | 5.5 V 1 F süperkapasitör | Daha uzun şarj eğrisi deneyi |
| 2 | 2.7 V 1 F süperkapasitör | Ayrı düşük gerilimli depolama deneyi; 3.3 V çıkışa bağlanmaz, seri dizme yok |
| 10 + 10 | 1N5819 Schottky ve 1N4148 diyot | Ayrı doğrultma karşılaştırması; kaçak, ileri gerilim ve ters gerilim limitlerini kontrol et |
| 1 set | 1 kΩ, 10 kΩ, 100 kΩ, 1 MΩ direnç, tercihen 1% | Yük ve ölçüm deneyi |
| 1 set | 100 nF seramik; 10, 100 ve 470 µF / 25 V kondansatör | Besleme filtreleme, küçük depolama deneyleri; ölçülen gerilime göre seç |
| 1 (aday) | LTC3588-1 hazır enerji hasadı değerlendirme kartı, ör. DC1459B-A | Korumalı güç hasadı deneyi; tedarik/fiyat ve giriş/çıkış uyumu doğrulanmadan satın alma |
| 1 (sonra) | Düşük boşta akımlı regülatör, histerezisli gerilim gözetleyici/yük anahtarı | Gerilim eşiğinde sensör açma; ölçümle boyutlandırılacak |

0.1 F ve 1 F parçalar **karakterizasyon** içindir; özellikle 5.5 V yedekleme kapasitörleri yüksek ESR olabilir. Uygun ESR/kaçak ve akım özellikleri doğrulanmamışsa ESP32'nin RF akımını beslemek için kullanma. Piezo çıkışı yüksek gerilim darbeleri üretebilir. Önce yüksek empedanslı uygun ölçüm cihazıyla çıkışı karakterize et, ardından bileşen sınırlarına göre korumalı doğrultma ve akım sınırlı şarj aşaması tasarla. Ham piezoyu GPIO'ya veya kapasitöre doğrudan bağlama. Kapasitörü kutup yönü ve anma gerilimine uygun, güvenilir OVP/akım sınırlaması ile şarj et; kısa devre etme, güvenli dirençli deşarj kullan. Hazır PMIC'nin depolama bağlantı noktası ve kapasitans uyumunu üretici kılavuzundan doğrula. İlk deneylerde motor ve sensör USB/DC üzerinden bağımsız beslenir.

## D. Laboratuvar araçları (varsa kullan / ödünç al)

- Dijital multimetre (DC/AC, direnç, uygun ölçüm kategorisi ve gerilim sınırları)
- Ayarlanabilir akım sınırlamalı laboratuvar güç kaynağı
- Osiloskop ve uygun yüksek empedanslı prob (piezo dalga şekli için)
- Akım profilleyici (ESP32 wake/radio toplam enerji ve tepe akımı; INA219 RF burst ölçümünü garanti etmez)
- Lehim istasyonu, lehim, makaron ve terminal blokları
- İsteğe bağlı optik takometre; yalnızca koruyucu açık olmadan güvenli optik erişim mümkünse

## Örnek tedarik bağlantıları (fiyat/stok değişebilir)

- ESP32: https://www.direnc.net/esp32-wroom-wifi-bluetooth-board
- ADXL345: https://www.direnc.net/gy-291-adxl345-dijital-3-eksen-ivme-sensoru
- FC260: https://www.motorobit.com/fc260-3-6v-titresim-motoru
- FF-030: https://www.ankarobot.com/ff-030-3-6v-titresim-motoru-2445
- DRV8833: https://www.ulutaselektronik.com/urun/drv8833-2-kanal-dc-motor-surucu-modulu
- INA219: https://www.ulutaselektronik.com/urun/ina219-i2c-cift-yonlu-akim-sensoru-modulu
- Piezo: https://roboyol.com/yeni-urunler/27mmpiezodisc5cmcable
- 0.1 F 5.5 V: https://www.motorobit.com/01f-55v-kondansator-pil-super-kapasitor
- 1 F 5.5 V: https://www.motorobit.com/1f-55v-kondansator-pil-super-kapasitor
- 1 F 2.7 V: https://roboyol.com/components/1f2.7vsupercap
- PMIC değerlendirme kartı: https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/dc1459b-a.html
