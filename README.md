# Doğu Cephesi: Sahte Yüzler

Tarayıcıda çalışan, birinci şahıs 3D askerlik ve gerilim oyunu.

Üçüncü Dünya Savaşı bir gecede patladı. Bütün nükleer bombalar ve füzeler imha edildi, savaş tüfekle sürüyor. Türkiye'nin doğu cephesinin Akdeniz ucunda, Hatay'da, İskenderun ile Antakya arasındaki 47. Hudut Taburu'nda yedi gün geçiriyorsun. Karşıda Demir Pakt, yollarda teröristler, bataklığın altında ise insan yüzü giyen yaratıklar var. Yanındaki asker de komutanın da onlardan biri olabilir.

Olaylar, sınırlar, ordular ve kişiler kurmacadır.

## Çalıştırma

Kurulum ve derleme yok. `index.html` dosyasını güncel bir tarayıcıda aç (WebGL 2 gerekir). Yerel sunucu istersen:

```
python3 -m http.server 8000
```

## Web sitesi

Depo olduğu gibi GitHub Pages'te çalışır: Settings, Pages, "Deploy from a branch", dal olarak bu dal, klasör olarak `/ (root)`, Save. Birkaç dakika sonra oyun `https://arswqk.github.io/arswqk/` adresinde açılır. Kendi alan adın varsa aynı sayfadaki "Custom domain" kutusuna yazılır.

## Diller

Menüden Türkçe, İngilizce ya da Almanca seçilir. Bayrak, kışlanın bölgesi, haritalar, tabelalar ve memleketler dille birlikte değişir: Türkçede Hatay, İngilizcede Kent, Almancada Vorpommern. Kayıt ortaktır. Kod Türkçe yazılıdır, `js/dil.js` ekrana giden metni `js/dil/<dil>.js` sözlüğünden çevirir. Türkçe bir cümle değişirse sözlükteki karşılığı da değişmelidir.

## Yedi gün

| Gün | Olanlar |
| --- | --- |
| 1. Kalk Borusu | Kalk, içtima, kahvaltı, engelli parkur, çay ocağı, 3. Bölük'le akşam erzağı, gece kule nöbeti |
| 2. Eksik Var | Sabah sporu, boş yatak, atış poligonu, nizamiyede parola nöbeti |
| 3. Pusu | Şafakta tarla, el bombası eğitimi, kamyonla devriye, köyde terörist pususu, koğuşta sorgu |
| 4. Albay | Baskın evi, yemek yemeyen albay, siper savunması, delil toplama |
| 5. Yerin Altı | Bozuk karavana, üç yuvaya patlayıcı, tarlada kaybolan 3. Bölük, birbirini suçlayan iki komutan |
| 6. Kuşatma | Tel ve mevzi onarımı, son kahve, dört dalgalık gece saldırısı |
| 7. Son İçtima | Tünel, iki Memo, İlk Yüz ve üç farklı son |

Sahte yüzün kim olduğu bazı günlerde her oyunda değişir. Yanlış kişiyi suçlamanın bedeli vardır. Hikâyeden ayrı olarak dalga dalga süren Sonsuz Nöbet modu da var.

## Tarla

Kahvaltılık bitince 3. Bölük'le iki kamyon tarlaya gidiliyor: birinci akşam, üçüncü sabah ve beşinci akşam. Domates, patates, portakal ve yumurta toplarken sıraların arasına dizilmiş televizyonlar ve radyolar konuşmaya başlıyor. Sesleri Ayarlar'dan kapatılabilir.

## Haritalar

M tuşu beş haritayı açar: bölge, Hatay, Türkiye, savaş ve dünya. Hepsinde bulunduğun yer işaretlidir. İzmir ve çevresi Yunan toprağıdır, Bulgaristan Dedeağaç bölgesine girmiştir, İsrail Suriye ile Lübnan'ı almış, Türkiye'nin doğusuna ve Hatay sınırına dayanmıştır. Hatay cephesi günler geçtikçe kışlaya yaklaşır. Köşedeki küçük harita Ayarlar'dan açılıp kapanır. Karargâhın duvarında da bir harita asılıdır.

## Hayvanlar

Otlakta koyunlar, keçiler ve inekler, tarlada eşek ve tavuklar, bataklıkta balıkçıllar, körfezin üstünde martılar var. Kışlada kediler ve kaplumbağa dolaşır. Silah sesinden kaçarlar, kötü günlerde azalırlar.

## Ortak nöbet (çok oyunculu)

