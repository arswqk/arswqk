# Doğu Cephesi: Sahte Yüzler

Tarayıcıda çalışan, birinci şahıs 3D askerlik ve gerilim oyunu.

Üçüncü Dünya Savaşı bir gecede patladı. Bütün nükleer bombalar ve füzeler imha edildi, savaş tüfekle sürüyor. Türkiye'nin doğu cephesinde, 47. Hudut Taburu'nda yedi gün geçiriyorsun. Karşıda Demir Pakt, yollarda teröristler, bataklığın altında ise insan yüzü giyen yaratıklar var. Yanındaki asker de komutanın da onlardan biri olabilir.

Taburlar, kişiler ve düşman birlikleri kurgudur.

## Çalıştırma

Kurulum ve derleme yok. `index.html` dosyasını güncel bir tarayıcıda aç (WebGL 2 gerekir). Yerel sunucu istersen:

```
python3 -m http.server 8000
```

## Yedi gün

| Gün | Olanlar |
| --- | --- |
| 1. Kalk Borusu | Kalk, içtima, kahvaltı, engelli parkur, çay ocağı, gece kule nöbeti |
| 2. Eksik Var | Sabah sporu, boş yatak, atış poligonu, nizamiyede parola nöbeti |
| 3. Pusu | El bombası eğitimi, kamyonla devriye, köyde terörist pususu, koğuşta sorgu |
| 4. Albay | Baskın evi, yemek yemeyen albay, siper savunması, delil toplama |
| 5. Yerin Altı | Bozuk karavana, üç yuvaya patlayıcı, birbirini suçlayan iki komutan |
| 6. Kuşatma | Tel ve mevzi onarımı, son kahve, dört dalgalık gece saldırısı |
| 7. Son İçtima | Tünel, iki Memo, İlk Yüz ve üç farklı son |

Sahte yüzün kim olduğu bazı günlerde her oyunda değişir. Yanlış kişiyi suçlamanın bedeli vardır. Hikâyeden ayrı olarak dalga dalga süren Sonsuz Nöbet modu da var.

## Kontroller

| Tuş | İş |
| --- | --- |
| W A S D, Shift | Yürü, koş |
| Boşluk, C, Z | Zıpla veya tırman, çömel, yere yat |
| Sol tık, sağ tık | Ateş et veya yudumla, nişan al |
| E | Etkileşim, konuşmayı geç |
| R, G, Q | Şarjör, el bombası, silahı indir |
| F, H, J | Fener, ilk yardım, defter |
| P veya Escape | Mola |

Telefonda ekrandaki çubuk ve düğmeler kullanılır. Yatay tutmak daha rahattır.

## Dosyalar

- `js/cekirdek.js`: zaman, girdi, ayarlar, kayıt
- `js/dokular.js`, `js/esyalar.js`: kodla üretilen dokular, eşyalar, silahlar ve yemekler
- `js/govde.js`, `js/karakter.js`: insan ve yaratık gövdeleri, animasyon
- `js/dunya.js`, `js/tunel.js`: arazi, üs, köy, bataklık, hava durumu, yer altı
- `js/gorsel.js`, `js/ses.js`: ışık, parçacık, ekran efektleri, sentezlenen sesler
- `js/oyuncu.js`, `js/savas.js`: oyuncu, silahlar, düşman davranışı
- `js/hikaye.js`, `js/etkinlik.js`, `js/gunler.js`: kişiler, gazeteler, eğitimler, yedi günün senaryosu
- `js/arayuz.js`, `js/oyun.js`: ekranlar, ana döngü, gün akışı

Model, doku ve ses dosyası yoktur, hepsi kodla üretilir. Tek bağımlılık [three.js](https://threejs.org) (MIT, `js/vendor`).

İlerleme tarayıcıda saklanır. Her bölümün başında kendiliğinden kaydedilir.
