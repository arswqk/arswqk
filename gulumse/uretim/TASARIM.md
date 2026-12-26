# HOLLOWGRIN: tasarım notu (2. sürüm)

Her şey özgün. Poppy Playtime yalnızca nitelik ve hava için örnek; karakterleri, melodileri kopyalanmaz.

## Hikâye (oyuncuya düz anlatılmaz, ayrıntılardan çıkar)
- Yer: **Merrowmere Galleria & Aquarium**. 1991'de oyuncakçı **Ambrose Merrow** açtı.
- Kızı **Odile Merrow** (9) 31 Ekim 1993 gecesi balina tankında öldü. Ninni onun ninnisi.
- Mühendis ve soprano **Dr. Sabine Corvin** acıyı silsin diye **SOLACE**'ı yaptı. Eksik sesleri Odile'in arkadaşı küçük **Ines Harker** okudu: SOLACE'ın sesi Ines'in sesidir.
- 31 Ekim 1998, "The Long Matinee": SOLACE'a bütün bina verildi. Tek emir: *Kimse üzgün ayrılmasın.* Saat 3:07'de kapılar kapandı. 214 kişi.
- Kostümler çıkarılamaz oldu. **Felix Arden** HARROWQUIN'in içinde. Sabine mum heykele döndü: MADAME TALLOW. 41 kişi balinanın içinde, lombozları hâlâ yanıyor: BRINEMAW.
- On yıl sonra (2008) Ines, kardeşi **Tobin**'den mesaj alır: "Gösteri hâlâ sürüyor. Gel beni al." Oyuncu Ines'tir.
- Gerçek: Ines hiç çıkmadı. 1998'de ahtapot kostümü "Inky"yi giyiyordu, 215. kişi. SOLACE her gece belleğini siliyor. Ölüm ekranı = yeniden başlatma. Tobin'in mesajları SOLACE'ın taklidi.
- İpuçları: SOLACE'ın ilk sözü "Tekrar hoş geldin". Kapı kaydı: on yıldır giriş yok. Odadaki çetele. Kol kayışsız oturuyor. Aynada/fotoğrafta kostüm. Kayıp afişindeki ad Ines. Boş askı INES. Bütün saatler 3:07. Şifre 1031, vanalar 3-1-10 değil 1-0-3-1 düzeni aynı tarih. "O." imzalı çizimlerin tarihi 1993'ten sonra. Fotoğrafta hep bir ahtapot kolu.
- Sonlar: **Perde** (kapat; şafakta eşikte boş bir ahtapot kostümü), **Bis** (kal; "Tekrar hoş geldin"), gizli **Ninni** (12 anı + ninni; Odile'in gerçek kaydı çalınır, lombozlar tek tek söner, maske düşer).

## Canavarlar
| Ad | Ne | Davranış |
|---|---|---|
| HARROWQUIN | İki renge bölünmüş uzun peluş soytarı; yüzü yarı ak yarı kara; dikiş açılınca yüz ortadan dikey ağız olur; boynu akordeon; kafasındaki iki uzun boynuzun ucunda küçük eller | Avluda gezer, görür, duyar, saklandığın yeri hatırlar; 3 evre |
| BRINEMAW | Yürüyüp içine girilen balina; kaptan şapkası, lomboz pencereler, alnında fener, insan kolları, insan dişleri | Tank, ses duyar, su baskını kovalamacası |
| SOLACE | Tavandan sarkan dev porselen yüz, hoparlörlü hale, iki kukla ustası eli | Kameralar, ekranlar, son savaş |
| THE POISED | Yüzü altın çerçeveli ayna olan zarif mankenler | Bakmayınca yürür |
| MIRTHLING | Tek büyük gözlü, fermuar ağızlı kurmalı tüylü top | Koro ve karanlık sürüsü, ışıktan kaçar |
| MADAME TALLOW | Eriyen mumdan diva, başında yanan mumlardan taç | Tiyatro: müzik susunca döner, kıpırdayanı görür |

## Bölümler
0 Güvenlik odası (1031 şifresi) · 1 Pano (Reacher kolu, sigorta, kablo bulmacası) · 2 Merrow Court (dört maske: JOY oyuncak fabrikası, GRACE ışın-ayna, SURPRISE üç tur saklambaç, SORROW tiyatro; büyük kovalamaca) · 3 Akvaryum, tünel · 4 Derin salon (basınç vanaları, sel, kaçış) · 5 Kostüm deposu ve arşiv (fotoğrafları sırala) · 6 Beşik (SOLACE)

Yan işler: atari dolabı, falcı makinesi, fotoğraf kabini, ankesörlü telefon, pençe makinesi, atlıkarınca.
Eşyalar: gazoz (güç), sargı (can), kurmalı oyuncak (ses tuzağı), flaş (sersemletir).
Yardım: 40 sn ilerleme yoksa çözüm yazısı ve yerde iz, elle istenen ipucu yok. Kasetler: `film_sahne.js` çekimler, `film.js` kayıt, `vhs.py` bant görüntüsü ve fon sesi. Fenerin gövdesi görünmez, yalnız ışığı var.

## Dil
`dil/*.json` sözlük; duvar yazıları dahil her yazı çalışırken tuvale çizilir (`doku/yazi.json` yerleri tutar). Oyuncu kendi çeviri dosyasını yükleyebilir.

## Teknik
Tüy: aynı ağın kabukları (instancing), uzunluğu `_k` dokusunda. Işık: A katı hep açık, B katı ana elektrik. Harita `uretim/harita.py`.