Menüde ayrı bir moddur, hikâyeye dokunmaz. Dört kişiye kadar aynı kışlayı savunur, boş yerleri yapay zekâ askerler doldurur. Bir kişi oda kurar, diğerleri dört harfli kodla ya da listeden katılır. Yere düşen oyuncu 40 saniye içinde kaldırılabilir. Oda sahibi ayrılırsa nöbeti bir başkası devralır.

Canlı bağlantı yalnızca oyunun claude.ai sayfasında çalışır. Dosyayı kendin açarsan ya da kendi sunucunda çalıştırırsan yalnızca aynı tarayıcının sekmeleri birbirini görür.

## Bölük

On iki kişinin ayrı ailesi, memleketi, mizacı ve sırrı var. Konuşma konuları kişiye, güne ve aranızdaki yakınlığa göre değişir, söylenmiş sözler tükenmeden yinelenmez. Söz seçilmez: askerin sorusunu oyun seçer, gelen cevap hep o sorunun cevabıdır. Konuşanın yanından yürüyüp gidersen susar, dönünce kaldığı yerden sürer. Öğrendiklerin ve aile fotoğrafları defterin Bölük sayfasında toplanır.

## Kararlar

Hikâyeyi değiştiren kararlar yazıdan seçilmez, elle verilir. Şüphelendiğin birine E ile kısa basınca soru sorarsın, basılı tutunca suçlarsın. Nizamiyede geleni geçirmek için bariyeri kaldırırsın, durdurmak için basılı tutup silahını doğrultursun.

## Yol gösteren ok

Görevin yerini 15 saniye içinde bulamazsan yerde ve ekranda sarı oklar çıkar. Ayarlar'dan kapatılabilir.

## Kontroller

| Tuş | İş |
| --- | --- |
| W A S D, Shift | Yürü, koş |
| Boşluk, C, Z | Zıpla veya tırman, çömel, yere yat |
| Sol tık, sağ tık | Ateş et veya yudumla, nişan al |
| E | Etkileşim, konuşmayı geç; basılı tut: karar ver |
| R, G, Q | Şarjör, el bombası, silahı indir |
| F, H, J, M | Fener, ilk yardım, defter, harita |
| P veya Escape | Mola |

Ortak nöbette J kısa mesajları açar. Telefonda ekrandaki çubuk ve düğmeler kullanılır, düğmeler yalnızca işe yarayacakları anda görünür. Boyutları Ayarlar'dan değişir. Yatay tutmak daha rahattır.

Kan varsayılan olarak kapalıdır, Ayarlar'daki "Kan göster" ile açılır.

## Dosyalar

- `js/cekirdek.js`: zaman, girdi, ayarlar, kayıt
- `js/dil.js`, `js/dil/`: dil seçimi, bayrak, bölge, sözlükler ve ülke haritaları
- `js/dokular.js`, `js/esyalar.js`: kodla üretilen dokular, eşyalar, silahlar ve yemekler
- `js/govde.js`, `js/karakter.js`: insan ve yaratık gövdeleri, animasyon
- `js/dunya.js`, `js/cevre.js`, `js/tunel.js`: arazi, üs, köy, bataklık, hava durumu, çevre eşyaları, yer altı
- `js/gorsel.js`, `js/ses.js`: ışık, parçacık, ekran efektleri, sentezlenen sesler
- `js/oyuncu.js`, `js/savas.js`: oyuncu, silahlar, düşman davranışı
- `js/hikaye.js`, `js/etkinlik.js`, `js/gunler.js`: kişiler, gazeteler, eğitimler, yedi günün senaryosu
- `js/aile.js`, `js/sorular.js`: aileler, kişilikler, sohbetler ve her cevabın sorusu
- `js/rehber.js`: yol gösteren ok
- `js/kayit.js`: kaldığın yerden devam
- `js/tarla.js`: tarla, konuşan televizyonlar, konvoy ve üç erzak seferi
- `js/manzara.js`, `js/hayvan.js`: su kulesi, dolmuş, minare gibi büyük parçalar, hayvanlar
- `js/harita.js`, `js/harita-veri.js`: haritalar ve kıyı verisi
- `js/coklu.js`: ortak nöbet, odalar, oyuncu ve düşman eşlemesi
- `js/arayuz.js`, `js/oyun.js`: ekranlar, ana döngü, gün akışı

Model, doku ve ses dosyası yoktur, hepsi kodla üretilir. Tek bağımlılık [three.js](https://threejs.org) (MIT, `js/vendor`). Harita kıyıları [Natural Earth](https://www.naturalearthdata.com) verisinden (kamu malı, world-atlas paketi) üretildi.

İlerleme tarayıcıda saklanır. Oyundan çıkınca aynı andan, aynı yerden devam edilir.
