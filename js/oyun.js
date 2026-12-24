'use strict';
/* Oyun: yükleme, ana döngü, kayıt, gün akışı, ölüm, sonlar, menü sahnesi. */
{
  const { sin, cos, min, max, PI } = Math, U = O.ui, oy = O.oy, $ = i => document.getElementById(i); let kosu = 0;
  O.durum = O.yeniDurum('Kaya'); O.kare = 0;

  /* ---------- kayıt ---------- */
  const oyKay = ['can', 'moral', 'tok', 'ilkyardim', 'bomba']; O.kaydet = () => { const d = O.durum; d.oy = { oldurme: oy.oldurme }; oyKay.forEach(k => { d.oy[k] = oy[k]; }); d.oy.mermi = { tufek: oy.mermi.tufek.slice(), keskin: oy.mermi.keskin.slice() }; O.yaz('kayit', d); };
  /* tarla bölümleri sonradan eklendi: eski kayıtlarda bölüm numarası kaydırılır */
  O.kayitGoc = () => { const d = O.oku('kayit', null); if (!d || d.v >= 2) return; if (d.gun === 1 && d.asama >= 5 || d.gun === 3 && d.asama >= 1 || d.gun === 5 && d.asama >= 3) d.asama++; d.v = 2; O.yaz('kayit', d); O.yaz('anlik', null); };
  const yukle = d => { O.durum = Object.assign(O.yeniDurum(d.soyad), JSON.parse(JSON.stringify(d))); const k = d.oy || {}; oyKay.forEach(a => { oy[a] = k[a] ?? { can: 100, moral: 70, tok: 60, ilkyardim: 2, bomba: 0 }[a]; }); oy.oldurme = k.oldurme || 0; oy.mermi = k.mermi ? { tufek: k.mermi.tufek.slice(), keskin: k.mermi.keskin.slice() } : { tufek: [30, 120], keskin: [5, 20] }; };

  /* ---------- gün akışı ---------- */
  const sifirla = () => { O.senaryoIptal(); O.sarIptal(); O.temizle(); kosu++; oy.sag = true; oy.kilit = 0; oy.yan = 0; oy.bakKilit = false; O.fx.hasar = O.fx.korku = O.fx.solgun = 0; O.siperde = false; O.duraklat = false; O.sonsuzda = false; O.cokluda = false; oy.yikik = false; oy.olumsuz = !!O.testte && oy.olumsuz; oy.gorunmez = false; O.motor = 0; O.parilti.distance = 26; $('secenek').textContent = ''; $('aileFoto').classList.add('gizli'); $('gunKarti').classList.add('gizli'); if (U.acik === 'gunKarti') U.acik = null; U.isaret(null); U.gorev(''); U.altyazi(); U.kahve(null); U.ilerleme(null); U.sayac(''); };
  const oyunaGec = () => { O.menude = false; U.menu(false); O.oyunda = true; U.hud(true); U.mermi(); };
  const ak = async () => {
    const no = ++kosu, d = O.durum; oyunaGec(); try {
      for (let g = d.gun; g <= 7; g++) {
        const G = O.GUNLER[g]; d.gun = g; $('gunYazi').textContent = `Gün ${g}, ${G.ad}`;
        for (let a = d.asama; a < G.asama.length; a++) {
          d.asama = a; if (!O.sarma) { O.kaydet(); O.yaz('anlik', null); if (a === 0) { O.fx.karart = 1; O.sonDakika = null; O.yaz('gunbasi', O.durum); await U.gunKarti(`Gün ${g}`, G.ad, G.giris, null, 'Başla'); if (no !== kosu) return; } }
          O.asamaBasla(); await G.asama[a](); if (no !== kosu) return; O.asamaBitti();
        }
        d.asama = 0; await O.karart(1, 1); O.muzik = 'sessiz'; if (g < 7) { const kay = O.BOLUK.filter(i => d.kayip[i]); await U.gunKarti(`Gün ${g} bitti`, kay.length ? 'Yatağı boş kalanlar: ' + kay.map(i => O.KISI[i].ad.split(' ')[0]).join(', ') : 'Koğuşta herkes yerinde. Şimdilik.', [], [['Moral', Math.round(oy.moral)], ['Bölüğün sana güveni', Math.round(d.guven)], ['Durdurduğun düşman', oy.oldurme], ['İçtiğin kahve', d.kahve], ['Doğru teşhis', d.dogru], ['Yanlış teşhis', d.yanlis]], 'Uyu'); oy.can = 100; oy.tok = max(25, oy.tok - 25); }
      }
    } catch (h) { if (h === O.IPTAL || no !== kosu) return; console.error(h); O.sarIptal(); O.yaz('anlik', null); O.hataSayisi = (O.hataSayisi || 0) + 1; if (O.hataYaz) O.hataYaz(h); if (O.hataSayisi < 4) { U.bildir('Bir aksilik oldu, bölüm yeniden başlıyor', 'kotu'); setTimeout(() => O.gunBaslat(O.durum.gun), 900); } else O.menuyeDon(); }
  };
  /* anlık hâl varsa aşama perde arkasında ileri sarılır, oyuncu tam bıraktığı ana döner */
  const surdur = (k, q) => { const a = O.anlikOku(k); yukle(k); if (a) O.sarBasla(a, q); ak(); O.sarPompa(); };
  O.gunBaslat = (gun, bastan) => { sifirla(); const k = bastan ? O.oku('gunbasi', null) : O.oku('kayit', null); if (k && k.gun === gun && !bastan) return surdur(k, { olum: true }); if (k && k.gun === gun) yukle(k); else { O.durum.asama = 0; } ak(); };
  O.yeniOyun = ad => { sifirla(); yukle(O.yeniDurum(ad)); O.hataSayisi = 0; ak(); };
  O.devamEt = ad => { sifirla(); const k = O.oku('kayit', null); O.hataSayisi = 0; if (!k) return O.yeniOyun(ad); k.soyad = ad; surdur(k); };
  O.sonsuzNobet = ad => { sifirla(); yukle(O.yeniDurum(ad)); O.sonsuzda = true; O.durum.gun = 5; $('gunYazi').textContent = 'Sonsuz nöbet'; const no = ++kosu; oyunaGec(); O.fx.karart = 1; O.sonsuzGece().catch(h => { if (h !== O.IPTAL && no === kosu) console.error(h); }); };
  /* çok oyunculu nöbet: aynı sahne, ayrı akış */
  O.ortakNobet = (ad, sahne) => { sifirla(); yukle(O.yeniDurum(ad)); O.sonsuzda = O.cokluda = true; O.durum.gun = 5; $('gunYazi').textContent = 'Ortak nöbet'; const no = ++kosu; oyunaGec(); O.fx.karart = 1; sahne().catch(h => { if (h !== O.IPTAL && no === kosu) console.error(h); }); };
  O.menuyeDon = () => { if (O.cokluda) O.coklu.cik(); O.anlikYaz(); sifirla(); O.oyunda = false; U.hud(false); O.kilitAc(); O.ui.isaret(null); U.gorev(''); menuSahne(); };

  /* ---------- ölüm ve sonlar ---------- */
  O.olum = neden => { if (O.testte && O.olumsuzTest) { oy.sag = true; oy.can = 100; return; } O.senaryoIptal(); kosu++; oy.sag = false; O.muzik = 'sessiz'; O.ses.kalp(1.4); const no = kosu; let t = 0; O.kosul(() => { t += O.dt; O.fx.solgun = min(1, t / 1.6); O.fx.karart = O.yumusak(1.4, 3, t); return t > 3.1; }).then(() => { if (no !== kosu) return; U.hud(false); O.kilitAc(); const s = O.sonsuzda; U.son(s ? `${O.sonsuzDalga}. dalga` : 'Düştün', [neden + '.', s ? `${oy.oldurme} düşman durdurdun. En iyi dereceniz: ${O.oku('rekor', 0)}. dalga.`.replace('dereceniz', 'derecen') : 'Yanındakiler seni siperin arkasına çekti. Nöbet bitmedi.'], null, s ? [['Yeniden dene', () => O.sonsuzNobet(O.durum.soyad)], ['Ana menü', O.menuyeDon]] : [['Kaldığın yerden devam et', () => { O.kilitle(); O.gunBaslat(O.durum.gun); }], ['Ana menü', O.menuyeDon]]); }, () => { }); };
  O.sonGoster = (tur, kay) => {
    const d = O.durum, M = { safak: ['Şafak', ['Sayı tam çıktı. Fazlası yok, eksiği yok.', 'Demir Pakt üç gün sonra ateşkes istedi. Karşı siperden gelen subay önce nefesini gösterdi, sonra elini uzattı.', 'Memo\'nun dükkânında cam kenarında bir masa var. Tabela hâlâ yanlış yazılı.']], nobet: ['Nöbet devam ediyor', ['İlk Yüz öldü. Savaş ölmedi.', 'Bölükten geriye kalanlar tel örgüyü yeniden sardı. Parola her sabah değişiyor. Kimse şikâyet etmiyor.', 'Memo her akşam iki fincan kahve yapıyor. Biri sade, biri orta. Hangisini içtiğine hâlâ dikkat ediyorsun.']], sahte: ['Sahte Yüz', ['Sayı bir fazla çıktı. Kimse dönüp bakmadı.', 'Memo o akşam sana kahve getirdi. Kendi fincanına hiç dokunmadı.', 'Gece koğuşta on nefes saydın. On bir yatak doluydu.']] }[tur]; const p = M[1].slice(); if (d.mektup.length) p.push(`Eve giden mektup: "${d.mektup.join(' ')}"`); U.hud(false); O.yaz('bitti', tur); O.yaz('kayit', null); O.yaz('anlik', null); U.son(M[0], p, [['Güven', Math.round(d.guven)], ['Kaybedilen arkadaş', kay], ['Durdurulan düşman', oy.oldurme], ['Doğru teşhis', d.dogru], ['Yanlış teşhis', d.yanlis], ['İçilen kahve', d.kahve]], [['Ana menü', O.menuyeDon], ['Sonsuz nöbet', () => { O.kilitle(); O.sonsuzNobet(d.soyad); }]]); O.muzik = tur === 'sahte' ? 'gerilim' : 'saz';
  };

  /* ---------- menü sahnesi ---------- */
  let mt = 0; const menuSahne = () => { O.menude = true; O.temizle(); O.kadroTopla(); if (O.tunelde) O.tunele(false); for (const e of [...O.etkiler]) if (!e.kalici) O.etkiler.delete(e); O.sahneTopla(); O.elektrik = true; O.titrek = false; O.fenerAcik = false; O.silahAl(null); O.elBosalt(); O.saat = 17.95; O.saatHedef = null; O.havaKoy('parcali', true); O.fx.karart = 0; O.durum.gun = O.durum.gun || 1; O.hayvanDiz(); O.kalabalik(3); O.koy('kemal', 58, 3.2, PI / 2 + .3, 'rahat'); O.koy('elif', 59.6, 1.7, PI / 2 - .5, 'nobet', { silah: 'tufek' }); O.koy('memo', 57.2, 5.2, PI / 2 + .2, 'nobet', { silah: 'tufek' }); O.muzik = 'saz'; U.menu(true); };
  const menuKamera = dt => { mt += dt; const k = O.kamera, a = sin(mt * .05) * .22; k.fov = O.dikey ? 62 : 44; k.updateProjectionMatrix(); k.position.set(64.6 + sin(mt * .07) * .5, 1.55 + sin(mt * .11) * .08, 6.6 + cos(mt * .07) * .4); k.rotation.set(.03 + sin(mt * .09) * .006, (O.dikey ? 1.05 : 1.42) + a * .3, 0); };

  /* ---------- döngü ---------- */
  O.adim = dt => {
    O.kare++; O.gercek += dt; O.dt = O.duraklat ? 0 : dt; const G = O.giris; O.girisOku(); if (G.kenar && O.oyunda) G.bx += G.kenar * 620 * dt; if (!O.duraklat) O.zaman += dt; if (U.acik) { G.x = G.z = G.bx = G.by = 0; G.ates = G.nisan = false; }
    if (O.oyunda && !U.acik) { if (O.basildi('dur')) U.dur(); else if (O.basildi('harita')) U.haritaAc(); else if (O.basildi('defter')) { if (O.cokluda) O.coklu.soz(); else U.defterAc(); } }
    if (!O.duraklat) {
      O.bekleyenGuncelle(); if (O.menude) menuKamera(dt); else { if (O.oyunda || !oy.sag) O.oyuncuGuncelle(dt); if (O.oyunda) { if (O.surekliSohbet) O.surekliSohbet(); O.hayvanBak(); O.etkiGuncelle(); if (!O.cokluda) { O.gazeteAkis(dt); O.ikiliAkis(dt); } O.catismaAkis(dt); O.rehberGuncelle(dt); if (O.cokluda) O.coklu.guncelle(dt); } } O.frustumGuncelle(); for (const k of [...O.karakterler]) if (!k.silindi) k.guncelle(dt); O.surekliGuncelle(); O.kapiGuncelle(dt); O.canliGuncelle(dt); O.hayvanGuncelle(dt); O.tarlaGuncelle(dt); O.koseHarita(dt); O.ortamGuncelle(dt); if (O.saatAkis && O.saat < 17.2) O.saat += dt * O.saatAkis; O.havaGuncelle(dt); O.isikGuncelle(dt); O.parcacikGuncelle(dt); O.yagisGuncelle(); O.izGuncelle(dt); const F = O.fx; F.hasar = O.sonum(F.hasar, oy.can < 30 && O.oyunda ? .35 : 0, 1.6, dt); F.korku = O.sonum(F.korku, O.muzik === 'gerilim' ? .14 : 0, .7, dt); if (O.oyunda && oy.can < 30 && oy.sag) { O.kalpT = (O.kalpT || 0) - dt; if (O.kalpT < 0) { O.kalpT = .9; O.ses.kalp(.8); } } if (oy.tok < 15 && O.oyunda) oy.nefes = min(oy.nefes, 60); if (O.oyunda) U.guncelle(dt); O.ses.guncelle(dt);
    }
    G.bx = G.by = 0; G.yeni = {};
  };
  let son = 0; const dongu = ts => { requestAnimationFrame(dongu); if (O.elle) return; const dt = min(.05, (ts - son) / 1000 || .016); son = ts; if (document.hidden || O.sarma) return; O.adim(dt); O.anlikAkis(); if (!(O.duraklat && O.kare % 6)) O.ciz(); O.fpsAyar(dt); };

  /* ---------- yükleme ---------- */
  const kare2 = () => new Promise(r => { let t = setTimeout(r, 60); requestAnimationFrame(() => { clearTimeout(t); setTimeout(r); }); });
  const basla = async veri => {
    if (veri && veri.kayit && !O.oku('kayit', null)) { O.yaz('kayit', veri.kayit); O.yaz('anlik', veri.anlik || null); } O.kayitGoc(); let i = 0; const N = 33, il = async y => { U.yukle(y, min(1, ++i / N)); await kare2(); };
    try {
      if (!window.WebGL2RenderingContext) throw 0; await il('Işıklar ve gökyüzü'); O.gorselKur(); O.girisKur($('tuval')); await il('Kumaş, metal ve toprak dokuları'); O.dokularKur(); O.yemekMalzeme(); O.cevreKur(); await O.dunyaKur(il); await il('Barut, duman ve yağmur'); O.parcacikKur(); O.rehberKur(); await il('Tüfekler ve eller'); O.elKur();
      const ad = { memo: 'Memo uyandırılıyor', yusuf: 'Yusuf botlarını giyiyor', baris: 'Barış telsizi kuruyor', hasan: 'Hasan köpekleri susturuyor', kemal: 'Yüzbaşı haritayı açıyor', elif: 'Üsteğmen parolayı değiştiriyor', riza: 'Başçavuş düdüğünü arıyor', nejat: 'Albay henüz yolda' }; for (const id in ad) { await il(ad[id]); O.kisi(id); } await il('Nöbetçiler yerlerine geçiyor'); [0, 1].forEach(O.dolgu); await il('Terörist mevzileri'); O.geoLod('govde', 'terorist'); O.geoLod('kafa', 'pusi'); await il('Demir Pakt'); O.geoLod('govde', 'pakt'); O.geoLod('kafa', 'maske'); await il('Yer altında bir şey kıpırdıyor'); O.geoLod('govde', 'yaratik'); O.geoSapka('migferP'); await il('Kahve kavruluyor'); O.E.kaliciKur(); U.menuKur(); O.coklu.kur(); menuSahne(); O.havaGuncelle(1); O.isikGuncelle(1); menuKamera(0); O.frustumGuncelle(); O.karakterler.forEach(k => k.guncelle(.03)); await il('Son hazırlık'); await O.isit(); O.ciz();
    } catch (h) { console.error(h); $('yukYazi').textContent = 'Bu tarayıcı oyunu açamadı. WebGL 2 destekleyen güncel bir tarayıcıyla (Chrome, Edge, Safari, Firefox) dene.'; return; }
    U.yukBitti(); O.hazir = true; try { window.claude?.hot?.snapshot(() => ({ kayit: O.oku('kayit', null), anlik: O.oku('anlik', null) })); } catch { } requestAnimationFrame(dongu);
  };
  addEventListener('unhandledrejection', e => { if (e.reason === O.IPTAL) e.preventDefault(); });
  document.addEventListener('visibilitychange', () => { if (document.hidden) O.anlikYaz(); if (O.cokluda) O.coklu.gorunurluk(document.hidden); if (document.hidden && O.oyunda && !O.testte) U.dur(); });
  const bas = v => setTimeout(() => basla(v), 30); window.claude?.hot?.ready ? window.claude.hot.ready(bas) : bas(window.claude?.hot?.data ?? {});
}
