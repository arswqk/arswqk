// Canavar modelleri, canlandirma ve davranis
import * as THREE from 'three';
import { GLTFLoader } from './vendor/GLTFLoader.js';
import { clone } from './vendor/SkeletonUtils.js';
import { V3, kis, kar, yak, yum, rast, sec, aciFark, ayar, kalite, zaman } from './cekirdek.js';
import { sahne, doku, yama, sondaUni, isikli, D, odaBul } from './dunya.js';
import * as F from './fizik.js';
const gl = new GLTFLoader(), kalip = {}, R = Math.PI / 180;
export async function modelYukle(adlar) { const s = kalite().k ? '_m' : ''; await Promise.all(adlar.map(async a => { kalip[a] ??= gl.loadAsync(`model/${a}${s}.glb`); kalip[a] = await kalip[a]; for (const e of ['c', 'n', 'x']) doku(`model/${a}${s}_${e}.webp`, { srgb: e === 'c', tekrar: false }); })); }
const v1 = V3(), v2 = V3(), v3 = V3(), q1 = new THREE.Quaternion();
export class Yaratik {
  constructor(ad, { olcek = 1, renk = null, hafif = false } = {}) {
    const s = kalite().k || hafif ? '_m' : '', kl = kalip[ad].scene ? kalip[ad] : null; this.ad = ad; this.g = clone(kl.scene); const t = kalite().k ? '_m' : ''; this.U = { ...sondaUni(), uX: { value: doku(`model/${ad}${t}_x.webp`, { srgb: false, tekrar: false }) }, uKan: { value: 0 }, uEm: { value: 1 }, uEmR: { value: new THREE.Color(1, 1, 1) } };
    this.m = yama(new THREE.MeshStandardMaterial({ map: doku(`model/${ad}${t}_c.webp`, { tekrar: false }), normalMap: doku(`model/${ad}${t}_n.webp`, { srgb: false, tekrar: false }), roughness: 1, color: renk ?? 0xffffff }), 's', this.U); this.k = {}; this.b0 = {};
    this.g.traverse(o => { if (o.isBone) { this.k[o.name] = o; this.b0[o.name] = o.position.clone(); } if (o.isMesh) { o.material = this.m; o.frustumCulled = false; o.castShadow = true; o.receiveShadow = true; this.mesh = o; } });
    this.g.scale.setScalar(olcek); this.g.userData.U = this.U; this.g.userData.mal = [this.m]; this.g.name = 'y_' + ad; sahne.add(this.g); isikli.add(this.g); this.p = this.g.position; this.yon = 0; this.faz = rast(6); this.hz = 0;
  }
  don(b, x = 0, y = 0, z = 0, h = 12, dt = 1) { const k = this.k[b]; if (!k) return; const f = 1 - Math.exp(-h * dt), r = k.rotation; r.x += (x * R - r.x) * f; r.y += (y * R - r.y) * f; r.z += (z * R - r.z) * f; }
  kay(b, x = 0, y = 0, z = 0, h = 12, dt = 1) { const k = this.k[b], o = this.b0[b], f = 1 - Math.exp(-h * dt); k.position.x += (o.x + x - k.position.x) * f; k.position.y += (o.y + y - k.position.y) * f; k.position.z += (o.z + z - k.position.z) * f; }
  dunyaP(b, v = V3()) { return this.k[b].getWorldPosition(v); }
  sil() { this.g.removeFromParent(); isikli.delete(this.g); this.m.dispose(); this.yok = true; }
}
// ---- GIDIK
let yayG = null; const yayGeo = () => { if (yayG) return yayG; const y = new THREE.Curve(); y.getPoint = (t, o = new THREE.Vector3()) => { const a = t * Math.PI * 2 * 8; return o.set(Math.cos(a) * .062, t, Math.sin(a) * .062); }; yayG = [new THREE.TubeGeometry(y, 128, .013, 5), new THREE.CylinderGeometry(.036, .044, 1, 9, 1, true).translate(0, .5, 0)]; return yayG; };
export class Gidik extends Yaratik {
  constructor(evre = 1, o = {}) { super('gidik', o); this.poz = 'heykel'; this.bakY = 0; this.bakX = 0; this.evreKur(evre, true); this.durum = 'pasif'; this.sayac = 0; this.supheli = 0; this.son = V3(); this.alanT = 0; this.adimF = 0; this.fark = 0; this.uz = 0; this.agiz = 0; this.yay = new THREE.Group(); [[0xc8bca8, .38, .15], [0x7a1414, .35, 0]].forEach(([c, r, m], i) => { const q = new THREE.Mesh(yayGeo()[i], yama(new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m }), 'n', this.U)); q.castShadow = true; q.frustumCulled = false; this.yay.add(q); }); this.yay.visible = false; this.g.add(this.yay); }
  yayla() { const y = this.yay; y.visible = this._b > .04; if (!y.visible) return; this.g.updateMatrixWorld(); this.g.worldToLocal(this.k.boyun2.parent.getWorldPosition(v1)); this.g.worldToLocal(this.k.kafa.getWorldPosition(v2)); v2.y += .05; y.position.copy(v1); v3.copy(v2).sub(v1); const u = v3.length(); y.scale.set(1, u, 1); y.quaternion.setFromUnitVectors(v1.set(0, 1, 0), v3.divideScalar(u || 1)); }
  evreKur(e, hemen) { this.evre = e; this.hK = [0, .15, .55, 1][e]; this.hEm = [1, 1, 2.4, 4.2][e]; this.hP = [0, .001, 1, 1.35][e]; this.hB = [0, 0, .10, .46][e]; this.hKol = [1, 1, 1.12, 1.5][e]; if (hemen) { this.U.uKan.value = this.hK; this.U.uEm.value = this.hEm; this._p = this.hP; this._b = this.hB; this._kol = this.hKol; } this.U.uEmR.value.set(e > 1 ? 0xff5a30 : 0xffffff); }
  canlandir(dt, hedef) { // hedef: bakilacak nokta
    const h = this.hz, k = this.k, e = this.evre, t = zaman.t, kos = yum(2.2, 4, h), yr = yum(.05, .9, h); this.U.uKan.value = ayar.kan ? yak(this.U.uKan.value, this.hK, .6, dt) : 0; this.U.uEm.value = yak(this.U.uEm.value, this.hEm, 1, dt); this._p = yak(this._p, this.hP, 1.2, dt); this._b = yak(this._b, this.hB + this.uz, 5, dt); this._kol = yak(this._kol, this.hKol, 1, dt);
    for (const s of ['L', 'R']) { k['pence' + s].scale.setScalar(Math.max(.001, this._p)); k['dirsek' + s].position.copy(this.b0['dirsek' + s]).multiplyScalar(this._kol); k['el' + s].position.copy(this.b0['el' + s]).multiplyScalar(this._kol); }
    k.boyun2.position.y = this.b0.boyun2.y + this._b * .5; k.kafa.position.y = this.b0.kafa.y + this._b * .5;
    this.faz += dt * (h > .05 ? 2.2 + h * 1.9 : 0); const f = this.faz, s = Math.sin(f), c = Math.cos(f), A = kar(26, 48, kos) * yr;
    let by = 0, bx = 0; if (hedef) { v1.copy(hedef).sub(this.p); by = kis(aciFark(this.yon, Math.atan2(v1.x, v1.z)) / R, -95, 95); this.dunyaP('kafa', v2); bx = kis(-Math.atan2(hedef.y - v2.y - .25, Math.hypot(v1.x, v1.z)) / R, -30, 45); } this.bakY = yak(this.bakY, by, 5, dt); this.bakX = yak(this.bakX, bx, 5, dt);
    const seg = e === 3 ? Math.sin(t * 13) * 4 * (Math.sin(t * 1.7) > .4 ? 1 : 0) : 0, eg = kar(4 + e * 3, 24 + e * 5, kos) * yr;
    let om = { L: [0, 0, -46, 0], R: [0, 0, 46, 0] }, belx = eg * .4, gx = eg * .6, kz = this.egik ?? 0, ag = this.agiz;
    for (const [y, i] of [['L', 1], ['R', -1]]) {
      const ss = s * i, cc = c * i; this.don('kalca' + y, -ss * A - kos * 14, 0, 0, 16, dt); this.don('diz' + y, Math.max(0, cc) * A * 1.35 + 4 + kos * 16 + (this.comel || 0) * 70, 0, 0, 16, dt); this.don('ayak' + y, ss * A * .35 - Math.max(0, cc) * 10, 0, 0, 16, dt);
      let ox = ss * A * .8, oy = 0, oz = -(52 - kos * 6) * i, dy = -(18 + e * 10) * i, dz = 0;
      if (this.poz === 'salla' && y === 'R') { ox = -8; oz = 66 * i * -1 * -1; dy = 0; dz = (62 + Math.sin(t * 5.5) * 26) * i * -1; } // el sallama
      if (this.poz === 'heykel') { ox = 0; oz = -30 * i; dy = -20 * i; }
      if (kos > .3 || this.poz === 'uzan') { const w = Math.max(kos, this.poz === 'uzan' ? 1 : 0), dl = i > 0 ? s : -s; ox = kar(ox, -72 + dl * 22, w); oz = kar(oz, -44 * i, w); dy = kar(dy, (-26 + dl * 12) * i, w); }
      if (this.poz === 'say') { ox = -128; oz = -50 * i; dy = -78 * i; } if (this.poz === 'dik') { ox = -4; oz = -56 * i; dy = -10 * i; }
      om[y] = [ox, oy, oz, dy]; this.don('omuz' + y, ox + seg * i, oy, oz, 11, dt); this.don('dirsek' + y, 0, dy, dz, 11, dt); this.don('el' + y, Math.sin(t * 2 + i) * 4, 0, -8 * i, 8, dt); this.don('parmak' + y, 0, (this.poz === 'uzan' || kos > .3 ? 6 : -22) * i, 0, 8, dt); this.don('goz' + y, kis(this.bakX * .4, -14, 14), kis(this.bakY * .4, -16, 16), 0, 14, dt);
    }
    this.kay('kok', 0, Math.abs(c) * .05 * yr - kos * .06 - (this.comel || 0) * .32 + (h < .05 ? Math.sin(t * 1.3) * .008 : 0), 0, 14, dt); this.don('bel', belx, s * 5 * yr, c * 3 * yr, 10, dt); this.don('gogus', gx + Math.sin(t * 1.3) * 1.2, -s * 7 * yr + this.bakY * .12, 0, 10, dt); const ky = this.bakY * .88 / 3, kx = (this.bakX - belx - gx) / 3; this.don('boyun', kx, ky, kz * .3, 9, dt); this.don('boyun2', kx, ky, kz * .3 + seg, 9, dt); this.don('kafa', kx + seg, ky, kz * .5 + Math.sin(t * .7) * 3 + seg * 1.6, 9, dt);
    const ac = Math.max(ag, (e - 1) * .16 + kos * .34) + (e > 1 ? Math.max(0, Math.sin(t * 9)) * .04 : 0); this.don('cene', ac * 46, 0, 0, 14, dt); this.don('dil', ac * 14, Math.sin(t * 3) * 9 * ac, 0, 8, dt); this.don('sapka', 0, 0, Math.sin(t * 2.1 + s) * 3, 6, dt);
    this.g.rotation.y = this.yon; const u = Math.floor(f / Math.PI); if (u !== this.adimF && h > .2) { this.adimF = u; this.adimSes?.(this); }
    this.yayla();
  }
  git(hx, hz, hiz, dt) { // yol alani ile ilerle
    this.alanT -= dt; const a = F.ag; if (!a) return 1e9; if (this.alanT <= 0 || !this.alan || Math.hypot(hx - this.ax, hz - this.az) > 3 || this.surum !== a.surum) { this.alan = a.alan(hx, hz); this.ax = hx; this.az = hz; this.alanT = .35; this.surum = a.surum; }
    const u = Math.hypot(hx - this.p.x, hz - this.p.z); let q = u < 5 && a.duz(this.p.x, this.p.z, hx, hz) ? { x: hx, z: hz } : a.yol(this.alan, this.p.x, this.p.z); if (!q) { this.hz = yak(this.hz, 0, 8, dt); return 1e9; }
    const w = Math.atan2(q.x - this.p.x, q.z - this.p.z), d = aciFark(this.yon, w); this.yon += kis(d, -6.5 * dt, 6.5 * dt); const y = hiz * (Math.abs(d) > 1.2 ? .25 : 1) * (u < .3 ? 0 : 1); this.hz = yak(this.hz, y, 5, dt); this.p.x += Math.sin(this.yon) * this.hz * dt; this.p.z += Math.cos(this.yon) * this.hz * dt; F.it(this.p, .4, 1.7); const k = a.bos(a.h(this.p.x, this.p.z)); return k >= 0 && this.alan[k] < 65535 ? this.alan[k] * .4 : 1e9;
  }
  isit(p, guc) { if (this.durum === 'devriye' || this.durum === 'ara') { const u = Math.hypot(p.x - this.p.x, p.z - this.p.z); if (u < guc) { this.son.copy(p); this.durum = 'ara'; this.sayac = 7; this.duydu = 1; } } }
  // O: oyuncu, C: {devriye:[noktalar], irkil(), yakala(), kaybet()}
  dusun(dt, O, C) {
    const u = Math.hypot(O.p.x - this.p.x, O.p.z - this.p.z), z = [.82, 1, 1.13][ayar.zorluk], goz = v3.copy(this.p).setY(2.1), hed = O.kam; let gor = false; const mas = O.maske && !O.maskeKirik;
    if (this.durum === 'pasif') { this.hz = yak(this.hz, 0, 8, dt); return; }
    this.bakT = (this.bakT || 0) - dt; if (this.bakT <= 0) { this.bakT = .12; const a = Math.abs(aciFark(this.yon + this.bakY * R * .6, Math.atan2(O.p.x - this.p.x, O.p.z - this.p.z))), mz = (O.fener ? 19 : 13) * (O.egil ? .62 : 1); this.goruyor = !O.gizli && u < (this.durum === 'kovala' ? 30 : mz) && (a < 1.05 || u < 2.2 || this.durum === 'kovala') && F.gorur(goz, hed, .4); } gor = this.goruyor && !O.gizli;
    if (this.durum === 'devriye') {
      this.poz = 'yur'; if (!this.hd || this.sayac <= 0) { const L = C.devriye, y = L.filter(q => Math.hypot(q[0] - O.p.x, q[1] - O.p.z) < 17); this.hd = sec(y.length && Math.random() < .55 ? y : L); this.sayac = 26; } this.sayac -= dt; const k = this.git(this.hd[0], this.hd[1], (1.35 + this.evre * .15) * z, dt); if (k < 1) { this.bek = (this.bek || rast(1.5, 4)) - dt; this.hz = 0; if (this.bek <= 0) { this.bek = 0; this.hd = null; } } if (Math.random() < dt * .05) C.gul?.(this);
      if (gor && mas) { this.fark = 0; if (u < 4) this.hz *= .4; this.masS = (this.masS || 0) + dt; } else if (gor) { this.fark += dt * (u < 6 ? 3 : 1.3) * z; if (this.fark > .9) { this.durum = 'fark'; this.sayac = .75; this.fark = 0; C.irkil?.(this); } } else this.fark = Math.max(0, this.fark - dt * .5);
      if (mas && u < 1.15) { this.burun = (this.burun || 0) + dt; if (this.burun > 3.2) { this.burun = 0; O.maskeDusur?.(); } } else this.burun = 0;
    } else if (this.durum === 'fark') { this.hz = yak(this.hz, 0, 10, dt); this.yon += kis(aciFark(this.yon, Math.atan2(O.p.x - this.p.x, O.p.z - this.p.z)), -5 * dt, 5 * dt); this.agiz = yak(this.agiz, 1, 6, dt); this.poz = 'dik'; if ((this.sayac -= dt) <= 0) { this.durum = 'kovala'; this.son.copy(O.p); this.kayip = 0; } }
    else if (this.durum === 'kovala') {
      this.agiz = .8; this.poz = 'kos'; if (gor && !(mas && u > 5)) { this.son.copy(O.p); this.kayip = 0; } else { this.kayip += dt; if (this.kayip < 1.3 && !O.gizli) this.son.copy(O.p); } const hz = ([0, 4.05, 4.35, 4.75][this.evre] + kis((u - 9) * .16, 0, 1.6)) * z * (this.carp || 1); const k = this.git(this.son.x, this.son.z, hz, dt);
      if (this.kayip > (this.inat || 4.5) || (this.kayip > 1.5 && k < 1)) { this.durum = 'ara'; this.sayac = 8; this.agiz = 0; C.kaybet?.(this); }
    } else if (this.durum === 'ara') { this.poz = 'yur'; this.agiz = yak(this.agiz, 0, 2, dt); const k = this.git(this.son.x, this.son.z, 2.5 * z, dt); this.sayac -= dt; if (k < 1.2) { this.hz = 0; this.yon += Math.sin(zaman.t * 1.4) * dt * 1.6; } if (gor && !mas) { this.durum = 'fark'; this.sayac = .35; C.irkil?.(this); } if (this.sayac <= 0) { this.durum = 'devriye'; this.hd = null; this.sayac = 0; } }
    const sakGor = O.gizli && O.gizliGordu && this.durum !== 'devriye'; if ((!O.gizli || sakGor) && u < 1.25 && (this.durum === 'kovala' || (this.durum !== 'fark' && !mas && gor)) && Math.abs(this.p.y - O.p.y) < 1.2) C.yakala?.(this);
  }
}
// ---- MANKEN
const MP = [{ oL: [0, 0, -50], oR: [0, 0, 50] }, { oL: [-80, 0, -40], oR: [-78, 0, 44], g: 10 }, { oL: [0, 0, 60], oR: [-20, 0, 40], g: 4, k: 22 }, { oL: [-110, 0, -30], oR: [10, 0, 52], g: 16, k: -18 }, { oL: [-60, 0, -58], oR: [-130, 0, 36], g: 24, k: 30 }, { oL: [20, 0, -44], oR: [-95, 0, 60], g: 8, k: -35 }];
export class Manken extends Yaratik {
  constructor(o) { super('vitrin', o); this.U.uEm.value = 1.6; this.pozNo = 0; this.canli = false; this.poz(Math.floor(rast(3)), true); this.alanT = rast(.4); this.r = .36; }
  poz(n, h) { const q = MP[n], f = (b, a) => this.k[b].rotation.set(a[0] * R, a[1] * R, a[2] * R); this.pozNo = n; f('omuzL', q.oL); f('omuzR', q.oR); f('gogus', [q.g || 0, 0, 0]); f('dirsekL', [0, -(n * 17 % 60), 0]); f('dirsekR', [0, n * 23 % 70, 0]); f('boyun', [0, 0, (q.k || 0) * .4]); f('kafa', [-(q.g || 0), 0, (q.k || 0) * .6]); const s = n % 2 ? 1 : -1, a = n ? 14 : 0; f('kalcaL', [-a * s, 0, 0]); f('kalcaR', [a * s, 0, 0]); f('dizL', [s > 0 ? 6 : a, 0, 0]); f('dizR', [s < 0 ? 6 : a, 0, 0]); }
  dusun(dt, O, gorunur, C) {
    this.g.rotation.y = this.yon; if (!this.canli) return; const u = Math.hypot(O.p.x - this.p.x, O.p.z - this.p.z), z = [.8, 1, 1.2][ayar.zorluk]; this.k.kafa.rotation.y = yak(this.k.kafa.rotation.y, kis(aciFark(this.yon, Math.atan2(O.p.x - this.p.x, O.p.z - this.p.z)), -1.2, 1.2), gorunur ? 0 : 8, dt);
    if (gorunur || (O.maske && !O.maskeKirik)) { if (this.hareket) { this.hareket = false; if (gorunur && u < 6) C.dondu?.(this); } return; }
    if (!this.hareket) { this.hareket = true; this.poz(1 + Math.floor(rast(5))); } this.alanT -= dt; const a = F.ag; if (this.alanT <= 0 || !this.alan) { this.alan = C.alan; this.alanT = .3; } let q = u < 4 && a.duz(this.p.x, this.p.z, O.p.x, O.p.z) ? O.p : a.yol(this.alan, this.p.x, this.p.z); if (q) { const w = Math.atan2(q.x - this.p.x, q.z - this.p.z); this.yon += aciFark(this.yon, w) * (1 - Math.exp(-14 * dt)); const h = 2.35 * z * (u > 9 ? 1.4 : 1); this.p.x += Math.sin(w) * h * dt; this.p.z += Math.cos(w) * h * dt; F.it(this.p, .34, 1.7); this.tak = (this.tak || 0) - dt; if (this.tak <= 0) { this.tak = rast(.25, .5); C.tik?.(this); } }
    for (const o of C.hepsi) if (o !== this) { const dx = this.p.x - o.p.x, dz = this.p.z - o.p.z, d = Math.hypot(dx, dz); if (d < .7 && d > 0) { this.p.x += dx / d * (.7 - d) * .5; this.p.z += dz / d * (.7 - d) * .5; } } if (u < .95 && !O.gizli) C.yakala?.(this);
  }
}
// ---- KIKIR
export const KREN = [0xe8283c, 0xffc020, 0x28a8e0, 0x50c840];
export class Kikir extends Yaratik {
  constructor(renk, o = {}) { super('kikir', { renk, ...o }); this.zip = 0; this.agz = 0; this.y0 = 0; this.vy = 0; this.kac = 0; this.U.uEm.value = 1.2; }
  soyle() { this.zip = 1; this.agz = 1; }
  canlandir(dt) { this.zip = yak(this.zip, 0, 4, dt); this.agz = yak(this.agz, 0, 3.2, dt); this.k.cene.rotation.x = (this.agz * 38 + (this.surekli ? 12 + Math.sin(zaman.t * 22 + this.faz) * 12 : 0)) * R; const e = Math.sin(this.zip * Math.PI) * .22 + (this.hz > .1 ? Math.abs(Math.sin(zaman.t * 11 + this.faz)) * .13 : Math.abs(Math.sin(zaman.t * 2 + this.faz)) * .012); this.k.kok.position.y = this.b0.kok.y + e; this.g.rotation.y = this.yon; this.g.rotation.z = Math.sin(zaman.t * 11 + this.faz) * .12 * (this.hz > .1 ? 1 : .2); }
  suru(dt, O, C) { // karanlikta oyuncuya kosar, fenerden kacar
    const dx = O.p.x - this.p.x, dz = O.p.z - this.p.z, u = Math.hypot(dx, dz), isik = O.fenerde(this.p, .15) && u < 7.5; if (isik) this.kac = Math.min(1.6, this.kac + dt * 5); else this.kac = Math.max(0, this.kac - dt); const q = this.kac > .3 ? null : F.ag.duz(this.p.x, this.p.z, O.p.x, O.p.z) ? O.p : F.ag.yol(C.alan, this.p.x, this.p.z); let w = q ? Math.atan2(q.x - this.p.x, q.z - this.p.z) + Math.sin(zaman.t * 3 + this.faz) * .5 : Math.atan2(-dx, -dz) + Math.sin(this.faz * 7) * .7; this.yon += aciFark(this.yon, w) * (1 - Math.exp(-12 * dt)); const h = this.kac > .3 ? 5.4 : C.dur ? 0 : 2.6 * [.8, 1, 1.15][ayar.zorluk]; this.hz = yak(this.hz, h, 8, dt); this.p.x += Math.sin(this.yon) * this.hz * dt; this.p.z += Math.cos(this.yon) * this.hz * dt; F.it(this.p, .16, .4); for (const o of C.hepsi) if (o !== this) { const a = this.p.x - o.p.x, b = this.p.z - o.p.z, d = Math.hypot(a, b); if (d < .42 && d > 0) { this.p.x += a / d * (.42 - d); this.p.z += b / d * (.42 - d); } } this.isirT = (this.isirT || 0) - dt; if (u < .62 && this.isirT <= 0 && this.kac < .3) { this.isirT = 1.1; this.soyle(); C.isir(this); }
  }
}
// ---- BALINA
export class Balina extends Yaratik {
  constructor(o = {}) { super('balina', o); this.g.userData.hepGor = true; this.U.uKan.value = ayar.kan ? .85 : 0; this.v = 0; this.agz = .1; this.kol = 0; this.roll = 0; this.pit = 0; this.dalga = 1; }
  canlandir(dt) {
    const t = zaman.t * this.dalga, a = Math.sin(t * 1.5); this.don('cene', this.agz * 40, 0, 0, 5, dt); this.don('bas', a * 3 + (this.basX || 0), (this.basY || 0), 0, 4, dt); this.don('k1', Math.sin(t * 1.5 - .7) * 6, 0, 0, 6, dt); this.don('k2', Math.sin(t * 1.5 - 1.4) * 10, 0, 0, 6, dt); this.don('k3', Math.sin(t * 1.5 - 2.1) * 14, 0, 0, 6, dt); this.don('kuyruk', Math.sin(t * 1.5 - 2.8) * 20, 0, 0, 6, dt); for (const [y, i] of [['L', 1], ['R', -1]]) { const k = this.kol, s = Math.sin(t * 1.5 + (this.kolFaz || 0) * i); this.don('omuz' + y, kar(s * 12, -20 + s * 24, k), kar(18, -58, k) * i, kar(-14 + s * 14, -8, k) * i, 6, dt); this.don('dirsek' + y, 0, kar(14, -34 + s * 26, k) * i, kar(-20, 10, k) * i, 6, dt); this.don('el' + y, kar(0, -20, k), 0, kar(-14, 24, k) * i, 6, dt); this.don('parmak' + y, kar(10, 34, k), 0, 0, 6, dt); } this.g.rotation.set(this.pit, this.yon, this.roll, 'YXZ'); this.U.uKan.value = ayar.kan ? .85 : 0;
  }
  yuz(P, hiz, dt) { v1.set(P.x - this.p.x, P.y - this.p.y, P.z - this.p.z); const u = v1.length(), w = Math.atan2(v1.x, v1.z), d = aciFark(this.yon, w); this.yon += kis(d, -.55 * dt * hiz * .3, .55 * dt * hiz * .3); this.pit = yak(this.pit, kis(-Math.atan2(v1.y, Math.hypot(v1.x, v1.z)), -.5, .5), 1, dt); this.roll = yak(this.roll, kis(-d, -.5, .5), 1, dt); this.v = yak(this.v, hiz, .8, dt); this.p.x += Math.sin(this.yon) * Math.cos(this.pit) * this.v * dt; this.p.z += Math.cos(this.yon) * Math.cos(this.pit) * this.v * dt; this.p.y += -Math.sin(this.pit) * this.v * dt; return u; }
}
// ---- TEBESSUM
export class Tebessum extends Yaratik {
  constructor(o = {}) { super('tebessum', o); this.ac = 0; this.hAc = 0; this.U.uEm.value = 2.4; this.U.uKan.value = 0; this.bag = null; this.pitch = 0; this.kablolar = []; }
  kabloKur(ust, n = 5) { const m = new THREE.MeshStandardMaterial({ color: 0x14141a, roughness: .45 }); yama(m, 'n', this.U); for (let i = 0; i < n; i++) { const g = new THREE.BufferGeometry(), S = 14, Y = 6; g.setAttribute('position', new THREE.BufferAttribute(new Float32Array((S + 1) * Y * 3), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array((S + 1) * Y * 3), 3)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array((S + 1) * Y * 2), 2)); const I = []; for (let s = 0; s < S; s++) for (let y = 0; y < Y; y++) { const a = s * Y + y, b = s * Y + (y + 1) % Y; I.push(a, b, a + Y, b, b + Y, a + Y); } g.setIndex(I); const k = new THREE.Mesh(g, m); k.frustumCulled = false; k.castShadow = true; sahne.add(k); this.kablolar.push({ k, i, S, Y, ust: V3(...ust).add(V3(rast(-1.4, 1.4), 0, rast(-1.4, 1.4))), r: rast(.035, .09) }); } }
  canlandir(dt, hedef) {
    const t = zaman.t; this.ac = yak(this.ac, this.hAc, 2.4, dt); const a = this.ac, s = 1 + .06 * Math.sin(t * 6) * a; this.don('ust', -58 * a, 0, 0, 8, dt); this.kay('ust', 0, .22 * a * s, .1 * a, 8, dt); for (const [y, i] of [['sol', 1], ['sag', -1]]) { this.don(y + 'ust', -14 * a, 52 * a * i, 0, 8, dt); this.kay(y + 'ust', .30 * a * i * s, .08 * a, .12 * a, 8, dt); this.don(y + 'alt', 30 * a, 44 * a * i, 0, 8, dt); this.kay(y + 'alt', .22 * a * i * s, -.24 * a * s, .12 * a, 8, dt); } this.k.goz.scale.setScalar(1 + a * .25 + Math.sin(t * 5) * .03);
    if (hedef) { v1.copy(hedef).sub(this.p); const w = Math.atan2(v1.x, v1.z), p = -Math.atan2(v1.y, Math.hypot(v1.x, v1.z)); this.yon += aciFark(this.yon, w) * (1 - Math.exp(-(this.donH || 2.5) * dt)); this.pitch = yak(this.pitch, p, this.donH || 2.5, dt); } this.g.rotation.set(this.pitch, this.yon, Math.sin(t * .6) * .10 + (this.yat || 0), 'YXZ'); this.U.uEmR.value.setRGB(1, 1 - a * .75, 1 - a * .85); this.U.uKan.value = ayar.kan ? a * .8 : 0;
    this.g.updateMatrixWorld(); for (const c of this.kablolar) { c.k.visible = this.g.visible; const b = v2.set(Math.sin(c.i * 2.1) * .28, .25 + Math.cos(c.i * 1.7) * .25, -.38).applyMatrix4(this.g.matrixWorld), P = c.k.geometry.attributes.position.array, N = c.k.geometry.attributes.normal.array; const p = v3; for (let j = 0; j <= c.S; j++) { const u = j / c.S, e = Math.sin(u * Math.PI); p.lerpVectors(c.ust, b, u); p.x += Math.sin(u * 7 + t * 1.3 + c.i * 2) * .34 * e; p.z += Math.cos(u * 6 + t * 1.1 + c.i * 3) * .34 * e; for (let y = 0; y < c.Y; y++) { const q = y / c.Y * 6.283, i = (j * c.Y + y) * 3, cx = Math.cos(q), cz = Math.sin(q); P[i] = p.x + cx * c.r; P[i + 1] = p.y; P[i + 2] = p.z + cz * c.r; N[i] = cx; N[i + 1] = 0; N[i + 2] = cz; } } c.k.geometry.attributes.position.needsUpdate = c.k.geometry.attributes.normal.needsUpdate = true; }
  }
  sil() { this.kablolar.forEach(c => c.k.removeFromParent()); super.sil(); }
}
