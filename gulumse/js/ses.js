// WebAudio: 3B konumlu efektler, muzik gecisi, konusma ve altyazi
import { ayar, ayarDinle, kis, zaman, dokunmatik, rast } from './cekirdek.js';
import { t, varMi, dil, dilDinle } from './dil.js';
let C = null, K = {}, yanki, liste = [], soz = null, sozY = {}, sozD = ''; const tam = {}, bek = {}, don = {}; export const S = { hazir: false, konusan: null, altyazi: null, duv: .25 };
const v = k => (ayar[k] / 100) ** 1.5;
export function sesKur() {
  if (C) { C.resume?.().catch(() => { }); return; } const A = window.AudioContext || window.webkitAudioContext; if (!A) return; try { C = new A(dokunmatik ? { sampleRate: 32000 } : {}); } catch { try { C = new A(); } catch { return; } }
  const g = (h) => { const q = C.createGain(); q.connect(h); return q; }, kom = C.createDynamicsCompressor(); kom.threshold.value = -14; kom.ratio.value = 5; kom.connect(C.destination); K.ana = g(kom); K.muzik = g(K.ana); K.efekt = g(K.ana); K.konusma = g(K.ana); K.alcak = C.createBiquadFilter(); K.alcak.type = 'lowpass'; K.alcak.frequency.value = Math.min(20000, C.sampleRate * .49); K.alcak.connect(K.efekt); K.kis = g(K.muzik);
  const n = C.sampleRate * 2.4 | 0, b = C.createBuffer(2, n, C.sampleRate); for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); let y = 0; for (let i = 0; i < n; i++) { const t = i / C.sampleRate; y += ((Math.random() * 2 - 1) - y) * (.5 - t * .16); d[i] = y * Math.exp(-t * 2.6) * (t < .012 ? .2 : 1); } } yanki = C.createConvolver(); yanki.buffer = b; const yg = K.yg = C.createGain(); yg.gain.value = .5; yanki.connect(yg); yg.connect(K.efekt); ses_(); S.hazir = true; C.resume?.().catch(() => { });
}
function ses_() { if (!C) return; const t = C.currentTime; K.ana.gain.setTargetAtTime(v('ana'), t, .05); K.muzik.gain.setTargetAtTime(v('muzik') * .75, t, .05); K.efekt.gain.setTargetAtTime(v('efekt'), t, .05); K.konusma.gain.setTargetAtTime(v('konusma') * 1.15, t, .05); }
ayarDinle(k => { if (['ana', 'muzik', 'efekt', 'konusma'].includes(k)) ses_(); });
export async function sesListe() { liste = await fetch('ses/liste.json').then(r => r.json()); }
// konusma paketi: dil basina tek dosya, json'da her cumlenin bayt araligi ve suresi. Paket yoksa yalniz altyazi
async function sozAl() { const k = dil.ses; if (sozD === k) return; sozD = k; soz = null; for (const d of k === 'en' ? ['en'] : [k, 'en']) try { const [y, b] = await Promise.all([fetch(`ses/soz/${d}.json`).then(r => { if (!r.ok) throw 0; return r.json(); }), fetch(`ses/soz/${d}.mp3`).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); })]); if (sozD === k) { sozY = y; soz = b; } return; } catch { /* sonraki */ } }
dilDinle(sozAl); const KIM = { s: 'S', h: 'H', w: 'T', k: 'K', b: 'F', o: 'O', i: 'I' }, FK = { v0a: 'P', v0b: 'P', v0c: 'P', v0d: 'X', v1a: 'P', v1b: 'A', v1c: 'P', v2a: 'C', v2b: 'C', v2c: 'I', v2d: 'C', v3a: 'G', v3b: 'G', v3c: 'G', v4a: 'O', v4b: 'O', v5a: 'S', v5b: 'A', v5c: 'S', v6a: 'P', v6b: 'P', v6c: 'S', v7a: 'G', v7b: 'G', v7c: 'O', v8a: 'C', v8b: 'I', v8c: 'C', v8d: 'S', k1: 'A', k2: 'A', k3: 'A', k4: 'A', k5: 'A', k6: 'A', k7: 'A', k8: 'I' };
const cozum = b => new Promise((r, h) => { const s = C.decodeAudioData(b, r, h); s?.catch?.(h); });
async function getir(ad) { if (tam[ad]) return tam[ad]; return bek[ad] ??= fetch(`ses/${ad}.mp3`).then(r => r.arrayBuffer()).then(cozum).then(b => tam[ad] = b).catch(() => { delete bek[ad]; return null; }); }
export async function onYukle() { if (!C) return; const L = liste.filter(a => !/^m_/.test(a)); for (let i = 0; i < L.length; i += 6) await Promise.all(L.slice(i, i + 6).map(getir)); getir('m_kovala'); getir('m_beklenti'); }
const ucuz = dokunmatik;
export function dinleyici(p, yaw, pitch) { if (!C) return; const L = C.listener, f = [-Math.sin(yaw) * Math.cos(pitch), Math.sin(pitch), -Math.cos(yaw) * Math.cos(pitch)]; if (L.positionX) { const t = C.currentTime; L.positionX.setTargetAtTime(p.x, t, .02); L.positionY.setTargetAtTime(p.y, t, .02); L.positionZ.setTargetAtTime(p.z, t, .02); L.forwardX.setTargetAtTime(f[0], t, .02); L.forwardY.setTargetAtTime(f[1], t, .02); L.forwardZ.setTargetAtTime(f[2], t, .02); } else { L.setPosition(p.x, p.y, p.z); L.setOrientation(...f, 0, 1, 0); } }
function panK(p) { const q = C.createPanner(); q.panningModel = ucuz ? 'equalpower' : 'HRTF'; q.distanceModel = 'inverse'; q.refDistance = 2.2; q.rolloffFactor = 1.15; q.maxDistance = 60; koyP(q, p); return q; }
const koyP = (q, p) => { if (q.positionX) { q.positionX.value = p.x; q.positionY.value = p.y ?? 1.5; q.positionZ.value = p.z; } else q.setPosition(p.x, p.y ?? 1.5, p.z); };
let say = 0;
export function cal(ad, { v: g = 1, p = null, hiz = 1, sap = .06, y = .35, ref = null, gec = 0 } = {}) {
  if (Array.isArray(p)) p = { x: p[0], y: p[1], z: p[2] }; const h = { dur() { h.bitti = true; try { h.s?.stop(); } catch { /* */ } }, konum(q) { if (h.pan) koyP(h.pan, q); }, bitti: false }; if (!C || C.state === 'closed' || say > 40) return h;
  const oyna = b => { if (!b || h.bitti) return; const s = h.s = C.createBufferSource(); s.buffer = b; s.playbackRate.value = hiz * (1 + rast(-sap, sap)); const G = C.createGain(); G.gain.value = g; s.connect(G); let o = G; if (p) { const q = h.pan = panK(p); if (ref) q.refDistance = ref; G.connect(q); o = q; } o.connect(K.alcak); if (y > 0) { const w = C.createGain(); w.gain.value = y; o.connect(w); w.connect(yanki); } say++; s.onended = () => { say--; h.bitti = true; }; s.start(C.currentTime + gec); }; tam[ad] ? oyna(tam[ad]) : getir(ad).then(oyna); return h;
}
function dongu(b, hedef) { const s = C.createBufferSource(); s.buffer = b; s.loop = true; s.loopStart = .1; s.loopEnd = Math.max(.2, b.duration - .1); s.connect(hedef); s.start(0, .1); return s; }
export function surekli(ad, g, { p = null, hiz = 1, ref = 2, h = .15 } = {}) { // her karede cagrilabilir; g=0 durdurur
  if (!C) return; let d = don[ad]; if (!d) { if (g <= .001) return; d = don[ad] = { g: C.createGain(), son: 0 }; d.g.gain.value = 0; if (p) { d.pan = panK(p); d.pan.refDistance = ref; d.g.connect(d.pan); d.pan.connect(K.alcak); } else d.g.connect(K.alcak); getir(ad).then(b => { if (b && don[ad] === d) d.s = dongu(b, d.g); }); }
  if (d.v !== g) { d.v = g; d.g.gain.setTargetAtTime(g, C.currentTime, h); } if (d.s && d.hz !== hiz) { d.hz = hiz; d.s.playbackRate.setTargetAtTime(hiz, C.currentTime, .1); } if (p && d.pan) koyP(d.pan, p); if (g <= .001) { d.son ||= zaman.t; if (zaman.t - d.son > 1.5) { try { d.s?.stop(); } catch { /* */ } d.g.disconnect(); delete don[ad]; } } else d.son = 0;
}
export const surekliBitir = () => { for (const k in don) { try { don[k].s?.stop(); } catch { /* */ } don[k].g.disconnect(); delete don[k]; } };
let mz = null; export let muzikAd = '';
export function muzik(ad, g = 1, gecis = 1.6) { if (muzikAd === ad) { if (mz && C) mz.g.gain.setTargetAtTime(g, C.currentTime, .4); return; } muzikAd = ad; if (!C) return; const e = mz; if (e) { e.g.gain.setTargetAtTime(0, C.currentTime, gecis / 3); setTimeout(() => { try { e.s?.stop(); } catch { /* */ } e.g.disconnect(); }, gecis * 1500); } mz = null; if (!ad) return; const m = mz = { g: C.createGain() }; m.g.gain.value = 0; m.g.connect(K.kis); getir(ad).then(b => { if (!b || mz !== m) return; m.s = dongu(b, m.g); m.g.gain.setTargetAtTime(g, C.currentTime, gecis / 3); }); }
let ku = [], suan = null, taban = 1; export const kisik = g => { taban = g; if (C) K.kis.gain.setTargetAtTime(g, C.currentTime, .3); }, hazirla = ad => { if (C) getir(ad); }, sozSure = id => soz && sozY[id] ? sozY[id][2] : Math.max(1.6, t('r.' + id).length / 14);
export function konus(id, { p = null, hemen = false, v: g = 1 } = {}) { return new Promise(r => { if (hemen) { ku.forEach(k => k.r()); ku = []; suan?.kes(); } ku.push({ id, p, r, g }); siradaki(); }); }
export const sus = () => { ku.forEach(k => k.r()); ku = []; suan?.kes(); };
export const konusuyor = () => !!suan || ku.length > 0;
function siradaki() {
  if (suan || !ku.length) return; const k = ku.shift(), ka = 'r.' + k.id; if (!varMi(ka)) { k.r(); return; } const m_ = t(ka), y = soz && sozY[k.id], R = { k: FK[k.id] || (/^k\d/.test(k.id) ? 'K' : KIM[k.id[0]]), m: m_, s: y ? y[2] : Math.max(1.6, m_.length / (/[\u3040-\u9fff\uac00-\ud7af]/.test(m_) ? 6.5 : 14)) }; const bit = () => { if (suan !== k) return; suan = null; if (C) K.kis.gain.setTargetAtTime(taban, C.currentTime, .5); S.altyazi?.(null); S.konusan = null; k.r(); siradaki(); }; suan = k; k.kes = () => { try { k.s?.stop(); } catch { /* */ } bit(); }; S.konusan = R.k; S.altyazi?.(R.k, R.m, R.s); k.son = zaman.t + R.s + .25; k.bit = bit;
  if (C) { K.kis.gain.setTargetAtTime(Math.min(.38, taban), C.currentTime, .2); if (y) cozum(soz.slice(y[0], y[1])).then(b => { if (suan !== k) return; k.s = C.createBufferSource(); k.s.buffer = b; const q = C.createGain(); q.gain.value = k.g; k.s.connect(q); if (k.p) { const w = panK(k.p); w.refDistance = 5; q.connect(w); w.connect(K.konusma); } else q.connect(K.konusma); k.s.start(); k.son = zaman.t + R.s + .25; }).catch(() => { }); }
}
export const sesAdim = () => { if (suan && zaman.t >= suan.son) suan.bit(); };
export const bogul = (f = 20000) => { if (C) K.alcak.frequency.setTargetAtTime(Math.min(f, C.sampleRate * .49), C.currentTime, .15); };
export const yankiAyar = g => { if (C) K.yg.gain.setTargetAtTime(g, C.currentTime, .4); };
export const ani = () => C?.currentTime || 0;
export const uyut = u => { if (C) (u ? C.suspend() : C.resume())?.catch?.(() => { }); };
