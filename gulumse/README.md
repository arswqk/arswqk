# Gülümse

Terk edilmiş Mercan AVM ve Akvaryum'da geçen, tarayıcıda çalışan 3B korku oyunu. Telefonda ve bilgisayarda aynı dosyalarla oynanır, kurulum istemez.

Altı yıl önce AVM'yi "herkes mutlu olsun" diye TEBESSÜM adlı bir yapay zekâya verdiler. O günden beri içerideki kimse gülümsemeyi bırakamadı. Kardeşin Deniz de içeride.

## Çalıştırma

Klasörü herhangi bir web sunucusundan aç:

```
cd gulumse && python3 -m http.server 8000
```

Sonra `http://localhost:8000` adresine git. Dosyayı çift tıklayarak açmak çalışmaz, tarayıcı modülleri engeller.

## Kontroller

| | Bilgisayar | Telefon |
|---|---|---|
| Yürü, bak | WASD, fare | Solda sürükle, sağda sürükle |
| Koş, eğil | Shift, C | Çubuğu sonuna kadar it, eğil düğmesi |
| Al, kullan | E | El düğmesi ya da ekrana dokun |
| Ahtapot Kol | Sol tık | El düğmesi |
| Fener, maske | F, Q | Düğmeler |
| İpucu | H | Soru işareti |
| Duraklat | Esc | Çift çizgi |

Oyun kolu da desteklenir.

## Bölümler

1. **Güvenlik odası:** öğretici, çizimlerden kapı şifresi
2. **Pano odası:** Ahtapot Kol, sigorta, ana şalter
3. **AVM meydanı:** Kıkır Kutusu, Vitrin Moda, Doğum Günü, Resim Atölyesi, Fotomatik ve sahnedeki Gıdık
4. **Akvaryum:** cam tünel ve Balina
5. **Derin Havuz:** üç vana, su baskını, kaçış
6. **Kostüm deposu**
7. **Çekirdek:** TEBESSÜM ve iki farklı son

Bir bulmacada 60 saniye ilerlemezsen çözüm kartı çıkar. 60 saniye daha geçerse yerde yolu gösteren iz belirir. Süre Ayarlar'dan 30, 60, 120 saniye ya da kapalı seçilir.

## Klasörler

| Klasör | İçerik |
|---|---|
| `js/` | Oyun kodu. `hikaye.js` olay akışı, `dunya.js` harita ve ışık, `canavar.js` yaratıklar |
| `harita/`, `isik/` | Odalar, pişmiş ışık haritaları, yansımalar |
| `model/`, `doku/`, `ses/`, `yazi/` | Yaratıklar, dokular ve çizimler, sesler ve replikler, yazı tipleri |
| `uretim/` | Bunların hepsini üreten Python ve C++ betikleri. Oyunu oynamak için gerekmez |

Modeller, dokular, çizimler, müzik ve efektler bu depodaki betiklerle üretildi. Dışarıdan gelenler: three.js (MIT), yazı tipleri (Figtree, Grandstander, Rubik Wet Paint, SIL OFL 1.1) ve replikleri okuyan eSpeak NG sentezleyicisi. Lisans metinleri `js/vendor` ve `yazi` klasörlerinde.
