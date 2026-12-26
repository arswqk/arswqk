// Arayuz: goruntu ustu bilgiler, menuler, ayarlar, dil secimi, dosya defteri ve pano pencereleri. Butun yazilar dil sozlugunden gelir
import { ayar, ayarYaz, ayarDinle, VARSAYILAN, KALITE, kis, sonra, iptal, zaman, depo } from './cekirdek.js';
import { G, birak, kilitle, bosalt, at } from './girdi.js';
import { t, varMi, dil, dilDinle, dilSec, sayfa, DILLER, sablon, ozelYukle, ozelDil, cevirmenVar, kendiCevir, DUNYA_DIL, dilAd } from './dil.js';
import * as Ci from './cizer.js';
import * as S from './ses.js';
export const $ = i => document.getElementById(i);
export const U = { acik: null, geri: null, pano: null };
export const yap = (e, k, ...c) => { const q = document.createElement(e); if (k) q.className = k; q.append(...c); return q; };
const dug = (m, f, k) => { const b = yap('button', k); b.textContent = m; b.onclick = f; return b; };
const EK = ['menu', 'duraklat', 'ayarlar', 'nasil', 'bolumler', 'dilSec', 'uyari', 'olum', 'son', 'yukle', 'cok', 'admin'];
export function ekran(ad) { for (const e of EK) $(e).hidden = e !== ad; U.acik = ad; const oyun = !ad; $('hud').hidden = !oyun; $('dokun').hidden = !(oyun && G.dokun); G.etkin = oyun && !U.pano; if (ad) birak(); bosalt(); if (ad && ad !== 'yukle') $(ad).querySelector('button:not(:disabled):not([hidden]):not(#mDil)')?.focus({ preventScroll: true }); }
export function dokunDurum() { document.body.classList.toggle('dk', G.dokun); document.body.classList.toggle('dik', innerHeight > innerWidth); $('dokun').hidden = !(U.acik === null && G.dokun && !U.pano); }
addEventListener('resize', dokunDurum);
export const T = k => t(k + (G.dokun ? '.m' : '')) === k + '.m' ? t(k) : t(k + (G.dokun ? '.m' : ''));   // telefonda farkli yazilan ipuclari
let hA = '', hZ = null;
export function hedef(ad, alt = '') { const m = ad ? t(ad) : ''; if (hA !== m) { hA = m; $('hedef').classList.remove('yeni'); void $('hedef').offsetWidth; $('hedef').classList.add('yeni'); } $('hedefAd').textContent = m; $('hedefAlt').textContent = alt; $('hedef').style.opacity = 1; iptal(hZ); hZ = sonra(14, () => { $('hedef').style.opacity = .4; }); }
let kZ = null, kK = null; export let kartAcik = false;
export const tusla = m => { const f = document.createDocumentFragment(); m.split(/(\[[^\]]+\])/).forEach(p => { if (p[0] === '[') { const k = document.createElement('kbd'); k.textContent = p.slice(1, -1); f.append(k); } else f.append(p); }); return f; };
export function kart(ad, m, s = 9, kapat = null) { iptal(kZ); $('kartAd').textContent = ad; $('kartM').replaceChildren(tusla(m)); $('kart').classList.add('ac'); kartAcik = true; kK = kapat; const son = zaman.t + 1.4; if (kapat) { const bak = () => { if (!kK) return; if (zaman.t > son && kapat()) kartKapat(); else kZ = sonra(.2, bak); }; bak(); } else kZ = sonra(s, kartKapat); }
export function kartKapat() { kK = null; iptal(kZ); $('kart').classList.remove('ac'); kartAcik = false; }
export const KIM = { S: 'n.solace', H: 'n.harrow', T: 'n.tallow', K: 'n.kaset', F: 'n.tobin', O: 'n.odile', I: 'n.ines', P: 'n.spiker', A: 'n.ambrose', C: 'n.sabine', G: 'n.bekci', X: 'n.felix' };
// kasette gecen konusmalarin sirasi
export const KSOZ = { k0: ['v0a', 'v0b', 'v0c', 'v0d'], k1: ['v1a', 'k1', 'v1b', 'v1c'], k2: ['v2a', 'k2', 'v2b', 'v2c', 'v2d'], k3: ['k3', 'v3a', 'v3b', 'v3c'], k4: ['v4a', 'k4', 'v4b'], k5: ['k5', 'v5a', 'v5b', 'v5c'], k6: ['v6a', 'k6', 'v6b', 'v6c'], k7: ['v7a', 'k7', 'v7b', 'v7c'], k8: ['k8', 'v8a', 'v8b', 'v8c', 'v8d'] };
S.S.altyazi = (k, m) => { const a = $('altyazi'); if (!k || !ayar.altyazi) { a.classList.remove('ac'); return; } a.children[0].textContent = t(KIM[k]); a.children[0].className = k; a.children[1].textContent = m; a.classList.add('ac'); };
export function dusunce(k, s = 4.5, p) { const a = $('altyazi'), m = t(k, p); if (S.konusuyor()) { sonra(1, () => dusunce(k, s, p)); return; } a.children[0].textContent = ''; a.children[1].textContent = m; a.classList.add('ac'); sonra(Math.max(s, m.length / 16), () => { if (!S.konusuyor() && a.children[1].textContent === m) a.classList.remove('ac'); }); }
let eS = ''; export function etiket(e) { const m = e ? t(e.ad, e.adP) + (e.uzak ? '|k' : '|e') + G.dokun : ''; if (m === eS) return; eS = m; $('nisan').className = e ? (e.uzak ? 'var uzak' : 'var') : ''; $('etiket').classList.toggle('ac', !!e); $('dEl').classList.toggle('var', !!e); if (!e) return; $('etiketTus').textContent = G.dokun ? '' : e.uzak ? t('tus.sol') : 'E'; $('etiketAd').textContent = t(e.ad, e.adP); }
export const halka = q => { $('halkaK').classList.toggle('ac', q > 0); $('halka').style.strokeDasharray = `${q * 100} 100`; };
export function durumCiz(O) { $('yarik').classList.toggle('ac', !!O.kabin); $('cubuk').classList.toggle('ac', O.guc < .995); $('cubuk').classList.toggle('yor', !!O.yorgun); $('guc').style.transform = `scaleX(${O.guc})`; $('maskeC').classList.toggle('ac', O.maskeVar && (O.maske || O.maskeS < .99)); $('maskeI').style.transform = `scaleX(${O.maskeS})`; $('nisan').style.visibility = ayar.nisan && !O.sahneKam ? 'visible' : 'hidden'; $('dFener').hidden = !O.fenerVar; $('dMaske').hidden = !O.maskeVar; $('dFener').classList.toggle('ac', O.fener); $('dMaske').classList.toggle('ac', O.maske); }
export function maskeler(d, sira) { $('maskeler').hidden = !d; if (!d) return; $('maskeler').replaceChildren(...d.map((v, i) => { const c = Ci.tuval(76, 88); Ci.maske(c.getContext('2d'), 84, i); c.className = v ? 'var' : i === sira ? 'sira' : ''; c.title = t('n.' + Ci.MASKE[i]); return c; })); }
export const ESYA = ['gazoz', 'sargi', 'kurmali', 'flas']; let kemS = '';
export function kemer(e, jeton) { const s = ESYA.map(k => e[k] || 0).join() + jeton + G.dokun; if (s === kemS) return; kemS = s; const L = ESYA.map((k, i) => [k, i]).filter(([k]) => e[k] > 0).map(([k, i]) => { const c = Ci.tuval(80), d = yap('div', '', c); d.id = 'k_' + k; Ci.esya(c.getContext('2d'), 80, k); const b = yap('b'); b.textContent = e[k]; const q = yap('kbd'); q.textContent = i + 1; d.append(b, q); d.title = t('es.' + k); d.addEventListener('pointerdown', ev => { ev.preventDefault(); ev.stopPropagation(); at('e' + (i + 1)); }); return d; }); if (jeton) { const c = Ci.tuval(80), d = yap('div', '', c); Ci.esya(c.getContext('2d'), 80, 'jeton'); const b = yap('b'); b.textContent = jeton; d.append(b); d.title = t('es.jeton'); L.push(d); } $('kemer').replaceChildren(...L); }
export const kemerOyna = k => { const e = $('k_' + k); if (e) { e.classList.remove('kul'); void e.offsetWidth; e.classList.add('kul'); } };
export const sayac = m => { $('sayac').textContent = m; $('sayac').classList.toggle('ac', m !== ''); };
export const gurultu = q => { $('gurultu').classList.toggle('ac', q !== null); if (q !== null) { $('gurI').style.transform = `scaleX(${kis(q)})`; $('gurultu').classList.toggle('cok', q > .65); } };
export const uyariY = (k, iyi = false) => { const e = $('uyariY'), m = k ? t(k) : ''; if (e._m === m) return; e._m = m; if (m) e.textContent = m; e.classList.toggle('ac', !!m); e.classList.toggle('iyi', iyi); };
export function kayit() { $('kayit').classList.add('ac'); sonra(2, () => $('kayit').classList.remove('ac')); }
let bZ = null; export function bildir(m) { $('bildirim').textContent = m; $('bildirim').classList.add('ac'); iptal(bZ); bZ = sonra(3, () => $('bildirim').classList.remove('ac')); }
const UR = { harrow: '#ff5a4c', brine: '#5cc4ff', solace: '#f6ead2', poised: '#ff7ac0', mirth: '#ffc428', tallow: '#ffb84a' };
export function unvan(k, no) { const e = $('unvan'); e.style.setProperty('--r', UR[k]); $('unvNo').textContent = t('ui.kayitNo', { n: no }); $('unvAd').textContent = t('n.' + (k === 'poised' ? 'poise' : k)); $('unvAlt').textContent = t('u.' + k); e.classList.add('ac'); sonra(4.4, () => e.classList.remove('ac')); }
export const unvanKapat = () => $('unvan').classList.remove('ac');
export function okCiz(p, kam) { const o = $('ok'); if (!p) { o.classList.remove('ac'); return; } const v = p.clone().project(kam), arka = v.z > 1; let x = v.x, y = v.y; if (arka) { x = -x; y = -Math.abs(y) - 1; } const kn = arka || Math.abs(x) > .82 || Math.abs(y) > .74; if (kn) { const m = Math.max(Math.abs(x) / .82, Math.abs(y) / .74); x /= m; y /= m; } o.style.transform = `translate(${(x * .5 + .5) * innerWidth}px,${(-y * .5 + .5) * innerHeight}px)`; o.children[0].style.transform = `rotate(${kn ? Math.atan2(x, y) : Math.PI}rad)`; o.children[1].textContent = Math.round(p.distanceTo(kam.position)) + ' m'; o.classList.add('ac'); }
const bC = () => $('basC').getContext('2d');
export function basinc(p, lo = 0, hi = 0, dolu = 0) { $('basinc').classList.toggle('ac', p !== null); if (p === null) return; const x = bC(), W = 300, X = W / 2, Y = 150, r = 116, a = q => Math.PI + q * Math.PI; x.clearRect(0, 0, W, 180); x.lineWidth = 26; const y = (q, w, c) => { x.beginPath(); x.arc(X, Y, r, a(q), a(w)); x.strokeStyle = c; x.stroke(); }; y(0, 1, '#0b0d15d0'); y(lo, hi, '#58c23c'); y(.92, 1, '#e0283a'); x.lineWidth = 7; x.beginPath(); x.arc(X, Y, r - 24, a(0), a(kis(dolu))); x.strokeStyle = '#efbe52'; x.stroke(); const q = a(kis(p, 0, 1.03)); x.beginPath(); x.moveTo(X, Y); x.lineTo(X + Math.cos(q) * (r + 6), Y + Math.sin(q) * (r + 6)); x.strokeStyle = '#f6ead2'; x.lineWidth = 7; x.lineCap = 'round'; x.stroke(); x.beginPath(); x.arc(X, Y, 10, 0, 7); x.fillStyle = '#f6ead2'; x.fill(); x.lineCap = 'butt'; }
// ---- pano pencereleri
let kapF = null, tusF = null;
export function pano(ad, ic, { alt = [], kap = null, tus = null, id = 'pano' } = {}) { if (U.pano) U.panoKapat(); U.pano = id; kapF = kap; tusF = tus; if (id === 'pano') { $('panoAd').textContent = ad; $('panoIc').replaceChildren(...[].concat(ic)); $('panoAlt').replaceChildren(...alt); } $(id).hidden = false; $('dokun').hidden = true; G.etkin = false; birak(); bosalt(); U.panoKapat = () => { const k = kapF; U.pano = null; U.panoKapat = null; U.bulmaca = false; kapF = tusF = null; $(id).hidden = true; if (U.acik === null) { G.etkin = true; dokunDurum(); bosalt(); kilitle(); } k?.(); }; }
addEventListener('keydown', e => { if (!U.pano) return; if (e.code === 'Escape' || (e.code === 'Tab' && U.pano === 'dosya')) { e.preventDefault(); e.stopImmediatePropagation(); U.panoKapat(); } else tusF?.(e); }, true); $('panoX').onclick = $('dosyaX').onclick = () => U.panoKapat?.();
export { dug };
export function panoNot(m) { const p = yap('p', 'yardimN'); p.textContent = m; $('panoIc').querySelector('.yardimN')?.remove(); $('panoIc').prepend(p); }
export function belge(ad, metin, kap) { const k = yap('div', 'kagit'); k.textContent = metin; pano(ad, k, { kap }); S.cal('kagit', { y: 0 }); }
export function sifre(kod, simge, tamam, yanlis) {
  let y = '', son = false; const E = yap('output', 'gosterge'); E.textContent = '····'; const sm = yap('div', 'simgeler', ...simge.map(a => { const c = Ci.tuval(124); Ci.atlas(c, 'simge', Ci.SIMGE[a]); return c; }));
  const bas = k => { if (son) return; S.cal('tus', { v: .6, y: 0 }); if (k === '⌫') y = y.slice(0, -1); else if (y.length < 4) y += k; E.classList.remove('yan'); E.textContent = y.padEnd(4, '·'); if (y.length < 4) return; if (y === kod) { son = true; S.cal('dogru'); setTimeout(() => { U.panoKapat?.(); tamam(); }, 450); } else { S.cal('yanlis'); E.classList.add('yan'); yanlis?.(); const z = y; setTimeout(() => { if (y === z) { y = ''; E.textContent = '····'; E.classList.remove('yan'); } }, 700); } };
  pano(t('ui.sifre'), [sm, E, yap('div', 'tuslar', ...['1', '2', '3', '4', '5', '6', '7', '8', '9', '⌫', '0'].map(k => dug(k, () => bas(k))))], { tus: e => { if (/^[0-9]$/.test(e.key)) bas(e.key); else if (e.key === 'Backspace') bas('⌫'); } }); U.bulmaca = true;
}
// ---- dosya defteri: canavarlar, belgeler, kasetler, anilar
let dSek = 'canavar'; const CAN = [['harrow', 'a_harrow'], ['mirth', 'a_mirth'], ['poised', 'a_poised'], ['tallow', 'a_tallow'], ['brine', 'a_brine'], ['solace', 'a_solace']];
export function dosyaAc(H, dinle, kap) { const ciz = () => {
  $('dosyaS').replaceChildren(...['canavar', 'belge', 'kaset', 'ani'].map(s => { const n = { canavar: H.canavar.length + '/6', belge: H.belge.length, kaset: H.kaset.length + '/9', ani: H.ani.length + '/12' }[s], b = dug(`${t('ds.' + s)} ${n}`, () => { dSek = s; ciz(); }); b.role = 'tab'; b.ariaSelected = s === dSek; return b; })); let L = [];
  const kr = (b, m, y, c, d) => { const k = yap('div', 'dkart' + (y ? ' yok' : '')); if (c) k.append(c); const B = yap('b'), P = yap('p'); B.textContent = b; P.textContent = m; k.append(B, P); if (d) k.append(d); return k; };
  if (dSek === 'canavar') L = CAN.map(([k, a]) => { const v = H.canavar.includes(k), c = Ci.tuval(320); if (v) Ci.atlas(c, a); else { const x = c.getContext('2d'); x.fillStyle = '#2f3547'; x.fillRect(0, 0, 320, 320); x.fillStyle = '#596280'; x.font = '800 150px Grandstander'; x.textAlign = 'center'; x.fillText('?', 160, 212); } return kr(v ? t('n.' + (k === 'poised' ? 'poise' : k)) : '???', v ? t('d.' + k) : t('ds.bilinmiyor'), !v, c); });
  else if (dSek === 'belge') L = H.belge.map(k => { const d = dug(t('ui.oku'), () => belge(t('b.' + k), t('b.' + k + '.m'), () => dosyaAc(H, dinle, kap)), 'ikinci'); return kr(t('b.' + k), t('b.' + k + '.m').split('\n').filter(Boolean)[0].slice(0, 90), false, null, d); });
  else if (dSek === 'kaset') L = H.kaset.slice().sort().map(k => { const d = dug(t('ui.izle'), () => dinle(k, () => dosyaAc(H, dinle, kap))), m = kr(t('ks.' + k), KSOZ[k].map(q => t('r.' + q)).join(' '), false, null, d), s = yap('small'); s.textContent = t('kt.' + k); m.firstChild.after(s); return m; });
  else L = Array.from({ length: 12 }, (_, i) => { const v = H.ani.includes(i), c = Ci.tuval(200); if (v) Ci.atlas(c, ['aile', 'kardes', 'balina', 'mirth', 'gunes', 'ninni', 'poised', 'pasta', 'tallow', 'zincir', 'goz', 'harrow'][i]); return kr(v ? t('an.' + i).split(':')[0] : '···', v ? t('an.' + i).split(':').slice(1).join(':').trim() : t('ds.kayipAni'), !v, v ? c : null); });
  if (!L.length) L = [kr(t('ds.bos'), t('ds.bosAlt'), true)]; $('dosyaIc').replaceChildren(...L); $('dosyaIc').scrollTop = 0;
}; pano('', [], { id: 'dosya', kap }); ciz(); S.cal('kagit', { y: 0, v: .6 }); }
// ---- ayarlar
const YZ = v => dil.kod === 'tr' ? '%' + v : v + '%', ks = (k, n) => () => Array.from({ length: n }, (_, i) => t(`ay.${k}.${i}`));
const AY = {
  grafik: [['kalite', KALITE.map((_, i) => 'k' + i)], ['olcek', 50, 100, 5, YZ], ['otoOlcek'], ['golge', ks('golge', 4)], ['fps', () => [t('ay.yok'), '30', '60'], [0, 30, 60]], ['fov', 60, 100, 1, v => v + '°'], ['parlak', 60, 180, 5, YZ], ['isilti'], ['toz'], ['kum'], ['sapma'], ['fpsGoster']],
  ses: [['ana', 0, 100, 5, YZ], ['muzik', 0, 100, 5, YZ], ['efekt', 0, 100, 5, YZ], ['konusma', 0, 100, 5, YZ], ['altyazi'], ['altyaziBoy', 80, 160, 10, YZ]],
  kontrol: [['hassas', 20, 300, 5, YZ], ['dokunHassas', 20, 300, 5, YZ], ['tersY'], ['kosuKilit'], ['dugme', 70, 140, 5, YZ], ['solak'], ['titresim']],
  oynanis: [['zorluk', ks('zorluk', 3)], ['nisan'], ['kan'], ['ani'], ['isikYanip'], ['sarsinti', 0, 100, 10, YZ]],
}; AY.grafik[0][1] = ks('kalite', 4);
let sek = 'grafik', degisti = false;
export function ayarCiz() {
  $('aSekme').replaceChildren(...Object.keys(AY).map(s => { const b = dug(t('ay.s.' + s), () => { sek = s; ayarCiz(); $('aIc').scrollTop = 0; }); b.role = 'tab'; b.ariaSelected = s === sek; return b; }), dug(t('ui.dil'), () => { const g = U.ayarGeri; dilAc(() => { ayarAc(g); }); }));
  $('aIc').replaceChildren(...AY[sek].map(([k, a, b, adim, yz]) => {
    const s = yap('div', 'sat'), l = yap('label'); l.textContent = t('ay.' + k); l.htmlFor = 'a_' + k; if (varMi(`ay.${k}.a`)) { const q = yap('small'); q.textContent = t(`ay.${k}.a`); l.append(q); } const d = yap('div', 'deg');
    if (typeof a === 'function') { const g = yap('div', 'secenek'); g.id = 'a_' + k; const S_ = a(), dg = b || S_.map((_, i) => i); S_.forEach((m, i) => { const q = dug(m, () => { ayarYaz(k, dg[i]); if (k === 'kalite') { ayarYaz('golge', i); degisti = true; $('aNot').textContent = t('ay.yenile'); } ayarCiz(); }); q.ariaPressed = ayar[k] === dg[i]; g.append(q); }); d.append(g); }
    else if (a === undefined) { const q = dug('', () => { ayarYaz(k, !ayar[k]); q.ariaChecked = !!ayar[k]; }, 'ac_'); q.id = 'a_' + k; q.role = 'switch'; q.ariaChecked = !!ayar[k]; q.ariaLabel = t('ay.' + k); d.append(q); }
    else { const q = yap('input'); q.type = 'range'; q.id = 'a_' + k; q.min = a; q.max = b; q.step = adim; q.value = ayar[k]; const o = yap('output'); o.textContent = yz(ayar[k]); q.oninput = () => { ayarYaz(k, +q.value); o.textContent = yz(ayar[k]); }; d.append(q, o); }
    s.append(l, d); return s;
  }));
}
export function ayarAc(geri) { U.ayarGeri = geri; ekran('ayarlar'); $('aNot').textContent = degisti ? t('ay.yenile') : ''; U.ilkK ??= ayar.kalite; ayarCiz(); $('aKapat').onclick = () => { if (degisti && U.ilkK !== ayar.kalite) { depo.koy('donus', 1); location.reload(); } else { degisti = false; geri(); } }; }
$('aSifir').onclick = () => { const k0 = ayar.kalite; for (const k in VARSAYILAN) ayarYaz(k, VARSAYILAN[k]); if (k0 !== ayar.kalite) degisti = true; ayarCiz(); };
export const cssAyar = () => { const s = document.documentElement.style; s.setProperty('--d', ayar.dugme / 100); s.setProperty('--a', ayar.altyaziBoy / 100); document.body.classList.toggle('solak', ayar.solak); }; ayarDinle(cssAyar);
const NAS = ['pc', 'tel', 'kol', 'sak', 'maske', 'esya', 'ipucu', 'cok', 'hak'];
export function nasilAc(geri) { $('nIc').replaceChildren(...NAS.map(a => { const d = yap('div'), h = yap('h3'); h.textContent = t(`na.${a}`); d.append(h, ...t(`na.${a}.m`).split('\n').map(x => { const p = yap('p'); p.append(tusla(x)); return p; })); return d; })); ekran('nasil'); $('nKapat').onclick = geri; }
// ---- dil ekrani
export function dilAc(geri) {
  const ciz = () => { $('dBas').textContent = t('ui.dil'); const o = ozelDil(); $('dIc').replaceChildren(...[...Object.entries(DILLER), ...(o ? [['ozel', o.ad]] : [])].map(([k, ad]) => { const b = dug(ad, async () => { $('dDurum').textContent = t('dil.yukleniyor'); await dilSec(k); $('dDurum').textContent = ''; ciz(); }); b.lang = k; b.ariaPressed = dil.kod === k; return b; }));
    const s = $('dOto'); s.replaceChildren(new Option(t('dil.oto'), '')); for (const k of DUNYA_DIL) s.append(new Option(dilAd(k), k)); };
  ciz(); ekran('dilSec'); $('dKapat').onclick = geri; $('dDurum').textContent = '';
  $('dSablon').onclick = () => { const a = yap('a'); a.href = URL.createObjectURL(new Blob([sablon()], { type: 'application/json' })); a.download = 'hollowgrin-ceviri.json'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); $('dDurum').textContent = t('dil.indi'); };
  $('dDosyaY').onchange = async e => { const f = e.target.files[0]; e.target.value = ''; if (!f) return; try { const n = ozelYukle(await f.text()); await dilSec('ozel'); ciz(); $('dDurum').textContent = t('dil.yuklendi', { n }); } catch { $('dDurum').textContent = t('dil.hata'); } };
  $('dOto').onchange = async e => { const k = e.target.value; if (!k) return; if (!cevirmenVar()) { $('dDurum').textContent = t('dil.otoYok'); return; } try { $('dDurum').textContent = t('dil.cevriliyor', { n: 0 }); await kendiCevir(k, dilAd(k), q => { $('dDurum').textContent = t('dil.cevriliyor', { n: Math.round(q * 100) }); }); await dilSec('ozel'); ciz(); $('dDurum').textContent = t('dil.otoTamam'); } catch (h) { console.warn(h); $('dDurum').textContent = t('dil.otoYok'); } };
}
dilDinle(() => { eS = kemS = hA = ''; $('mDil').lastElementChild.textContent = dil.ozel ? ozelDil().ad : DILLER[dil.kod]; if (U.acik === 'ayarlar') ayarCiz(); });
