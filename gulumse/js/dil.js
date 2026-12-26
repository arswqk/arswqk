// Dil sistemi: arayuz, altyazi ve duvardaki butun yazilar tek sozlukten gelir. Oyuncu kendi cevirisini de yukleyebilir.
import { depo, kalite } from './cekirdek.js';
export const DILLER = { tr: 'Türkçe', en: 'English', es: 'Español', pt: 'Português', fr: 'Français', de: 'Deutsch', it: 'Italiano', pl: 'Polski', ru: 'Русский', id: 'Bahasa Indonesia', ar: 'العربية', ja: '日本語', ko: '한국어', zh: '简体中文' };
const SAG = /^(ar|fa|he|iw|ur|ps|yi|dv|ckb|sd|ug)\b/, din = [];
let S = {}, Y = {};                                                    // secili dil, yedek (Ingilizce)
export const dil = { kod: 'tr', ses: 'tr', sag: false, ozel: false };
export const dilDinle = f => din.push(f);
export const t = (k, p) => { let m = S[k] ?? Y[k] ?? k; if (p) for (const a in p) m = m.replaceAll('{' + a + '}', p[a]); return m; };
export const varMi = k => (S[k] ?? Y[k]) !== undefined;
const al = async k => { const r = await fetch(`dil/${k}.json`); if (!r.ok) throw new Error('dil ' + k); return r.json(); };
export const ozelDil = () => depo.al('ozelDil', null);
export function ilkDil() { const k = depo.al('dil', null); if (k && (DILLER[k] || (k === 'ozel' && ozelDil()))) return k; for (const n of navigator.languages || [navigator.language || 'tr']) { const a = n.toLowerCase().split('-')[0]; if (DILLER[a]) return a; } return 'tr'; }
export async function dilSec(kod) {
  if (!Object.keys(Y).length) Y = await al('en').catch(() => ({}));
  const o = kod === 'ozel' ? ozelDil() : null; if (kod === 'ozel' && !o) kod = 'tr';
  S = o ? o.s : kod === 'en' ? Y : await al(kod).catch(() => { kod = 'en'; return Y; });
  Object.assign(dil, { kod, ozel: !!o, ses: o ? (DILLER[o.ses] ? o.ses : 'en') : kod, bcp: o ? o.kod || 'und' : kod }); dil.sag = SAG.test(dil.bcp); depo.koy('dil', kod);
  document.documentElement.lang = dil.bcp; document.documentElement.dir = dil.sag ? 'rtl' : 'ltr'; sayfa(); await fontlar(); duvarYaz(); din.forEach(f => f());
}
export function sayfa(k = document) { k.querySelectorAll('[data-t]').forEach(e => { e.textContent = t(e.dataset.t); }); k.querySelectorAll('[data-ta]').forEach(e => { e.setAttribute('aria-label', t(e.dataset.ta)); }); }
// ---- ozel ceviri: sablon indir, dosya yukle, tarayicinin cevirmeni
export function sablon() { const v = { language: 'Your language', code: 'xx', voice: 'en', note: 'Translate only the values. Keep {n}, [E] and <b> marks. Upload this file in Settings > Language.', texts: {} }; for (const k of Object.keys(Y).sort()) v.texts[k] = S[k] ?? Y[k]; return JSON.stringify(v, null, 1); }
export function ozelYukle(m) { const v = JSON.parse(m), s = v.texts || v; const T = {}; let n = 0; for (const k in Y) if (typeof s[k] === 'string' && s[k].trim()) { T[k] = s[k].slice(0, 1200); n++; } if (!n) throw new Error('bos'); depo.koy('ozelDil', { ad: String(v.language || 'Custom').slice(0, 40), kod: String(v.code || 'und').slice(0, 12), ses: v.voice || 'en', s: T }); return n; }
export const cevirmenVar = () => 'Translator' in self;
export async function kendiCevir(kod, ad, ilerle) {
  const c = await self.Translator.create({ sourceLanguage: 'en', targetLanguage: kod, monitor(m) { m.addEventListener('downloadprogress', e => ilerle(e.loaded * .3)); } }); const T = {}, K = Object.keys(Y); let i = 0;
  for (const k of K) { const im = []; const g = Y[k].replace(/\[[^\]]+\]|\{[^}]+\}/g, m => { im.push(m); return `⟦${im.length - 1}⟧`; }); try { T[k] = (await c.translate(g)).replace(/⟦\s*(\d+)\s*⟧/g, (m, n) => im[n] ?? ''); if (im.some(q => !T[k].includes(q))) T[k] = Y[k]; } catch { T[k] = Y[k]; } if (++i % 8 === 0) ilerle(.3 + .7 * i / K.length); }
  depo.koy('ozelDil', { ad, kod, ses: 'en', s: T });
}
export const DUNYA_DIL = 'af sq am hy az eu be bn bs bg ca hr cs da nl et fi gl ka el gu he hi hu is ga kk km kn ky lo lt lv mk ms ml mr mn ne no fa pa ro sr si sk sl so sw sv ta te th uk ur uz vi zu'.split(' ');
export const dilAd = k => { try { return new Intl.DisplayNames([k], { type: 'language' }).of(k); } catch { return k; } };
// ---- yazi tipleri
const BASLIK = { ja: 'KitapJa', ko: 'KitapKo', zh: 'KitapZh', ar: 'KitapAr', ru: 'KitapRu' };
const ek = () => BASLIK[dil.kod] ? BASLIK[dil.kod] + ',' : '';
export const FONT = { el: () => `${ek()}Pastel,Grandstander,"Comic Sans MS","Chalkboard SE",cursive`, kan: () => `Islak,${ek()}Impact,"Arial Black",sans-serif`, baslik: () => `Grandstander,${ek()}"Arial Black",system-ui,sans-serif`, duz: () => `Figtree,${ek()}system-ui,sans-serif`, neon: () => `Grandstander,${ek()}"Arial Black",system-ui,sans-serif` };
const AG = { el: 400, kan: 400, baslik: 800, duz: 600, neon: 800 };
async function fontlar() { document.documentElement.style.setProperty('--ek', BASLIK[dil.kod] || 'Figtree'); if (!document.fonts?.load) return; const m = [t('t.avlu'), t('c.aile'), t('k.bak'), 'ĞÜŞİÖÇğüşıöç'].join(''); await Promise.race([Promise.all(['Grandstander', 'Islak', 'Pastel', 'Figtree', BASLIK[dil.kod]].filter(Boolean).flatMap(f => [400, 600, 800].map(w => document.fonts.load(`${w} 40px ${f}`, m).catch(() => { })))), new Promise(r => setTimeout(r, 4000))]); }
// ---- duvar yazilari: atlas resmi + secili dildeki metinler
const A = {}; let yer = null; export const atlasDoku = {};              // ad -> {im, c, tx}
export async function atlasKur(THREE) {
  const k = kalite().k; yer ??= await fetch('doku/yazi.json').then(r => r.json());
  await Promise.all(['cizim', 'kan', 'afis'].map(async ad => { const im = new Image(); im.src = `doku/${k ? 'k/' : ''}${ad}.webp`; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const tx = new THREE.CanvasTexture(c); tx.flipY = false; tx.colorSpace = THREE.SRGBColorSpace; tx.premultiplyAlpha = ad !== 'afis'; tx.anisotropy = k ? 2 : 8; A[ad] = { im, c, tx, s: k ? .5 : 1 }; atlasDoku[ad] = tx; }));
}
const tek = /[\u0590-\u08ff\u0900-\u109f\u1780-\u17ff\ufb1d-\ufefc]/;    // harfleri bitisen yazilar tek tek dondurulmez
let r_ = 7; const rs = () => (r_ = (r_ * 16807) % 2147483647) / 2147483647, ru = (a, b) => a + rs() * (b - a);
export function duvarYaz() { if (!yer) return; for (const ad in A) { const { im, c, tx, s } = A[ad], x = c.getContext('2d', { willReadFrequently: ad === 'kan' }); x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, c.width, c.height); x.drawImage(im, 0, 0); let n = 0; for (const [at, X, Yy, k, b, renk, en, don, f, kontur, hiza] of yer) { if (at !== ad) continue; r_ = 101 + n++ * 977; const m = k[0] === '=' ? k.slice(1) : t(k); if (m) yazBas(x, m, X * s, Yy * s, b * s, '#' + renk, en * s, don, f, kontur && '#' + kontur, hiza || 'center'); } tx.needsUpdate = true; } }
export function yazBas(x, m, X, Y_, b, renk, en, don = 0, f = 'el', kontur = null, hiza = 'center') {
  x.save(); x.translate(X, f === 'kan' ? Y_ : Y_ - b * .35); x.rotate(-don * Math.PI / 180); x.direction = tek.test(m) && SAG.test(dil.bcp) ? 'rtl' : 'ltr'; x.textBaseline = 'middle'; x.lineJoin = 'round'; const font = q => { x.font = `${AG[f]} ${q}px ${FONT[f]()}`; }; font(b); let w = x.measureText(m).width; if (w > en) { b *= Math.max(.34, en / w); font(b); w = x.measureText(m).width; } const sk = w > en ? en / w : 1; x.scale(sk, 1); x.textAlign = hiza === 'left' ? 'left' : 'center';
  if (f === 'el') {                                                    // mum boya: harfler oynak, dolgusu puruzlu
    const ciz = () => { if (tek.test(m)) { x.fillText(m, 0, 0); return; } let q = -w / 2; x.textAlign = 'left'; for (const h of m) { const g = x.measureText(h).width; x.save(); x.translate(q + g / 2, ru(-.05, .05) * b); x.rotate(ru(-.10, .10)); x.fillText(h, -g / 2, 0); x.restore(); q += g; } };
    x.fillStyle = renk; x.globalAlpha = .55; ciz(); r_ = 55; x.globalAlpha = .8; ciz(); x.globalCompositeOperation = 'destination-out'; x.globalAlpha = .5; for (let i = 0; i < w * b / 22; i++) x.fillRect(ru(-w / 2, w / 2), ru(-b * .6, b * .6), ru(.6, 2) * b / 34, ru(.5, 1.3) * b / 34);
  } else if (f === 'kan') {
    x.fillStyle = renk; x.fillText(m, 0, 0); const P = x.getTransform(), W = Math.ceil(w), H = Math.ceil(b * 1.4), v = x.getImageData(P.e - w * sk / 2, P.f - H / 2, Math.max(1, Math.ceil(w * sk)), H), n = Math.round(w / b * 5); for (let i = 0; i < n; i++) { const cx = Math.floor(ru(.02, .98) * v.width); let y = v.height - 1; while (y > 0 && v.data[(y * v.width + cx) * 4 + 3] < 128) y--; if (y < H * .35) continue; const px = cx / sk - w / 2, py = y - H / 2, u = ru(.12, .8) * b * (rs() < .3 ? 1.5 : .7), k = ru(.018, .036) * b; x.beginPath(); x.moveTo(px - k * 1.6, py - k * 2); x.quadraticCurveTo(px - k, py, px - k * .8, py + u); x.arc(px, py + u, k * 1.15, Math.PI, 0, true); x.quadraticCurveTo(px + k, py, px + k * 1.6, py - k * 2); x.fill(); }
  } else if (f === 'neon') {
    x.shadowColor = renk; x.shadowBlur = b * .42; x.fillStyle = renk; x.globalAlpha = .55; x.fillText(m, 0, 0); x.globalAlpha = 1; x.shadowBlur = b * .16; x.lineWidth = b * .13; x.strokeStyle = renk; x.strokeText(m, 0, 0); x.shadowBlur = 0; x.lineWidth = b * .05; x.strokeStyle = '#fffdf4'; x.fillStyle = '#0b0a10'; x.fillText(m, 0, 0); x.strokeText(m, 0, 0);
  } else { if (kontur) { x.lineWidth = b * .2; x.strokeStyle = kontur; x.strokeText(m, 0, 0); } x.fillStyle = renk; x.fillText(m, 0, 0); }
  x.restore();
}
