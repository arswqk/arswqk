'use strict';
/* Kaldığın yerden devam: aşama içindeki her ana adım (söz, seçim, etkileşim, eğitim sonucu) günlüğe yazılır, oyuncunun
   anlık hâli de iki saniyede bir saklanır. Devam edince aşama perde arkasında aynı kararlarla hızla yeniden oynatılır,
   sonra anlık hâl geri yüklenir. gunler.js'ten önce yüklenir, çünkü senaryo bu sarılmış işlevleri kullanır. */
{
  const U = O.ui, oy = O.oy, E = O.E, $ = i => document.getElementById(i), { max } = Math; const SURUM = 3;
  let gunluk = [], n = 0, hedef = null, evre = '', yan = 0, kapali = 0, kosu = 0, tikN = 0, eskiler = null, sonYaz = 0, asamada = false, durgun = 0, atlanan = 0;
  O.sarma = false;
  /* hikâye dışında (sonsuz nöbet, ortak nöbet, menü) günlük tutulmaz; yan işlerin içi de yazılmaz */
  const acik = () => asamada && O.oyunda && !O.sonsuzda && !O.cokluda && !kapali, ana = () => acik() && yan === 0;
  const oynat = () => evre === 'sar', kopya = v => JSON.parse(JSON.stringify(v));
  /* otomatik testler ve sarma aynı kısa yolları kullanır; sarmada yan işler yalnız günlükteyse yapılır */
  O.oto = () => O.testte && !O.sarma;

  const bitirSar = () => { if (evre !== 'sar') return; evre = 'yerles'; tikN = 0; O.testte = eskiler.testte; O.otoSecim = eskiler.otoSecim; };
  const tuket = () => { if (++n >= gunluk.length) bitirSar(); };
  /* sıradaki kayıt beklenen adım değilse sarma orada biter: oyuncu en kötü birkaç söz geriden başlar */
  const uyar = ad => { if (!oynat()) return false; /* artık yapılamayan yan işleri atla */ while (gunluk[n] && gunluk[n][0][0] === 'y') { if ('e' + gunluk[n][0].slice(1) === ad) return true; gunluk.splice(n, 1); } if (gunluk[n] && gunluk[n][0] === ad) { atlanan = 0; return true; }
    /* oyuncu bir yan işin ortasındayken söylenen ana söz günlüğe girmemiş olabilir: ilerideki kayda atla ya da sözü geç */
    if ('kceb'.includes(ad[0]) && ad !== 'git') for (let j = n + 1; j < gunluk.length && j < n + 9; j++) if (gunluk[j][0] === ad) { gunluk.splice(n, j - n); atlanan = 0; return true; }
    if (ad[0] === 'k' && n < gunluk.length && atlanan++ < 8) return 'gec'; gunluk.length = n; bitirSar(); return false; };
  /* oyuncu ana söz sürerken yan iş yapmış olabilir: sıra yan işteyse önce o yapılsın diye biraz bekle */
  const yanlar = () => oynat() && gunluk[n] && gunluk[n][0][0] === 'y' ? O.kosul(() => !oynat() || !gunluk[n] || gunluk[n][0][0] !== 'y' || durgun > 70) : null;
  /* ana akış bir yan iş sürerken sıradaki kayda vardıysa yan işin bitmesini bekler */
  const bekleYan = ad => evre === 'sar' && yan && !kapali && gunluk.slice(n, n + 8).some(x => x[0] === ad) ? O.kosul(() => !yan || !oynat() || durgun > 90) : null;
  const ekle = (ad, d) => { gunluk.push(d === undefined ? [ad] : [ad, d]); O.anlikYaz(); };
  const kisa = s => String(s || '').slice(0, 14);

  /* ---------- sarılan işlevler ---------- */
  const konus = O.konus; O.konus = async (kim, metin, q = {}) => {
    const w0 = q.serbest ? null : bekleYan('k' + kisa(metin)); if (w0) await w0;
    if (evre === 'sar' && (yan || kapali || q.serbest)) return; if (q.serbest && evre) yerlestir(); if (q.serbest || !ana()) return konus(kim, metin, q); const w = yanlar(); if (w) await w; const ad = 'k' + kisa(metin); if (oynat()) { const u = uyar(ad); if (u) { if (u === 'gec') return; const v = gunluk[n][1]; tuket(); return !!v; } } yerlestir(); const no = kosu, kes = await konus(kim, metin, q); if (no === kosu) ekle(ad, kes ? 1 : undefined); return kes;
  };
  /* kendiliğinden verilen (secenek) ve elle verilen (karar) kararlar aynı biçimde saklanır */
  const sakla = f => async (l, q) => {
    const w0 = bekleYan('s' + l.length); if (w0) await w0;
    if (evre === 'sar' && (yan || kapali)) return l.length - 1; if (!ana()) return f(l, q); const w = yanlar(); if (w) await w; const ad = 's' + l.length; if (oynat() && uyar(ad)) { const v = gunluk[n][1]; tuket(); return v; } yerlestir(); const no = kosu, v = await f(l, q); if (no === kosu) ekle(ad, v); return v;
  };
  U.secenek = sakla(U.secenek); O.karar = sakla(O.karar);
  const gazeteAc = U.gazeteAc; U.gazeteAc = async no2 => { if (!ana()) return gazeteAc(no2); if (oynat() && uyar('gazete')) return tuket(); yerlestir(); const no = kosu; await gazeteAc(no2); if (no === kosu) ekle('gazete'); };
  const calis = O.calis; O.calis = async (ad, sn, ses) => { if (evre === 'sar' && (yan || kapali)) return; if (!ana()) return calis(ad, sn, ses); const w = yanlar(); if (w) await w; const a = 'c' + kisa(ad); if (oynat() && uyar(a)) return tuket(); yerlestir(); const no = kosu; await calis(ad, sn, ses); if (no === kosu) ekle(a); };
  const git = O.git; O.git = async (x, z, r, metin, alt) => { const w0 = bekleYan('git'); if (w0) await w0; if (!ana()) return git(x, z, r, metin, alt); const w = yanlar(); if (w) await w; if (oynat() && uyar('git')) { if (!oy.oturuyor) O.isinla(x, z); return tuket(); } yerlestir(); const no = kosu; await git(x, z, r, metin, alt); if (no === kosu) ekle('git'); };
  const adYaz = q => kisa(typeof q.ad === 'function' ? q.k || q.ad() : q.ad);
  const etkiBekle = O.etkiBekle; O.etkiBekle = async q => { const w0 = bekleYan('e' + adYaz(q)) || bekleYan('y' + adYaz(q)); if (w0) await w0; if (!ana()) return etkiBekle(q); const w = yanlar(); if (w) await w; const a = 'e' + adYaz(q); if (oynat() && uyar(a)) return tuket(); yerlestir(); const no = kosu; await etkiBekle({ ...q, ana: true }); if (no === kosu) ekle(a); };
  const yuru = O.yuru; O.yuru = (k, x, z, q) => { if (evre && k && k.sag) { k.yol = null; k.koy(x, z, q && q.yon != null ? q.yon : k.yon); return Promise.resolve(); } return yuru(k, x, z, q); };
  /* yan işler: sırası oyuncuya bağlı ipuçları, sohbetler, görev listeleri */
  const etki = O.etki; O.etki = q => {
    const e = etki(q), f = q.f; if (!f) return e;
    e.f = x => { const say = acik() && !e.kalici && !e.ana && !e.istege && !e.kayitsiz, a = say && !(e.k && !e.k()) ? 'y' + kisa(e.k ? e.k() : adYaz(q)) : '', no = kosu; if (!e.ana) yan++; const bit = ok => { if (no !== kosu) return; if (!e.ana) yan--; if (!ok || !a) return; if (evre === 'sar') { if (gunluk[n] && gunluk[n][0] === a) tuket(); } else ekle(a); }; let r; try { r = f(x); } catch (h) { bit(false); throw h; } if (r && r.then) r.then(v => bit(v !== 'kes'), () => bit(false)); else bit(true); return r; }; return e;
  };
  /* bir bütün olarak saklanan bölümler: sonucu bilinen eğitim yeniden oynatılmaz */
  const butun = (ad, f, { ic = false, atla } = {}) => async (...a) => {
    if (!ana()) return f(...a); if (!ic) { const w = yanlar(); if (w) await w; } const k = 'b' + ad; if (oynat() && gunluk[n] && gunluk[n][0] === k) { const v = gunluk[n][1]; tuket(); if (atla) atla(v, ...a); return v; }
    if (oynat() && !ic) uyar(k); if (!oynat()) yerlestir(); const no = kosu, i0 = oynat() ? n : gunluk.length; if (!ic) kapali++; let v; try { v = await f(...a); } finally { if (!ic && no === kosu) kapali--; } if (no !== kosu) return v; if (evre !== 'sar') { gunluk.length = i0; ekle(k, v); } return v;
  };
  O.butun = butun; for (const [ad, q] of [['serbest', { ic: true }], ['yemek', { ic: true }], ['spor'], ['parkur'], ['atis'], ['bomba'], ['baskin'], ['sorgu'], ['kahve'], ['sayim'], ['komut', { atla: (v, a, eylem, l) => (l || []).forEach(k => { if (k.sag) k.eylem = eylem; }) }]]) E[ad] = butun(ad, E[ad], q);
  const temizlenene = E.temizlenene; E.temizlenene = async (m, a) => { if (!ana()) return temizlenene(m, a); const w = yanlar(); if (w) await w; const sar = oynat() && uyar('dalga'); if (!sar) yerlestir(); const no = kosu; await temizlenene(m, a); if (no !== kosu) return; if (evre === 'sar') tuket(); else ekle('dalga'); };
  /* hikâyeyi belirleyen rastgele seçimler de saklanır, yoksa devam edince sahte yüz değişirdi */
  O.hik = f => { if (!ana()) return f(); if (oynat() && uyar('z')) { const v = gunluk[n][1]; tuket(); return v; } const v = f(); ekle('z', v); return v; };

  /* ---------- anlık hâl ---------- */
  const ALAN = ['can', 'nefes', 'moral', 'tok', 'ilkyardim', 'bomba', 'oldurme', 'kafein', 'durus', 'fenerVar', 'silahta'];
  O.anlikYaz = () => {
    if (!asamada || !O.oyunda || O.sarma || O.sonsuzda || O.cokluda || !oy.sag || !O.durum) return; sonYaz = O.gercek; const o = {}; ALAN.forEach(k => { o[k] = oy[k]; }); o.mermi = kopya(oy.mermi);
    O.yaz('anlik', { v: SURUM, gun: O.durum.gun, asama: O.durum.asama, l: gunluk, durum: O.durum, oy: o, silah: oy.silah, p: [oy.p.x, oy.p.y, oy.p.z].map(v => +v.toFixed(2)), yon: +oy.yon.toFixed(3), egim: +oy.egim.toFixed(3), otur: !!oy.oturuyor, tunel: !!O.tunelde, saat: O.saat, fener: !!O.fenerAcik, serbest: [!!O.kahveIcildi, !!O.gazeteOkundu], gorev: $('gorevYazi').textContent, son: O.sonDakika || null, zaman: Date.now() });
  };
  O.anlikOku = k => { const a = O.oku('anlik', null); return a && k && a.v === SURUM && a.gun === k.gun && a.asama === k.asama && Array.isArray(a.l) && a.durum && a.oy ? a : null; };
  O.anlikAkis = () => { if (asamada && O.gercek - sonYaz > 2) O.anlikYaz(); };
  /* aşama başı: sarma yoksa günlük temizlenir */
  O.asamaBasla = () => { asamada = true; if (evre) return; gunluk = []; n = 0; O.anlikYaz(); };
  O.asamaBitti = () => { asamada = false; if (evre) yerlestir(); };
  O.sarIptal = () => { kosu++; yan = kapali = 0; gunluk = []; asamada = false; if (evre) { bitirSar(); evre = ''; ayarla(false); } };
  const ayarla = a => { O.sarma = a; O.ses.sus = a; if (a) { eskiler = { testte: O.testte, otoSecim: O.otoSecim, hizli: O.hizli, olumsuz: oy.olumsuz }; O.testte = 1; O.hizli = 40; oy.olumsuz = true; O.otoSecim = () => 0; } else if (eskiler) { O.testte = eskiler.testte; O.otoSecim = eskiler.otoSecim; O.hizli = eskiler.hizli; oy.olumsuz = eskiler.olumsuz; } $('sarma').classList.toggle('acik', a); };

  /* ---------- sarma ---------- */
  O.sarBasla = (a, q = {}) => { gunluk = a.l.slice(); n = 0; yan = kapali = 0; hedef = { ...a, olum: !!q.olum }; evre = 'sar'; O.gazeteOkundu = O.kahveIcildi = false; ayarla(true); if (!gunluk.length) bitirSar(); }; O.sarPompa = () => { if (O.sarma) pompa(kosu); };
  const kanal = new MessageChannel(); let uyan = null; kanal.port1.onmessage = () => { const f = uyan; uyan = null; f && f(); }; const tur = () => new Promise(r => { uyan = r; kanal.port2.postMessage(0); });
  const pompa = async no => {
    let t = performance.now(), bas = t, k = 0, sonN = -1; durgun = 0; while (O.sarma && no === kosu) {
      try { O.adim(.05); } catch (h) { console.error(h); break; } await tur(); if (!O.sarma || no !== kosu) return; k++;
      if (evre === 'yerles') { if (++tikN > 26) { yerlestir(); return; } }
      else {
        if (n !== sonN) { sonN = n; durgun = 0; } else durgun++; const s = gunluk[n];
        if (s && s[0][0] === 'y' && !yan && !kapali && durgun % 8 === 1) { for (const e of [...O.etkiler]) if (!e.kalici && !e.ana && (!e.kosul || e.kosul()) && 'y' + kisa(e.k ? e.k() : adYaz(e)) === s[0]) { if (e.npc && !oy.oturuyor) O.isinla(e.npc.x + .8, e.npc.z + .8, 0); try { const r = e.f(e); if (r && r.catch) r.catch(() => { }); } catch (h) { console.warn(h); } break; } }
        else if (durgun > 0 && durgun % 24 === 0 && O.isaretYer && !oy.oturuyor) { const q = typeof O.isaretYer === 'function' ? O.isaretYer() : O.isaretYer; if (q) O.isinla(q[0], q[2], 0); }
        if (durgun > 900) { gunluk.length = n; bitirSar(); }
      }
      if (performance.now() - bas > 25000) { gunluk.length = Math.min(gunluk.length, n); yerlestir(); return; }
      if (performance.now() - t > 28) { await new Promise(r => setTimeout(r, 0)); t = performance.now(); }
    }
    if (O.sarma && no === kosu) yerlestir();
  };
  /* anlık hâli geri koy, perdeyi aç */
  const yerlestir = () => {
    if (!evre) return; if (evre === 'sar') bitirSar(); evre = ''; ayarla(false); const a = hedef; hedef = null; if (!a) return; const d = O.durum, y = kopya(a.durum); for (const k of Object.keys(d)) if (!(k in y)) delete d[k]; Object.assign(d, y); if (d.sayilar) O.yeniSayi = false;
    ALAN.forEach(k => { if (k !== 'durus' && k !== 'silahta' && a.oy[k] !== undefined) oy[k] = a.oy[k]; }); oy.mermi = kopya(a.oy.mermi); if (a.saat != null && !O.saatHedef) O.saat = a.saat; O.kahveIcildi = a.serbest[0]; O.gazeteOkundu = a.serbest[1]; O.sonDakika = a.son; O.fenerAcik = a.fener && !!oy.fenerVar;
    if (a.olum) { oy.can = oy.nefes = 100; oy.ilkyardim = max(oy.ilkyardim, 1); if (oy.silah) { oy.mermi.tufek = [30, max(90, oy.mermi.tufek[1])]; oy.mermi.keskin = [5, max(10, oy.mermi.keskin[1])]; } }
    else if (!oy.oturuyor && !a.otur && !oy.kilit && !!O.tunelde === a.tunel) { O.isinla(a.p[0], a.p[2], a.yon, a.egim, Math.abs(a.p[1] - O.zemin(a.p[0], a.p[2], a.p[1] + .5)) < .6 ? O.zemin(a.p[0], a.p[2], a.p[1] + .5) : undefined); oy.durus = a.oy.durus || 'ayakta'; if (oy.silah && oy.silah === a.silah && !oy.silahKilit && !a.oy.silahta) O.silahKaldir(true); }
    else if (oy.oturuyor) { oy.yon = a.yon; oy.egim = a.egim; } oy.sonH = 0; O.fx.hasar = 0; $('bildirimler').textContent = ''; $('ipucu').textContent = ''; U.mermi(); U.altyazi(); sonYaz = O.gercek; U.bildir(a.olum ? 'Son andan devam ediyorsun' : 'Kaldığın yerden devam ediyorsun', 'iyi');
  };
  O.sarDurum = () => ({ evre, n, l: gunluk.length, yan, gunluk });
  addEventListener('pagehide', () => O.anlikYaz());
}
