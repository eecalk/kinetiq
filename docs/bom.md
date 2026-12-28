# Başlangıç alışveriş listesi

Pompa gerekmiyor. İlk aşama USB ile beslenen sensör ve bilgisayarda titreşim ölçümü. İkinci aşama kablosuz ağ ve enerji hasadı. Fiyat/stok mağazaya göre değişir; bu liste teknik seçimdir.

## Şimdi al / evde varsa kullan

| Adet | Parça | Amaç |
|---:|---|---|
| 1 | ESP32-WROOM-32 DevKit (30 pin; mümkünse USB-C veri portlu) | Veri toplama |
| 1 | ADXL345 GY-291 3 eksen ivmeölçer, pinleri lehimli | Titreşim ölçümü |
| 1 | Breadboard 830 nokta | Lehim gerektirmeyen prototip |
| 1 set | 20 cm Dupont jumper, erkek-erkek ve dişi-erkek | Bağlantılar |
| 1 | Kartın portuna uygun veri aktarabilen USB kablo | Mac bağlantısı, USB besleme |
| 1 | Korumalı 5 V USB fan (evde varsa kullan) veya muhafazalı titreşim motoru | Pompasız test kaynağı |
| 1 | Küçük rijit montaj plakası/uygun klips ve plastik ayırıcı | Sabit gövdeye sensör sabitleme |
| 1 | Dijital multimetre | Gerilim/bağlantı kontrolü |

## Sonraki alışveriş (ilk verilerden sonra)

- 1 ek ESP32 DevKit: ağ geçidi; sürekli USB besleme.
- 2 adet kablolu 27 mm pasif piezo disk: yalnızca ilk enerji deneyi; gerçek hasatçı için rezonans ve güç ölçümü gerekli.
- Uygun giriş gerilimli enerji hasadı eval/breakout kartı (LTC3588-1 aday).
- Regülatör, akım sınırlama/koruma, uygun düşük ESR ve düşük kaçaklı süperkapasitör, histerezisli gerilim denetleyicisi ve yük anahtarı: ölçümle boyutlandırılacak; henüz sipariş verme.
- Gerekirse osiloskop ve güç/akım ölçer: önce ödünç alınabilir.

Örnek satıcı sayfaları:
- https://www.direnc.net/gy-291-adxl345-dijital-3-eksen-ivme-sensoru
- https://www.direnc.net/tekli-breadboard
- https://www.direnc.net/jumper-kablo
- https://atolyeelektronik.com/products/esp32-wroom-32-gelistirme-karti-30-pin-wifi-bluetooth
- https://roboyol.com/yeni-urunler/27mmpiezodisc5cmcable
