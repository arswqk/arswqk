# HOLLOWGRIN

Terk edilmiş Merrowmere alışveriş merkezinde ve akvaryumunda geçen, tarayıcıda çalışan 3B korku oyunu. Telefonda ve bilgisayarda aynı dosyalarla oynanır, kurulum istemez. İlk sürümün adı "Gülümse" idi.

31 Ekim 1998 gecesi "Uzun Matine" başladı ve kapılar bir daha açılmadı. Binayı yöneten yapay zekâ SOLACE'a tek bir emir verilmişti: kimse üzgün ayrılmasın. Ines Harker on yıl sonra kardeşi Tobin'in sesini duyup içeri girdiğini sanıyor.

## Çalıştırma

```
cd gulumse && node sunucu.mjs
```

Sonra `http://localhost:8080` adresini aç. Betik aynı ağdaki telefonların kullanacağı adresi de yazar. Node 18 ya da üstü yeter, ek paket gerekmez. Çok oyunculu mod gerekmiyorsa herhangi bir web sunucusu da olur (`python3 -m http.server`). Dosyayı çift tıklayarak açmak çalışmaz, tarayıcı modülleri engeller.

## Kontroller

| | Bilgisayar | Telefon |
|---|---|---|
| Yürü, bak | WASD, fare | Solda sürükle, sağda sürükle |
| Koş, eğil | Shift, C | Düğmeler |
| Al, kullan | E | El düğmesi |
| INKY'nin kolu | Sol tık | El düğmesi |
| Işık, maske | F, Q | Düğmeler |
| Eşyalar | 1, 2, 3, 4 | Simgeler |
| Seslen (çok oyunculu) | 5, 6, 7, 8 | Konuşma balonu |
| Dosya, ara | Tab, Esc | Düğmeler |

Oyun kolu da desteklenir. İpucu düğmesi yoktur: 40 saniye ilerlemezsen çözüm kendiliğinden yazılır ve yerde yolu gösteren izler çıkar.

## Kasetler

Dokuz VHS kaset vardır: reklam, açılış filmi, deney kaydı, güvenlik kamerası, doğum günü çekimi ve benzerleri. Bulunan kaset odalardaki televizyonlara takılır ya da dosyadan izlenir. Görüntü `film/`, fon sesi `ses/f_k*.mp3` içindedir; konuşma, altyazı ve başlıklar seçili dilde üstüne biner.

## Yönetici menüsü

Ana menüde ve ara menüsünde "Admin", oyunda F2. claude.ai'da yalnız sayfanın sahibine, bilgisayarda yalnız `localhost` adresinden açana görünür. Çok oyunculu maçta kapalıdır. Ölümsüzlük, uçma, bölüm ve oda seçme, canavar çağırma, eşya, kasetler (`js/admin.js`).

## Çok oyunculu: Uzun Matine

1 ile 6 kişi. Kayıp bantları toplayın, üç müzik kutusunu kurun, balinanın ağzından kaçın. HARROWQUIN'i SOLACE ya da içinizden biri oynatır. Hikâye kaydına dokunmaz.

Bağlantı üç yoldan kurulur, oyun uygun olanı kendi seçer (`js/ag.js`):

1. **claude.ai sayfası:** `room` yetkisi. Sayfayı açabilen ve oturum açmış kişiler katılır.
2. **`sunucu.mjs`:** aynı adresi açan herkes katılır.
3. **Sekmeler:** ikisi de yoksa aynı tarayıcının sekmeleri.

Odayı en eski oyuncu yönetir; o çıkarsa sıradaki devralır.

## Diller

Türkçe, İngilizce, İspanyolca, Portekizce, Fransızca, Almanca, Rusça ve Arapça. Arayüz, altyazı, konuşmalar ve duvardaki yazılar birlikte değişir. Başka bir dil için Ayarlar > Dil bölümünden şablonu indirip çevir ve yükle. Bilgisayardaki Chrome'da tarayıcının çevirmeni de kullanılabilir.

Depoya dil eklemek için `uretim/ceviri/<kod>.txt` yaz, `python diller.py` ve `SESMODEL=<model klasörü> python soz.py` çalıştır, `js/dil.js` içindeki `DILLER` listesine ekle.

## Klasörler

| Klasör | İçerik |
|---|---|
| `js/` | Oyun kodu. `hikaye.js` olay akışı, `bolum1-4.js` bölümler, `yan.js` yan oyunlar, `cok.js` çok oyunculu, `canavar.js` canavarlar, `bant.js` kaset oynatıcı ve televizyonlar, `admin.js` yönetici menüsü |
| `harita/`, `isik/` | Odalar, pişmiş ışık haritaları, yansımalar |
| `film/` | Kasetlerin görüntüleri (mp4 ve webm) |
| `model/`, `doku/`, `ses/`, `yazi/`, `dil/` | Canavarlar, dokular ve çizimler, sesler, yazı tipleri, metinler |
| `uretim/` | Bunları üreten Python ve C++ betikleri. Oyunu oynamak için gerekmez |

Modeller, dokular, çizimler, müzik ve efektler bu depodaki betiklerle üretildi. Dışarıdan gelenler: three.js (MIT), yazı tipleri (Figtree, Grandstander, Rubik Wet Paint, Pangolin, Nunito, Baloo Bhaijaan 2; hepsi SIL OFL 1.1) ve replikleri okuyan Supertonic 3 ses modeli (OpenRAIL-M; model depoda yoktur). Konuşmaların tamamı bilgisayarla üretilmiştir, hiçbiri gerçek bir kişinin sesi değildir. Lisans metinleri `js/vendor` ve `yazi` klasörlerinde.
