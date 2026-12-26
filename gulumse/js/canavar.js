// Canavarlar: HARROWQUIN, BRINEMAW, SOLACE ve elleri, THE POISED, MADAME TALLOW, MIRTHLING. Model, tuy, canlandirma, davranis
import * as THREE from 'three';
import { GLTFLoader } from './vendor/GLTFLoader.js';
import { clone } from './vendor/SkeletonUtils.js';
import { V3, kis, kar, yak, yum, rast, sec, aciFark, ayar, kalite, zaman } from './cekirdek.js';
import { sahne, doku, yama, sondaUni, isikli, ortak } from './dunya.js';
import * as F from './fizik.js';
const gl = new GLTFLoader(), kalip = {}, tuyG = {}, R = Math.PI / 180;
// tuy: [boy (m), siklik, kabuk sayisi: Dusuk, Orta, Yuksek, Ultra]
const TUY = { harrowquin: [.034, 620, [0, 6, 14, 20]], mirthling: [.052, 250, [0, 5, 12, 16]], kol: [.0085, 300, [0, 6, 10, 14]], inky: [.026, 420, [0, 0, 9, 13]] };
const ek = () => kalite().k ? '_m' : '';
export async function modelYukle(adlar) {
  const s = ek(); await Promise.all(adlar.map(async a => { kalip[a] ??= gl.loadAsync(`model/${a}${s}.glb`); kalip[a] = await kalip[a]; for (const e of ['c', 'n', 'x']) doku(`model/${a}${s}_${e}.webp`, { srgb: e === 'c', tekrar: false });
    if (TUY[a]?.[2][ayar.kalite]) { doku(`model/${a}${s}_k.webp`, { srgb: false, tekrar: false }); const m = s ? kalip[a] : await gl.loadAsync(`model/${a}_m.glb`); m.scene.traverse(o => { if (o.isMesh) tuyG[a] = o.geometry; }); } }));
}
const v1 = V3(), v2 = V3(), v3 = V3(), q1 = new THREE.Quaternion();
export const DON = { a: false }; // yonetici: canavarlari dondur
export class Yaratik {
  constructor(ad, { olcek = 1, renk = null, hafif = false } = {}) {
    const s = ek(); this.ad = ad; this.g = clone(kalip[ad].scene); this.U = { ...sondaUni(), uX: { value: doku(`model/${ad}${s}_x.webp`, { srgb: false, tekrar: false }) }, uKan: { value: 0 }, uEm: { value: 1 }, uEmR: { value: new THREE.Color(1, 1, 1) } };
    const P = { map: doku(`model/${ad}${s}_c.webp`, { tekrar: false }), normalMap: doku(`model/${ad}${s}_n.webp`, { srgb: false, tekrar: false }), roughness: 1, color: renk ?? 0xffffff }; this.m = yama(new THREE.MeshStandardMaterial(P), 's', this.U); this.k = {}; this.b0 = {}; this.g.userData.mal = [this.m];
    this.g.traverse(o => { if (o.isBone) { this.k[o.name] = o; this.b0[o.name] = o.position.clone(); } if (o.isMesh) { o.material = this.m; o.frustumCulled = false; o.castShadow = true; o.receiveShadow = true; this.mesh = o; } });
    const T = TUY[ad], n = T ? Math.round(T[2][ayar.kalite] * (hafif ? .5 : 1)) : 0; if (n > 0 && tuyG[ad]) {
      const g = new THREE.InstancedBufferGeometry(), a = tuyG[ad]; g.index = a.index; g.attributes = a.attributes; g.instanceCount = n; const ms = kalite().msaa > 0; const m = this.tm = yama(new THREE.MeshStandardMaterial({ ...P, normalMap: null, roughness: .92, alphaToCoverage: ms }), 's', { ...this.U, uTk: { value: doku(`model/${ad}${s}_k.webp`, { srgb: false, tekrar: false }) }, uTn: { value: n }, uTb: { value: T[0] }, uTs: { value: T[1] }, uTe: { value: ms ? .06 : .5 } }, { tuy: true });
      const t = this.tuy = new THREE.SkinnedMesh(g, m); t.frustumCulled = false; t.receiveShadow = true; t.castShadow = false; t.renderOrder = 1; this.mesh.parent.add(t); t.position.copy(this.mesh.position); t.quaternion.copy(this.mesh.quaternion); t.scale.copy(this.mesh.scale); t.bind(this.mesh.skeleton, this.mesh.bindMatrix); this.g.userData.mal.push(m);
    }
    this.g.scale.setScalar(olcek); this.olcek = olcek; this.g.userData.U = this.U; this.g.name = 'y_' + ad; sahne.add(this.g); isikli.add(this.g); this.p = this.g.position; this.yon = 0; this.faz = rast(6); this.hz = 0; this.dondu = 0;
  }
  don(b, x = 0, y = 0, z = 0, h = 12, dt = 1) { const k = this.k[b]; if (!k) return; const f = 1 - Math.exp(-h * dt), r = k.rotation; r.x += (x * R - r.x) * f; r.y += (y * R - r.y) * f; r.z += (z * R - r.z) * f; }
  kay(b, x = 0, y = 0, z = 0, h = 12, dt = 1) { const k = this.k[b], o = this.b0[b], f = 1 - Math.exp(-h * dt); k.position.x += (o.x + x - k.position.x) * f; k.position.y += (o.y + y - k.position.y) * f; k.position.z += (o.z + z - k.position.z) * f; }
  dunyaP(b, v = V3()) { return this.k[b].getWorldPosition(v); }
  sil() { this.g.removeFromParent(); isikli.delete(this.g); this.m.dispose(); this.tm?.dispose(); this.yok = true; }
}
// ---- HARROWQUIN: yuzu dikisinden acilan, boynu korukluk soytari
let koG = null; const korukGeo = () => { if (koG) return koG; const P = [], n = 26; for (let i = 0; i <= n; i++) P.push(new THREE.Vector2(i % 2 ? .088 : .056, i / n)); koG = new THREE.LatheGeometry(P, 20); const c = [], y = koG.attributes.position; for (let i = 0; i < y.count; i++) { const a = Math.hypot(y.getX(i), y.getZ(i)) > .07; c.push(...(a ? [.55, .42, .26] : [.10, .008, .015])); } koG.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); return koG; };
export class Harrow extends Yaratik {
  constructor(evre = 1, o = {}) { super('harrowquin', o); this.poz = 'heykel'; this.bakY = 0; this.bakX = 0; this.evreKur(evre, true); this.durum = 'pasif'; this.sayac = 0; this.son = V3(); this.alanT = 0; this.adimF = 0; this.fark = 0; this.uz = 0; this.agiz = 0; this._a = 0; this.ko = new THREE.Mesh(korukGeo(), yama(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .55, side: 2 }), 'n', this.U)); this.ko.castShadow = true; this.ko.frustumCulled = false; this.ko.visible = false; this.g.add(this.ko); }
  koruk() { const y = this.ko; y.visible = this._b > .05; if (!y.visible) return; this.g.updateMatrixWorld(); this.g.worldToLocal(this.k.boyun.getWorldPosition(v1)); this.g.worldToLocal(this.k.kafa.getWorldPosition(v2)); v1.y -= .04; v2.y += .06; y.position.copy(v1); v3.copy(v2).sub(v1); const u = v3.length(); y.scale.set(1, u, 1); y.quaternion.setFromUnitVectors(v1.set(0, 1, 0), v3.divideScalar(u || 1)); }
  evreKur(e, hemen) { this.evre = e; this.hK = [0, .12, .55, 1][e]; this.hEm = [1, 1, 2.6, 4.6][e]; this.hP = [0, .35, 1, 1.4][e]; this.hB = [0, 0, .16, .52][e]; this.hKol = [1, 1, 1.1, 1.42][e]; if (hemen) { this.U.uKan.value = this.hK; this.U.uEm.value = this.hEm; this._p = this.hP; this._b = this.hB; this._kol = this.hKol; } this.U.uEmR.value.set(e > 1 ? 0xff5a30 : 0xffe0b0); }
  canlandir(dt, hedef) { // hedef: bakilacak nokta
    const h = this.hz, k = this.k, e = this.evre, t = zaman.t, kos = yum(2.2, 4, h), yr = yum(.05, .9, h); this.U.uKan.value = ayar.kan ? yak(this.U.uKan.value, this.hK, .6, dt) : 0; this.U.uEm.value = yak(this.U.uEm.value, this.dondu > 0 ? 0 : this.hEm, 1.5, dt); this._p = yak(this._p, this.hP, 1.2, dt); this._b = yak(this._b, this.hB + this.uz, 5, dt); this._kol = yak(this._kol, this.hKol, 1, dt);
    for (const s of ['L', 'R']) { k['pence' + s].scale.setScalar(Math.max(.001, this._p)); k['dirsek' + s].position.copy(this.b0['dirsek' + s]).multiplyScalar(this._kol); k['el' + s].position.copy(this.b0['el' + s]).multiplyScalar(this._kol); }
    k.boyun2.position.y = this.b0.boyun2.y + this._b * .5; k.kafa.position.y = this.b0.kafa.y + this._b * .5;
    this.faz += dt * (h > .05 ? 2.0 + h * 1.75 : 0); const f = this.faz, s = Math.sin(f), c = Math.cos(f), A = kar(25, 47, kos) * yr;
    let by = 0, bx = 0; if (hedef) { v1.copy(hedef).sub(this.p); by = kis(aciFark(this.yon, Math.atan2(v1.x, v1.z)) / R, -100, 100); this.dunyaP('kafa', v2); bx = kis(-Math.atan2(hedef.y - v2.y - .25, Math.hypot(v1.x, v1.z)) / R, -30, 45); } this.bakY = yak(this.bakY, by, 5, dt); this.bakX = yak(this.bakX, bx, 5, dt);
    const sar = this.dondu > 0 ? 1 : 0, seg = (e === 3 ? Math.sin(t * 13) * 4 * (Math.sin(t * 1.7) > .4 ? 1 : 0) : 0) + sar * Math.sin(t * 31) * 7, eg = kar(3 + e * 3, 22 + e * 6, kos) * yr;
    const belx = eg * .4, gx = eg * .6, kz = this.egik ?? 0;
    for (const [y, i] of [['L', 1], ['R', -1]]) {
      const ss = s * i, cc = c * i; this.don('kalca' + y, -ss * A - kos * 14 - (this.comel || 0) * 62, 0, 0, 16, dt); this.don('diz' + y, Math.max(0, cc) * A * 1.35 + 4 + kos * 16 + (this.comel || 0) * 112, 0, 0, 16, dt); this.don('ayak' + y, ss * A * .35 - Math.max(0, cc) * 10 - (this.comel || 0) * 46, 0, 0, 16, dt);
      let ox = ss * A * .8, oy = 0, oz = -(44 - kos * 6) * i, dy = -(18 + e * 10) * i, dz = 0;
      if (this.poz === 'salla') { if (y === 'R') { ox = -8; oz = 66; dz = -(62 + Math.sin(t * 5.5) * 26); dy = 0; } else { ox = 12; oz = -34; dz = -48; } }
      if (this.poz === 'selam') { ox = y === 'R' ? 24 : -10; oz = y === 'R' ? 8 : -60; dy = 0; }
      if (this.poz === 'heykel') { ox = 0; oz = -28 * i; dy = -20 * i; }
      if (kos > .3 || this.poz === 'uzan') { const w = Math.max(kos, this.poz === 'uzan' ? 1 : 0), dl = i > 0 ? s : -s; ox = kar(ox, -74 + dl * 24, w); oz = kar(oz, -38 * i, w); dy = kar(dy, (-26 + dl * 12) * i, w); }
      if (this.poz === 'say') { ox = -128; oz = -46 * i; dy = -80 * i; } if (this.poz === 'dik') { ox = -4; oz = -50 * i; dy = -10 * i; } if (this.poz === 'ara') { ox = -58 + Math.sin(t * 2.1 + i) * 12; oz = -30 * i; dy = -34 * i; }
      this.don('omuz' + y, ox + seg * i, oy, oz, 11, dt); this.don('dirsek' + y, 0, dy, dz, 11, dt); this.don('el' + y, Math.sin(t * 2 + i) * 4, 0, -8 * i, 8, dt); this.don('parmak' + y, 0, (this.poz === 'uzan' || kos > .3 ? 6 : -22) * i, 0, 8, dt); this.don('goz' + y, kis(this.bakX * .4, -14, 14), kis(this.bakY * .4, -16, 16), 0, 14, dt);
      const w = 1 + kos * 1.4, q = t * (1.7 + kos * 3) + i * 1.3; this.don('bz1' + y, -kos * 34 + Math.sin(q) * 5 * w, 0, Math.sin(q * .8) * 6 * i, 7, dt); this.don('bz2' + y, -kos * 20 + Math.sin(q - .8) * 9 * w, 0, Math.sin(q * .8 - .7) * 9 * i, 7, dt); this.don('bz3' + y, Math.sin(q - 1.6) * 13 * w, 0, Math.sin(q * .8 - 1.4) * 12 * i, 7, dt); this.don('bzel' + y, Math.sin(q * 1.7) * 26, 0, Math.sin(q * 1.3) * 18 * i, 9, dt);
    }
    this.kay('kok', 0, Math.abs(c) * .05 * yr - kos * .05 - (this.comel || 0) * .42 + (h < .05 ? Math.sin(t * 1.3) * .008 : 0), 0, 14, dt); this.don('bel', belx + (this.poz === 'selam' ? 34 : 0) + (this.comel || 0) * 14, s * 5 * yr, c * 3 * yr, 10, dt); this.don('gogus', gx + Math.sin(t * 1.3) * 1.2 + (this.poz === 'selam' ? 22 : 0) + sar * 20, -s * 7 * yr + this.bakY * .12, 0, 10, dt); const ky = this.bakY * .88 / 3, kx = (this.bakX - belx - gx) / 3 + sar * 10; this.don('boyun', kx, ky, kz * .3, 9, dt); this.don('boyun2', kx, ky, kz * .3 + seg, 9, dt); this.don('kafa', kx + seg, ky, kz * .5 + Math.sin(t * .7) * 3 + seg * 1.6, 9, dt);
    // yuz dikisinden ikiye ayrilir
    const ac = kis(Math.max(this.agiz, [0, 0, .10, .22][e] + kos * [0, .10, .34, .5][e]) + (e > 1 ? Math.max(0, Math.sin(t * 9)) * .05 : 0)); this._a = yak(this._a, ac, 13, dt); const a = this._a; this.don('kafaL', 0, a * 44, -a * 7, 30, dt); this.don('kafaR', 0, -a * 44, a * 7, 30, dt); this.don('dil', a * 16 - 6, Math.sin(t * 3) * 10 * a, 0, 8, dt); this.don('dil2', a * 26, Math.sin(t * 3 - 1) * 18 * a, 0, 8, dt);
    this.g.rotation.y = this.yon; const u = Math.floor(f / Math.PI); if (u !== this.adimF && h > .2) { this.adimF = u; this.adimSes?.(this); }
    this.koruk();
  }
  git(hx, hz, hiz, dt) { // yol alani ile ilerle
    this.alanT -= dt; const a = F.ag; if (!a) return 1e9; if (this.alanT <= 0 || !this.alan || Math.hypot(hx - this.ax, hz - this.az) > 3 || this.surum !== a.surum) { this.alan = a.alan(hx, hz); this.ax = hx; this.az = hz; this.alanT = .4; this.surum = a.surum; }
    const u = Math.hypot(hx - this.p.x, hz - this.p.z); let q = u < 5 && a.duz(this.p.x, this.p.z, hx, hz) ? { x: hx, z: hz } : a.yol(this.alan, this.p.x, this.p.z); if (!q) { this.hz = yak(this.hz, 0, 8, dt); return 1e9; }
    const w = Math.atan2(q.x - this.p.x, q.z - this.p.z), d = aciFark(this.yon, w); this.yon += kis(d, -6.5 * dt, 6.5 * dt); const y = hiz * (Math.abs(d) > 1.2 ? .25 : 1) * (u < .3 ? 0 : 1); this.hz = yak(this.hz, y, 5, dt); this.p.x += Math.sin(this.yon) * this.hz * dt; this.p.z += Math.cos(this.yon) * this.hz * dt; F.it(this.p, .4, 1.7); const k = a.bos(a.h(this.p.x, this.p.z)); return k >= 0 && this.alan[k] < 65535 ? this.alan[k] * .4 : 1e9;
  }
  isit(p, guc) { if (this.dondu > 0) return; if (this.durum === 'devriye' || this.durum === 'ara') { const u = Math.hypot(p.x - this.p.x, p.z - this.p.z); if (u < guc) { this.son.copy(p); this.durum = 'ara'; this.sayac = 7; this.duydu = 1; } } }
  sersemlet(s) { if (this.durum === 'pasif') return; this.dondu = s; this.agiz = 1; this.hz = 0; }
  // O: oyuncu, C: {devriye, irkil, yakala, kaybet, gul, yem(): Vector3|null, yokla(): saklanilan yeri biliyor mu}
  dusun(dt, O, C) {
    const u = Math.hypot(O.p.x - this.p.x, O.p.z - this.p.z), z = [.82, 1, 1.13][ayar.zorluk], goz = v3.copy(this.p).setY(2.1), hed = O.kam; let gor = false; const mas = O.maske && !O.maskeKirik;
    if (this.durum === 'pasif' || DON.a) { this.hz = yak(this.hz, 0, 8, dt); return; }
    if (this.dondu > 0) { this.dondu -= dt; this.hz = yak(this.hz, 0, 14, dt); this.poz = 'dik'; if (this.dondu <= 0) { this.agiz = 0; this.durum = 'ara'; this.sayac = 6; this.son.copy(this.p); } return; }
    this.bakT = (this.bakT || 0) - dt; if (this.bakT <= 0) { this.bakT = .12; const a = Math.abs(aciFark(this.yon + this.bakY * R * .6, Math.atan2(O.p.x - this.p.x, O.p.z - this.p.z))), mz = (O.fener ? 22 : 15) * (O.egil ? .62 : 1); this.goruyor = !O.gizli && u < (this.durum === 'kovala' ? 34 : mz) && (a < 1.05 || u < 2.2 || this.durum === 'kovala') && F.gorur(goz, hed, .4); } gor = this.goruyor && !O.gizli;
    const yem = C.yem?.(this); if (yem && this.durum !== 'fark' && !(this.durum === 'kovala' && gor && u < 6)) { this.poz = 'yur'; const k = this.git(yem.x, yem.z, 3 * z, dt); if (k < 1.3) { this.hz = 0; this.poz = 'ara'; } this.durum = 'ara'; this.sayac = Math.max(this.sayac, 2); this.son.copy(yem); return; }
    if (this.durum === 'devriye') {
      this.poz = 'yur'; if (!this.hd || this.sayac <= 0) { const L = C.devriye, y = L.filter(q => Math.hypot(q[0] - O.p.x, q[1] - O.p.z) < 22); this.hd = sec(y.length && Math.random() < .6 ? y : L); this.sayac = 32; } this.sayac -= dt; const k = this.git(this.hd[0], this.hd[1], (1.55 + this.evre * .2) * z, dt); if (k < 1) { this.bek = (this.bek || rast(1.2, 3.5)) - dt; this.hz = 0; if (this.bek <= 0) { this.bek = 0; this.hd = null; } } if (Math.random() < dt * .05) C.gul?.(this);
      if (gor && mas) { this.fark = 0; if (u < 4) this.hz *= .4; } else if (gor) { this.fark += dt * (u < 7 ? 3 : 1.3) * z; if (this.fark > .9) { this.durum = 'fark'; this.sayac = .8; this.fark = 0; C.irkil?.(this); } } else this.fark = Math.max(0, this.fark - dt * .5);
      if (mas && u < 1.15) { this.burun = (this.burun || 0) + dt; if (this.burun > 3.2) { this.burun = 0; O.maskeDusur?.(); } } else this.burun = 0;
    } else if (this.durum === 'fark') { this.hz = yak(this.hz, 0, 10, dt); this.yon += kis(aciFark(this.yon, Math.atan2(O.p.x - this.p.x, O.p.z - this.p.z)), -5 * dt, 5 * dt); this.agiz = yak(this.agiz, 1, 6, dt); this.poz = 'dik'; if ((this.sayac -= dt) <= 0) { this.durum = 'kovala'; this.son.copy(O.p); this.kayip = 0; } }
    else if (this.durum === 'kovala') {
      this.agiz = .8; this.poz = 'kos'; if (gor && !(mas && u > 5)) { this.son.copy(O.p); this.kayip = 0; } else { this.kayip += dt; if (this.kayip < 1.3 && !O.gizli) this.son.copy(O.p); } const hz = ([0, 4.05, 4.4, 4.8][this.evre] + kis((u - 9) * .16, 0, 1.7)) * z * (this.carp || 1); const k = this.git(this.son.x, this.son.z, hz, dt);
      if (this.kayip > (this.inat || 4.5) || (this.kayip > 1.5 && k < 1)) { this.durum = 'ara'; this.sayac = 8; this.agiz = 0; this.yok_ = false; C.kaybet?.(this); }
    } else if (this.durum === 'ara') {
      this.poz = 'yur'; this.agiz = yak(this.agiz, 0, 2, dt); this.sayac -= dt; const bil = O.gizli && C.yokla?.(this); // daha once saklandigin yeri hatirlar
      if (bil) { const k = this.git(O.p.x, O.p.z, 2.7 * z, dt); this.sayac = Math.max(this.sayac, 1); if (k < 1.9 || u < 1.9) { this.hz = 0; this.poz = 'ara'; this.agiz = yak(this.agiz, .5, 3, dt); this.yokT = (this.yokT || 0) + dt; if (!this.yok_) { this.yok_ = true; C.bildi?.(this); } if (this.yokT > 1.9) { this.yokT = 0; C.yakala?.(this); } } return; } this.yokT = 0;
      const k = this.git(this.son.x, this.son.z, 2.6 * z, dt); if (k < 1.2) { this.hz = 0; this.poz = 'ara'; this.yon += Math.sin(zaman.t * 1.4) * dt * 1.6; } if (gor && !mas) { this.durum = 'fark'; this.sayac = .35; C.irkil?.(this); } if (this.sayac <= 0) { this.durum = 'devriye'; this.hd = null; this.sayac = 0; }
    }
    const sakGor = O.gizli && O.gizliGordu && this.durum !== 'devriye'; if ((!O.gizli || sakGor) && u < 1.3 && (this.durum === 'kovala' || (this.durum !== 'fark' && !mas && gor)) && Math.abs(this.p.y - O.p.y) < 1.2) C.yakala?.(this);
  }
}
// ---- THE POISED: yuzu ayna, bakilinca donar
const MP = [{ oL: [0, 0, -40], oR: [0, 0, 40] }, { oL: [-80, 0, -34], oR: [-78, 0, 38], g: 10 }, { oL: [0, 0, 64], oR: [-20, 0, 34], g: 4, k: 22 }, { oL: [-110, 0, -26], oR: [10, 0, 44], g: 16, k: -18 }, { oL: [-60, 0, -50], oR: [-130, 0, 32], g: 24, k: 30 }, { oL: [20, 0, -40], oR: [-95, 0, 54], g: 8, k: -35 }];
export class Poised extends Yaratik {
  constructor(o) { super('poised', o); this.U.uEm.value = 1.4; this.pozNo = 0; this.canli = false; this.poz(Math.floor(rast(3))); this.alanT = rast(.4); this.isikli = false; }
  poz(n) { const q = MP[n], f = (b, a) => this.k[b].rotation.set(a[0] * R, a[1] * R, a[2] * R); this.pozNo = n; f('omuzL', q.oL); f('omuzR', q.oR); f('gogus', [q.g || 0, 0, 0]); f('dirsekL', [0, -(n * 17 % 60), 0]); f('dirsekR', [0, n * 23 % 70, 0]); f('boyun', [0, 0, (q.k || 0) * .4]); f('kafa', [-(q.g || 0), 0, (q.k || 0) * .6]); const s = n % 2 ? 1 : -1, a = n ? 14 : 0; f('kalcaL', [-a * s, 0, 0]); f('kalcaR', [a * s, 0, 0]); f('dizL', [s > 0 ? 6 : a, 0, 0]); f('dizR', [s < 0 ? 6 : a, 0, 0]); }
  dusun(dt, O, gorunur, C) {
    this.g.rotation.y = this.yon; if (!this.canli || DON.a) return; const u = Math.hypot(O.p.x - this.p.x, O.p.z - this.p.z), z = [.8, 1, 1.2][ayar.zorluk]; this.k.kafa.rotation.y = yak(this.k.kafa.rotation.y, kis(aciFark(this.yon, Math.atan2(O.p.x - this.p.x, O.p.z - this.p.z)), -1.2, 1.2), gorunur ? 0 : 8, dt); this.isikli = C.isikta?.(this) || false;
    if (gorunur || this.isikli || this.dondu > 0 || (O.maske && !O.maskeKirik) || O.gizli) { this.dondu = Math.max(0, this.dondu - dt); if (this.hareket) { this.hareket = false; if (gorunur && u < 6) C.dondu?.(this); } return; }
    if (!this.hareket) { this.hareket = true; this.poz(1 + Math.floor(rast(5))); } this.alanT -= dt; const a = F.ag; if (this.alanT <= 0 || !this.alan) { this.alan = C.alan; this.alanT = .3; } let q = u < 4 && a.duz(this.p.x, this.p.z, O.p.x, O.p.z) ? O.p : a.yol(this.alan, this.p.x, this.p.z); if (q) { const w = Math.atan2(q.x - this.p.x, q.z - this.p.z); this.yon += aciFark(this.yon, w) * (1 - Math.exp(-14 * dt)); const h = 2.3 * z * (u > 10 ? 1.4 : 1); this.p.x += Math.sin(w) * h * dt; this.p.z += Math.cos(w) * h * dt; F.it(this.p, .34, 1.7); this.tak = (this.tak || 0) - dt; if (this.tak <= 0) { this.tak = rast(.25, .5); C.tik?.(this); } }
    for (const o of C.hepsi) if (o !== this) { const dx = this.p.x - o.p.x, dz = this.p.z - o.p.z, d = Math.hypot(dx, dz); if (d < .7 && d > 0) { this.p.x += dx / d * (.7 - d) * .5; this.p.z += dz / d * (.7 - d) * .5; } } if (u < .95 && !O.gizli) C.yakala?.(this);
  }
}
// ---- MIRTHLING: kurmali tuylu top
export const KREN = [0xe0283a, 0xffc428, 0x2f8fe6, 0x58c23c];
export class Mirth extends Yaratik {
  constructor(renk, o = {}) { super('mirthling', { renk, ...o }); this.zip = 0; this.agz = 0; this.vy = 0; this.kac = 0; this.U.uEm.value = 1.2; this.kur = rast(6); }
  soyle() { this.zip = 1; this.agz = 1; }
  canlandir(dt, hedef = null) { const t = zaman.t; this.zip = yak(this.zip, 0, 4, dt); this.agz = yak(this.agz, 0, 3.2, dt); this.k.cene.rotation.x = (this.agz * 44 + (this.surekli ? 14 + Math.sin(t * 22 + this.faz) * 14 : 0)) * R; const y = this.hz > .1 ? 1 : 0; const e = Math.sin(this.zip * Math.PI) * .22 + (y ? Math.abs(Math.sin(t * 11 + this.faz)) * .11 : Math.abs(Math.sin(t * 2 + this.faz)) * .01); this.k.kok.position.y = this.b0.kok.y + e; this.kur += dt * (y * 9 + this.zip * 20 + (this.surekli ? 5 : .4)); this.k.anahtar.rotation.z = this.kur; for (const [s, i] of [['L', 1], ['R', -1]]) { this.k['bacak' + s].rotation.x = y * Math.sin(t * 22 + this.faz + (i > 0 ? 0 : Math.PI)) * .9; this.k['anten' + s].rotation.set(Math.sin(t * 5 + this.faz) * .12 - this.zip * .5, 0, Math.sin(t * 7 + i) * .16 * (1 + y)); }
    if (hedef) { v1.copy(hedef).sub(this.p); const w = kis(aciFark(this.yon, Math.atan2(v1.x, v1.z)), -.7, .7); this.k.goz.rotation.y = yak(this.k.goz.rotation.y, w, 8, dt); this.k.goz.rotation.x = yak(this.k.goz.rotation.x, kis(-Math.atan2(v1.y - .2, Math.hypot(v1.x, v1.z)), -.5, .4), 8, dt); } this.g.rotation.y = this.yon; this.g.rotation.z = Math.sin(t * 11 + this.faz) * .12 * (y ? 1 : .2); }
  suru(dt, O, C) { // karanlikta oyuncuya kosar, isiktan kacar
    if (DON.a) { this.hz = 0; return; }
    this.dondu = Math.max(0, this.dondu - dt); const dx = O.p.x - this.p.x, dz = O.p.z - this.p.z, u = Math.hypot(dx, dz), isik = O.fenerde(this.p, .15) && u < 7.5; if (isik || this.dondu > 0) this.kac = Math.min(1.6, this.kac + dt * 5); else this.kac = Math.max(0, this.kac - dt); const q = this.kac > .3 ? null : F.ag.duz(this.p.x, this.p.z, O.p.x, O.p.z) ? O.p : F.ag.yol(C.alan, this.p.x, this.p.z); let w = q ? Math.atan2(q.x - this.p.x, q.z - this.p.z) + Math.sin(zaman.t * 3 + this.faz) * .5 : Math.atan2(-dx, -dz) + Math.sin(this.faz * 7) * .7; this.yon += aciFark(this.yon, w) * (1 - Math.exp(-12 * dt)); const h = this.kac > .3 ? 5.4 : C.dur ? 0 : 2.6 * [.8, 1, 1.15][ayar.zorluk]; this.hz = yak(this.hz, h, 8, dt); this.p.x += Math.sin(this.yon) * this.hz * dt; this.p.z += Math.cos(this.yon) * this.hz * dt; F.it(this.p, .16, .4); for (const o of C.hepsi) if (o !== this) { const a = this.p.x - o.p.x, b = this.p.z - o.p.z, d = Math.hypot(a, b); if (d < .42 && d > 0) { this.p.x += a / d * (.42 - d); this.p.z += b / d * (.42 - d); } } this.isirT = (this.isirT || 0) - dt; if (u < .62 && this.isirT <= 0 && this.kac < .3 && !O.gizli) { this.isirT = 1.1; this.soyle(); C.isir(this); }
  }
}
// ---- BRINEMAW: icinde yolcu tasiyan balina
export class Brine extends Yaratik {
  constructor(o = {}) { super('brinemaw', o); this.g.userData.hepGor = true; this.U.uKan.value = ayar.kan ? .8 : 0; this.v = 0; this.agz = .1; this.kol = 0; this.roll = 0; this.pit = 0; this.dalga = 1; this.U.uEm.value = 2.4; this.fenK = 1; }
  canlandir(dt) {
    const t = zaman.t * this.dalga, a = Math.sin(t * 1.5); this.don('cene', this.agz * 40, 0, 0, 5, dt); this.don('dil', this.agz * -10 + Math.sin(t * 2) * 5, Math.sin(t * 1.3) * 7, 0, 5, dt); this.don('bas', a * 3 + (this.basX || 0), (this.basY || 0), 0, 4, dt); this.don('k1', Math.sin(t * 1.5 - .7) * 6, 0, 0, 6, dt); this.don('k2', Math.sin(t * 1.5 - 1.4) * 10, 0, 0, 6, dt); this.don('k3', Math.sin(t * 1.5 - 2.1) * 14, 0, 0, 6, dt); this.don('kuyruk', Math.sin(t * 1.5 - 2.8) * 20, 0, 0, 6, dt); this.don('fen1', Math.sin(t * 1.1) * 5 + (this.fenX || 0), Math.sin(t * .8) * 7 + (this.fenY || 0), 0, 4, dt); this.don('fen2', Math.sin(t * 1.1 - .7) * 8, 0, 0, 4, dt); this.don('fen3', Math.sin(t * 1.1 - 1.4) * 14, 0, Math.sin(t * .9) * 10, 4, dt);
    for (const [y, i] of [['L', 1], ['R', -1]]) { const k = this.kol, s = Math.sin(t * 1.5 + (this.kolFaz || 0) * i); this.don('omuz' + y, kar(s * 12, -20 + s * 24, k), kar(18, -58, k) * i, kar(-14 + s * 14, -8, k) * i, 6, dt); this.don('dirsek' + y, 0, kar(14, -34 + s * 26, k) * i, kar(-20, 10, k) * i, 6, dt); this.don('el' + y, kar(0, -20, k), 0, kar(-14, 24, k) * i, 6, dt); this.don('parmak' + y, kar(10, 34, k), 0, 0, 6, dt); } this.g.rotation.set(this.pit, this.yon, this.roll, 'YXZ'); this.U.uKan.value = ayar.kan ? .8 : 0;
  }
  yuz(P, hiz, dt, don = 1) { v1.set(P.x - this.p.x, P.y - this.p.y, P.z - this.p.z); const u = v1.length(), w = Math.atan2(v1.x, v1.z), d = aciFark(this.yon, w); this.yon += kis(d, -.55 * dt * hiz * .3 * don, .55 * dt * hiz * .3 * don); this.pit = yak(this.pit, kis(-Math.atan2(v1.y, Math.hypot(v1.x, v1.z)), -.5, .5), 1, dt); this.roll = yak(this.roll, kis(-d, -.5, .5), 1, dt); this.v = yak(this.v, hiz, .8, dt); this.p.x += Math.sin(this.yon) * Math.cos(this.pit) * this.v * dt; this.p.z += Math.cos(this.yon) * Math.cos(this.pit) * this.v * dt; this.p.y += -Math.sin(this.pit) * this.v * dt; return u; }
}
// ---- SOLACE: porselen yuz; acilinca icindeki goz gorunur
export class Solace extends Yaratik {
  constructor(o = {}) { super('solace', o); this.ac = 0; this.hAc = 0; this.kapak = 0; this.U.uEm.value = 2.2; this.U.uKan.value = 0; this.pitch = 0; this.kablolar = []; this.halT = 0; this.gR = new THREE.Color(1, 1, 1); }
  kabloKur(ust, n = 5) { const m = new THREE.MeshStandardMaterial({ color: 0x14141a, roughness: .45 }); yama(m, 'n', this.U); for (let i = 0; i < n; i++) { const g = new THREE.BufferGeometry(), S = 14, Y = 6; g.setAttribute('position', new THREE.BufferAttribute(new Float32Array((S + 1) * Y * 3), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array((S + 1) * Y * 3), 3)); const I = []; for (let s = 0; s < S; s++) for (let y = 0; y < Y; y++) { const a = s * Y + y, b = s * Y + (y + 1) % Y; I.push(a, b, a + Y, b, b + Y, a + Y); } g.setIndex(I); const k = new THREE.Mesh(g, m); k.frustumCulled = false; k.castShadow = true; sahne.add(k); this.kablolar.push({ k, i, S, Y, ust: V3(...ust).add(V3(rast(-1.4, 1.4) * this.olcek, 0, rast(-1.4, 1.4) * this.olcek)), r: rast(.035, .09) * this.olcek }); } }
  canlandir(dt, hedef) {
    const t = zaman.t; this.ac = yak(this.ac, this.hAc, 2.4, dt); const a = this.ac, s = 1 + .06 * Math.sin(t * 6) * a; this.halT += dt * (6 + a * 60); this.k.hale.rotation.z = this.halT * R; this.kay('hale', 0, 0, -.1 * a, 6, dt);
    for (const [y, i] of [['L', 1], ['R', -1]]) { this.don('alin' + y, -30 * a, 46 * a * i, 10 * a * i, 8, dt); this.kay('alin' + y, .34 * a * i * s, .22 * a, .06 * a, 8, dt); this.don('yanak' + y, 22 * a, 56 * a * i, 0, 8, dt); this.kay('yanak' + y, .36 * a * i * s, -.06 * a, .05 * a, 8, dt); this.don('kapak' + y, 0, 0, 0, 8, dt); const q = kis(Math.sin(t * .83 + 1) > .992 ? 1 : this.kapak); this.k['kapak' + y].scale.y = yak(this.k['kapak' + y].scale.y, kar(1, 2.2, q), 14, dt); }
    this.don('cene', 26 * a + (this.konusur ? Math.abs(Math.sin(t * 13)) * 12 : 0), 0, 0, 12, dt); this.kay('cene', 0, -.20 * a, .10 * a, 8, dt); this.k.goz.scale.setScalar(1 + a * .35 + Math.sin(t * 5) * .03);
    if (hedef) { v1.copy(hedef).sub(this.p); const w = Math.atan2(v1.x, v1.z), p = -Math.atan2(v1.y, Math.hypot(v1.x, v1.z)); this.yon += aciFark(this.yon, w) * (1 - Math.exp(-(this.donH || 2.5) * dt)); this.pitch = yak(this.pitch, p, this.donH || 2.5, dt); } this.g.rotation.set(this.pitch, this.yon, Math.sin(t * .6) * .10 + (this.yat || 0), 'YXZ'); this.U.uEmR.value.setRGB(1, 1 - a * .75, 1 - a * .85); this.U.uKan.value = ayar.kan ? a * .8 : 0;
    this.g.updateMatrixWorld(); for (const c of this.kablolar) { c.k.visible = this.g.visible && this.mesh.visible !== false; const b = v2.set(Math.sin(c.i * 2.1) * .5, .35 + Math.cos(c.i * 1.7) * .4, -.6).applyMatrix4(this.g.matrixWorld), P = c.k.geometry.attributes.position.array, N = c.k.geometry.attributes.normal.array; const p = v3; for (let j = 0; j <= c.S; j++) { const u = j / c.S, e = Math.sin(u * Math.PI); p.lerpVectors(c.ust, b, u); p.x += Math.sin(u * 7 + t * 1.3 + c.i * 2) * .34 * e; p.z += Math.cos(u * 6 + t * 1.1 + c.i * 3) * .34 * e; for (let y = 0; y < c.Y; y++) { const q = y / c.Y * 6.283, i = (j * c.Y + y) * 3, cx = Math.cos(q), cz = Math.sin(q); P[i] = p.x + cx * c.r; P[i + 1] = p.y; P[i + 2] = p.z + cz * c.r; N[i] = cx; N[i + 1] = 0; N[i + 2] = cz; } } c.k.geometry.attributes.position.needsUpdate = c.k.geometry.attributes.normal.needsUpdate = true; }
  }
  sil() { this.kablolar.forEach(c => c.k.removeFromParent()); super.sil(); }
}
// ---- Kukla ustasinin eli: parmak uclarindan ipler tavana gider
const EP = { acik: [[-8, -6, -4], 0], yumruk: [[62, 70, 40], 1], tut: [[34, 40, 26], .6], isaret: [[62, 70, 40], .8] };
export class UstaEl extends Yaratik {
  constructor(sag, o = {}) { super('ustael', o); this.g.scale.set(sag ? -this.olcek : this.olcek, this.olcek, this.olcek); this.sag = sag; this.poz = 'acik'; this.pit = 0; this.rol = 0; this.g.userData.hepGor = true; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(5 * 6), 3)); this.ip = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: 0xb01828, transparent: true, opacity: .75 })); this.ip.frustumCulled = false; sahne.add(this.ip); this.ipY = 18; }
  canlandir(dt) { const [e, b] = EP[this.poz], t = zaman.t; for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { const w = this.poz === 'isaret' && i === 1 ? 0 : 1; this.don(`p${i}${j}`, e[j] * w + Math.sin(t * 2.2 + i * .9 - j * .5) * 6, 0, 0, 10, dt); } this.don('p40', e[0] * .4 * b, 30 * b, 0, 10, dt); this.don('p41', e[1] * .4 * b, 24 * b, 0, 10, dt); this.g.rotation.set(this.pit, this.yon, this.rol + Math.sin(t * .9 + (this.sag ? 2 : 0)) * .06, 'YXZ'); this.g.updateMatrixWorld(); const P = this.ip.geometry.attributes.position; for (let i = 0; i < 5; i++) { this.dunyaP(i < 4 ? `p${i}2` : 'p41', v1); P.setXYZ(i * 2, v1.x, v1.y, v1.z); P.setXYZ(i * 2 + 1, v1.x * .7 + this.p.x * .3, this.ipY, v1.z * .7 + this.p.z * .3); } P.needsUpdate = true; this.ip.visible = this.g.visible; }
  sil() { this.ip.removeFromParent(); super.sil(); }
}
// ---- MADAME TALLOW: eriyen diva, sirtini doner ve yonetir
export class Tallow extends Yaratik {
  constructor(o = {}) { super('tallow', o); this.U.uEm.value = 2.4; this.U.uEmR.value.set(0xffb860); this.poz = 'yonet'; this.bakY = 0; this.agiz = 0; }
  canlandir(dt, hedef) {
    const t = zaman.t, p = this.poz; let by = 0, bx = 0; if (hedef) { v1.copy(hedef).sub(this.p); by = kis(aciFark(this.yon, Math.atan2(v1.x, v1.z)) / R, -80, 80); bx = kis(-Math.atan2(hedef.y - 1.95, Math.hypot(v1.x, v1.z)) / R, -20, 30); } this.bakY = yak(this.bakY, by, 6, dt); this.U.uEm.value = yak(this.U.uEm.value, p === 'yonet' ? 2.4 + Math.sin(t * 11) * .2 : 5, 3, dt);
    this.don('bel', p === 'uzan' ? 14 : 0, Math.sin(t * .8) * 5, Math.sin(t * 1.1) * 3, 6, dt); this.don('gogus', Math.sin(t * 1.6) * 2, this.bakY * .25, 0, 6, dt); this.don('boyun', bx * .4, this.bakY * .35, 0, 9, dt); this.don('kafa', bx * .5, this.bakY * .4, Math.sin(t * .9) * 4 + (p === 'yonet' ? 0 : 14), 9, dt); this.don('cene', Math.max(this.agiz * 38, p === 'yonet' ? 8 + Math.sin(t * 3) * 7 : 4), 0, 0, 10, dt); this.kay('cene', 0, -.03 * this.agiz, 0, 10, dt);
    for (const [y, i] of [['L', 1], ['R', -1]]) { let ox = 0, oz = -30 * i, dz = 0, dy = 0; if (p === 'yonet') { const w = Math.sin(t * 2.4 + (i > 0 ? 0 : .6)), q = Math.sin(t * 1.2); ox = -40 + w * 18; oz = (6 + q * 16) * i; dy = -(40 + w * 20) * i; } else if (p === 'uzan') { ox = -78 + Math.sin(t * 9 + i) * 6; oz = -30 * i; dy = -12 * i; } else if (p === 'dinle') { ox = i > 0 ? -20 : -96; oz = i > 0 ? -36 : 26; dy = i > 0 ? -20 : 100; } this.don('omuz' + y, ox, 0, oz, 7, dt); this.don('dirsek' + y, 0, dy, dz, 7, dt); this.don('el' + y, Math.sin(t * 2.4 + i) * 14, 0, 0, 7, dt); } this.g.rotation.y = this.yon;
  }
}
