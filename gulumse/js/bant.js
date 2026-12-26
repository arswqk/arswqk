// VHS kasetler: dunyadaki televizyonlar, film oynatici, bant goruntusu. Filmler film/k0-k8 (uretim/film.js), konusmalar secili dilde sesle ve altyaziyla ustune biner
import * as THREE from 'three';
import { V3, kis, yak, yum, rast, zaman, ayar, depo } from './cekirdek.js';
import { D, sahne, yama, sondaUni, sonda, odaBul } from './dunya.js';
import { kam, E } from './gorsel.js';
import { O } from './oyuncu.js';
import { H, M, et, ekle, kutu, bir, tut } from './hikaye.js';
import { t } from './dil.js'; import * as Ci from './cizer.js'; import * as S from './ses.js'; import * as A from './arayuz.js';
export const KASET = ['k0', 'k1', 'k2', 'k3', 'k4', 'k5', 'k6', 'k7', 'k8'];
const W = 640, HH = 480, PI = Math.PI;
// baslik: [anahtar, cekim, gecikme, sure, bicim, x, y, boy]
const BAS = { k0: [['0a', 0, .5, 5, 'patla', 512, 88, 64], ['0b', 2, 1.2, 6, 'alt', 320, 84, 40]], k1: [['1a', 0, 1, 5, 'neon', 320, 112, 54], ['1b', 3, 2.5, 6, 'alt', 320, 84, 40]], k2: [['2a', 0, .4, 5, 'el', 320, 108, 34]], k3: [['3a', 1, 0, 99, 'osd', 24, 44, 24]], k4: [['4a', 0, .6, 6, 'el', 320, 112, 42]], k5: [['5a', 0, .4, 5, 'el', 320, 108, 34]], k6: [['6a', 0, .6, 6, 'patla', 320, 78, 50]], k7: [['7a', 0, 0, 99, 'osd', 24, 44, 24]], k8: [['8a', 0, .4, 5, 'el', 320, 108, 34]] };
const SAAT = { k2: '14.05.1994 11:07:', k3: '03.11.1995 02:55:', k4: '31.10.1993 18:20:', k5: '09.01.1996 23:41:', k7: '31.10.1993 21:14:', k8: '22.05.1994 16:02:' }, SES = { k0: .75, k1: .7 };
let plan = null; const planAl = () => plan ??= fetch('film/film.json').then(r => r.json()).catch(() => { plan = null; return {}; });
const kum = (() => { let c; return () => { if (c) return c; c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'), d = x.createImageData(256, 256); for (let i = 0; i < d.data.length; i += 4) { const v = Math.random() * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return c; }; })();
export let sonFilm = null;
export class Film {
  constructor(k, bit) { sonFilm = this; this.k = k; this.bit = bit; this.c = document.createElement('canvas'); this.c.width = W; this.c.height = HH; this.x = this.c.getContext('2d'); this.t = -1.3; this.i = 0; this.kes = 0; this.hazir = false; this.son = performance.now(); this.ykl(); this.bekci = setInterval(() => { if (this.v && !this.v.paused && performance.now() - this.son > 400) this.v.pause(); }, 300); }
  async ykl() {
    const p = (await planAl())[this.k]; if (this.bitti) return; this.p = p; const v = this.v = document.createElement('video'); v.muted = v.playsInline = true; v.preload = 'auto'; const mp4 = v.canPlayType('video/mp4; codecs="avc1.42E01E"'); let L = mp4 ? ['mp4', 'webm'] : ['webm', 'mp4'];
    S.hazirla('f_' + this.k); for (const u of L) { try { const b = await fetch(`film/${this.k}.${u}`).then(r => { if (!r.ok) throw 0; return r.blob(); }); if (this.bitti) return; this.url = URL.createObjectURL(new Blob([b], { type: 'video/' + u })); await new Promise((r, h) => { v.onloadeddata = r; v.onerror = h; v.src = this.url; v.load(); setTimeout(h, 9000); }); break; } catch { URL.revokeObjectURL(this.url); this.url = null; } }
    this.hazir = true;
  }
  adim(dt) { // her karede; dt gercek saniye
    this.son = performance.now(); if (this.bitti) return; const v = this.v, p = this.p; if (!this.hazir) { this.t = Math.min(this.t + dt, -.05); this.ciz(); return; }
    if (this.t < 0) { this.t += dt; if (this.t >= 0) { this.t = 0; v?.play?.().catch(() => { }); this.ses = S.cal('f_' + this.k, { v: SES[this.k] ?? .8, y: 0, sap: 0 }); } this.ciz(); return; }
    if (v && this.url && v.paused && !v.ended) v.play().catch(() => { }); const vt = this.url && !v.ended && !v.paused ? v.currentTime : -1; this.t += dt; if (vt >= 0 && Math.abs(vt - this.t) > .25) { if (vt < this.t) this.t = Math.max(vt, this.t - dt * .8); else this.t = vt; }
    while (p && this.i < p.r.length && this.t >= p.r[this.i][1]) { const id = p.r[this.i++][0]; S.konus(id, { hemen: true }); this.soB = this.t + S.sozSure(id) + .3; } if (this.soB && this.t > this.soB) { this.soB = 0; S.sus(); } this.ciz(); if (this.t > (p?.s ?? 1) + 1.1) { this.dur(); this.bit?.(); }
  }
  ciz() {
    const { x, t: T, p, v } = this, ks = p?.c || [0]; let ci = 0; for (let i = 0; i < ks.length; i++) if (T >= ks[i]) ci = i; const u = T - ks[ci], bitis = p && T > p.s, N = kum(), nz = (a, op = 'source-over') => { x.globalAlpha = a; x.globalCompositeOperation = op; const ox = Math.random() * 256 | 0, oy = Math.random() * 256 | 0; for (let Y = -oy; Y < HH; Y += 256) for (let X = -ox * 2; X < W; X += 512) x.drawImage(N, X, Y, 512, 256); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; };
    x.setTransform(1, 0, 0, 1, 0, 0); if (T < 0 || bitis || !this.url) { x.fillStyle = '#0a1a5c'; x.fillRect(0, 0, W, HH); if (T > -.45 || bitis) nz(.85); this.osd(T < 0 ? '► PLAY' : '■ STOP', 24, 44); this.cizgi(); return; }
    x.drawImage(v, 0, 0, W, HH); const kr = u < .4 && ci > 0 ? 1 - u / .4 : 0; if (this.kes < zaman.t - 6 && Math.random() < .012) this.kes = zaman.t + .35; const bz = Math.max(kr, this.kes > zaman.t ? .45 : 0);
    if (bz > 0) for (let i = 0; i < 7; i++) { const Y = Math.random() * HH | 0, h = 8 + Math.random() * 40 | 0, d = (Math.random() - .5) * 90 * bz; x.drawImage(this.c, 0, Y, W, h, d, Y, W, h); }
    for (const [ad, c, g, s, b, X, Y, by] of BAS[this.k] || []) { const w = T - ks[c] - g; if (w < 0 || w > s) continue; const m = t('kv.' + ad), a = kis(Math.min(w * 4, (s - w) * 3)); x.save(); x.globalAlpha = a; if (b === 'osd') this.osd(m, X, Y, by); else if (b === 'patla') { x.translate(X, Y); x.rotate(Math.sin(T * 3) * .05 - .06); const z = 1 + Math.max(0, .3 - w) * 2; x.scale(z, z); for (const [q, r] of [[7, '#7a1020'], [0, '#fff6d8']]) Ci.yaz(x, m, q * .8, q + by * .35, by, r, X === 320 ? 560 : 230); } else if (b === 'neon') { for (const [q, r] of [[4, '#c2185b'], [2, '#3a1060'], [0, '#ffe9b0']]) Ci.yaz(x, m, X + q, Y + q, by, r, 590); Ci.yaz(x, 'MERROWMERE 1991', X, Y + 46, 26, '#ffe9b0', 560); } else if (b === 'alt') { x.fillStyle = '#c62a3acc'; x.fillRect(0, Y - by, W, by * 1.5); Ci.yaz(x, m, X, Y, by, '#fff6d8', 600); } else { for (const [q, r] of [[2, '#000'], [0, '#f4ecd8']]) Ci.yaz(x, m, X + q, Y + q, by, r, 590, 'el'); } x.restore(); }
    if (SAAT[this.k]) this.osd(SAAT[this.k] + String(Math.floor(12 + T) % 60).padStart(2, '0'), 24, HH - 24, 21); if (T < 3.5) this.osd('► PLAY', W - 150, 44);
    const bw = p.g?.[ci]; nz(bw ? .15 : .085, 'overlay'); if (bw) nz(.05, 'lighter'); if (kr > .4) nz(kr * .6);
    const by = (T * 37) % (HH * 2.2); if (by < HH) { x.globalAlpha = .10; x.fillStyle = '#fff'; x.fillRect(0, by, W, 14); x.globalAlpha = .22; x.drawImage(N, 0, 0, 256, 12, 0, by, W, 14); x.globalAlpha = 1; } x.globalAlpha = .55; x.drawImage(this.c, 0, HH - 12, W, 12, -18 + Math.random() * 14, HH - 12, W, 12); x.drawImage(N, 0, Math.random() * 240 | 0, 256, 6, 0, HH - 9, W, 9); x.globalAlpha = 1; this.cizgi();
  }
  osd(m, X, Y, b = 26) { const x = this.x; x.font = `700 ${b}px "Courier New",ui-monospace,monospace`; x.textAlign = 'left'; x.direction = 'ltr'; x.fillStyle = '#000a'; x.fillText(m, X + 2, Y + 2); x.fillStyle = '#e8f0e8'; x.fillText(m, X, Y); }
  cizgi() { const x = this.x; x.fillStyle = '#00000026'; for (let Y = 0; Y < HH; Y += 3) x.fillRect(0, Y, W, 1); }
  dur() { if (this.bitti) return; this.bitti = true; clearInterval(this.bekci); this.ses?.dur(); try { this.v?.pause(); this.v?.removeAttribute('src'); } catch { /* */ } if (this.url) URL.revokeObjectURL(this.url); S.sus(); }
}
// ---- dosyadan ya da yonetici menusunden izleme: ekranda tuplu televizyon
export function izle(k, kap) {
  const w = A.yap('div', 'tup'); let son = performance.now(), canli = true; const f = new Film(k, () => { if (canli) A.U.panoKapat?.(); }); w.append(f.c); const don = z => { if (!canli) return; const dt = Math.min(.1, (z - son) / 1000); son = z; f.adim(dt); requestAnimationFrame(don); }; requestAnimationFrame(don);
  gorundu(k); A.pano(t('ks.' + k), w, { kap: () => { canli = false; document.body.classList.remove('bantta'); f.dur(); S.kisik(1); kap?.(); }, tus: e => { if (['e', 'enter'].includes(e.key.toLowerCase()) && !e.repeat) { e.preventDefault(); e.stopImmediatePropagation(); A.U.panoKapat(); } } }); S.uyut(false); S.kisik(.12); document.body.classList.add('bantta');
}
const izl = new Set(depo.al('izlendi', [])), yeniK = new Set(), gorundu = k => { yeniK.delete(k); izl.add(k); depo.koy('izlendi', [...izl]); }; export const taze = k => yeniK.add(k);
// ---- dunyadaki televizyonlar
let govde = null, L = [];
function govdeKur() {
  if (govde) return govde; const P = [], ek = (g, r, x, y, z, rx = 0, rz = 0) => { g = g.toNonIndexed(); if (rx) g.rotateX(rx); if (rz) g.rotateZ(rz); g.translate(x, y, z); const c = new THREE.Color(r), n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) c.toArray(a, i * 3); g.setAttribute('color', new THREE.BufferAttribute(a, 3)); P.push(g); }, B = (...a) => new THREE.BoxGeometry(...a), Y = (r, h, n = 10) => new THREE.CylinderGeometry(r, r, h, n);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { ek(Y(.014, .74, 8), 0x55585c, sx * .35, .41, sz * .22); ek(new THREE.SphereGeometry(.03, 8, 6), 0x18181a, sx * .35, .03, sz * .22); } ek(B(.78, .03, .52), 0x4a3424, 0, .30, 0); ek(B(.78, .03, .52), 0x4a3424, 0, .78, 0); ek(B(.80, .012, .54), 0x7a7d80, 0, .763, 0); // araba
  ek(B(.72, .56, .30), 0x3a2a20, 0, 1.08, .06); ek(B(.56, .44, .20), 0x241a14, 0, 1.06, -.18); for (const [w, h, x, y] of [[.72, .055, 0, 1.335], [.72, .075, 0, .835], [.05, .56, -.335, 1.08], [.17, .56, .275, 1.08]]) ek(B(w, h, .045), 0x57402c, x, y, .22); ek(B(.115, .36, .012), 0x1c1816, .275, 1.10, .246); // kasa ve cerceve
  for (const [y, r] of [[1.24, .032], [1.15, .032]]) { ek(Y(r, .03, 16), 0xb8b0a0, .275, y, .262, PI / 2); ek(B(.006, .05, .008), 0x201c18, .275, y, .280, 0, .5); } for (let i = 0; i < 6; i++) ek(B(.085, .006, .006), 0x4a4540, .275, 1.05 - i * .018, .254); // dugmeler, hoparlor
  for (const s of [-1, 1]) ek(Y(.005, .46, 6), 0xb0b4b8, s * .12, 1.56, -.02, 0, -s * .55); ek(new THREE.SphereGeometry(.035, 12, 8), 0x1c1816, 0, 1.36, -.02); // anten
  ek(B(.50, .105, .34), 0x2a2c30, -.06, .37, .03); ek(B(.22, .030, .01), 0x060607, -.12, .385, .201); ek(B(.09, .026, .01), 0x0a1c12, .11, .39, .201); for (let i = 0; i < 4; i++) ek(B(.022, .012, .01), 0x8a8c90, .03 + i * .034, .342, .202); ek(B(.10, .035, .18), 0xd8cfb8, .33, .333, .02); ek(B(.10, .035, .18), 0x8a3030, .33, .37, .03); // video ve kasetler
  let n = 0; P.forEach(g => n += g.attributes.position.count); const g = govde = new THREE.BufferGeometry(); for (const [k, s] of [['position', 3], ['normal', 3], ['color', 3], ['uv', 2]]) { const a = new Float32Array(n * s); let o = 0; for (const q of P) { a.set(q.attributes[k].array, o); o += q.attributes[k].array.length; } g.setAttribute(k, new THREE.BufferAttribute(a, s)); } return g;
}
const EKR = [.545, .43, -.042, 1.088, .226]; let bosT = null, bosC = null;
export function tvler(R) { // R: bolumun odalari
  L = []; const icin = new Set(R); if (!bosC) { bosC = document.createElement('canvas'); bosC.width = 64; bosC.height = 48; bosT = new THREE.CanvasTexture(bosC); bosT.colorSpace = THREE.SRGBColorSpace; bosT.magFilter = THREE.NearestFilter; }
  (D.yer.tv || []).forEach(([oda, X, Z, a]) => {
    if (!icin.has(oda)) return; const U = sondaUni(), g = ekle(new THREE.Group()), m = new THREE.Mesh(govdeKur(), yama(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .55 }), 'n', U)), e = new THREE.Mesh(new THREE.PlaneGeometry(EKR[0], EKR[1]), new THREE.MeshBasicMaterial({ map: bosT, color: 0xb4b4b4 })), cam = new THREE.Mesh(new THREE.PlaneGeometry(EKR[0], EKR[1]), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: .035, blending: THREE.AdditiveBlending, depthWrite: false })); e.position.set(EKR[2], EKR[3], EKR[4]); cam.position.copy(e.position); cam.position.z += .012; g.add(m, e, cam); m.castShadow = true; g.position.set(X, 0, Z); g.rotation.y = a; g.updateMatrixWorld(); tut(() => { m.material.dispose(); e.material.dispose(); });
    const w = Math.abs(Math.sin(a)) > .7 ? [.27, .40] : [.40, .27]; kutu({ x0: X - w[0], x1: X + w[0], z0: Z - w[1], z1: Z + w[1], y0: 0, y1: 1.4 }); const p = e.getWorldPosition(V3()), q = { g, m, e, U, p, oda, n: L.length }; q.et = et({ p, ad: 'e.tvBos', r: .5, u: 2.4, f: () => tak(q) }); L.push(q);
  });
}
const yeni = () => H.kaset.filter(k => yeniK.has(k) || !izl.has(k)); let bosK = 0;
export function tvAdim(dt) {
  if (!L.length) return; const n = yeni().length, ad = n ? 'e.tvTak' : H.kaset.length ? 'e.tvAc' : 'e.tvBos'; for (const q of L) { q.et.ad = ad; const v = D.gor.has(q.oda) && q.g.position.distanceTo(kam.position) < 40; q.g.visible = v; if (v && (q.sn = (q.sn || 0) - 1) <= 0) { q.sn = 12; sonda(q.p, q.U, q.oda); } }
  if ((bosK -= dt) <= 0) { bosK = .1; const x = bosC.getContext('2d'), z = n ? 1 : .35; x.fillStyle = '#05070c'; x.fillRect(0, 0, 64, 48); x.globalAlpha = z * (.35 + Math.random() * .1); x.drawImage(kum(), Math.random() * 190 | 0, Math.random() * 200 | 0, 64, 48, 0, 0, 64, 48); x.globalAlpha = 1; bosT.needsUpdate = true; }
}
function tak(q) {
  if (M.kovala || M.boss) { S.cal('kilitli'); return; } const Y = yeni(); if (!H.kaset.length) { S.cal('kilitli', { p: q.p }); A.bildir(t('e.tvBos')); return; } if (Y.length) { oynat(Y[Y.length - 1], q); return; }
  const w = A.yap('div', 'kasetL'); w.append(...H.kaset.slice().sort().map(k => { const b = A.dug(t('ks.' + k), () => { A.U.panoKapat(); oynat(k, q); }), s = A.yap('small'); s.textContent = t('kt.' + k); b.append(s); return b; })); A.pano(t('e.tvAc'), w);
}
export function oynat(k, q) {
  if (M.bant) return; const d0 = O.dondur, p0 = kam.position.clone(), r0 = kam.quaternion.clone(), on = V3(0, 0, 1).applyQuaternion(q.g.quaternion), hed = q.p.clone().addScaledVector(on, .56), dn = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(hed, q.p, V3(0, 1, 0))); let c = 0, cik = false; O.dondur = true; document.body.classList.add('bantta'); S.kisik(.12); S.cal('takma', { p: q.p, v: 1 }); gorundu(k);
  const f = new Film(k, () => { if (!cik) A.U.panoKapat?.(); }), tx = new THREE.CanvasTexture(f.c); tx.colorSpace = THREE.SRGBColorSpace; tx.generateMipmaps = false; tx.minFilter = THREE.LinearFilter; q.e.material.map = tx; const fv = O.fovEk;
  const temizle = () => { document.body.classList.remove('bantta'); if (!M.bant) return; M.bant = null; f.dur(); q.e.material.map = bosT; tx.dispose(); O.sahneKam = null; O.fovEk = fv; S.kisik(1); O.dondur = d0; }; tut(temizle);
  M.bant = dt => { c = kis(c + (cik ? -dt / .5 : dt / .9)); f.adim(dt); tx.needsUpdate = true; if (cik && c <= 0) temizle(); };
  O.sahneKam = () => { const e = c * c * (3 - 2 * c); kam.position.lerpVectors(p0, hed, e); kam.quaternion.slerpQuaternions(r0, dn, e); O.fovEk = (FOV() - ayar.fov) * e; };
  A.pano('', [], { id: 'bant', kap: () => { cik = true; S.cal('takma', { p: q.p, v: .7 }); f.dur(); }, tus: e => { if (!e.repeat && ['e', ' ', 'enter'].includes(e.key.toLowerCase()) && c > .5) { e.preventDefault(); e.stopImmediatePropagation(); A.U.panoKapat(); } } });
}
A.$('bantCik').onclick = () => A.U.panoKapat?.();
// ekran hem yatay hem dik telefonda sigsin
function FOV() { const u = .56, h = 2 * Math.atan(EKR[1] * .57 / u), w = 2 * Math.atan(EKR[0] * .57 / u / kam.aspect); return Math.max(h, w) * 180 / PI; }
export const tvYak = () => L.map(q => ({ oda: q.oda, p: q.p.toArray(), g: q.g.position.toArray(), a: q.g.rotation.y }));
export const _oynatYakin = k => { const q = L.slice().sort((a, b) => a.p.distanceTo(O.kam) - b.p.distanceTo(O.kam))[0]; if (q) oynat(k, q); return !!q; };
