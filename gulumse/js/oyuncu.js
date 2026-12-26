// Oyuncu: yurume, saklanma, fener, maske, Ahtapot Kol, etkilesim
import * as THREE from 'three';
import { V3, kis, kar, yak, yum, rast, ayar, zaman, titre, kalite, sonra } from './cekirdek.js';
import { G, al, at, dik } from './girdi.js';
import { D, sahne, nesneSil, ortak } from './dunya.js';
import { kam, E } from './gorsel.js';
import { Yaratik } from './canavar.js';
import * as F from './fizik.js';
import * as S from './ses.js';
export const O = { p: V3(1.6, 0, 48.9), kam: V3(), v: V3(), yaw: 0, pitch: 0, boy: 1.62, egil: false, kos: false, guc: 1, can: 100, canT: 0, fener: false, fenerVar: false, kolVar: false, maskeVar: false, maske: false, maskeS: 1, maskeKirik: false, dondur: false, gizli: false, gizliGordu: false, kabin: null, elde: null, ses: 0, yol: 0, hareket: 0, taban: 0, bakis: V3(0, 0, -1), carpan: 1 };
export const etkiler = new Set(); export let secili = null;
export const etk = (o) => { o.p = Array.isArray(o.p) ? V3(...o.p) : o.p; o.r ??= .35; o.u ??= 2.3; etkiler.add(o); return o; };
let isik, hedefI, kol, ton = 0, sal = 0, tk = 0, kay = V3(), fy = V3(0, 0, -1); const v = V3(), w = V3(), sag = V3(), yuk = V3();
export const kolD = { d: 'bos', t: 0, uc: V3(), hedef: V3(), etk: null, geri: 0, n: V3() };
export function oyuncuKur() {
  isik = new THREE.SpotLight(0xffe9c8, 0, 36, .56, .72, 1.5); hedefI = new THREE.Object3D(); sahne.add(isik, hedefI); isik.target = hedefI; golgeAyar(); isik.shadow.camera.near = .25; isik.shadow.camera.far = 26; isik.shadow.bias = -.0012; isik.shadow.normalBias = .02; O.isik = isik;
  kol = new Yaratik('kol'); kol.g.userData.hepGor = true; kol.g.visible = false; kol.mesh.castShadow = false; kol.mesh.receiveShadow = false; kol.mesh.renderOrder = 3; O.kol = kol;
}
export function golgeAyar() { const g = ayar.golge; isik.castShadow = g > 0; const b = [512, 512, 1024, 2048][g]; if (isik.shadow.mapSize.x !== b) { isik.shadow.mapSize.set(b, b); isik.shadow.map?.dispose(); isik.shadow.map = null; } }
export function yerlestir(x, z, yaw = 0, pitch = 0) { O.p.set(x, 0, z); O.yaw = yaw; O.pitch = pitch; O.v.set(0, 0, 0); O.kabin = null; O.gizli = false; O.boy = 1.62; dik(); }
const METAL = new Set(['tunel', 'bakim', 'pano', 'besik', 'depo']), HALI = new Set(['tiyatro', 'atari', 'poised']);
const zeminTur = () => { const o = D.suan; if (O.islak) return 'adim_su'; if (METAL.has(o)) return 'adim_metal'; if (HALI.has(o) || havuzda()) return 'adim_yumus'; if (o === 'izleme' || o === 'akvaryum') return Math.random() < .3 ? 'adim_su' : 'adim_karo'; return 'adim_karo'; };
export function hasar(m, kim) { if (O.olu || O.dondur) return; O.can -= m * [.65, 1, 1.35][ayar.zorluk]; O.canT = 5; E.hasar = Math.min(1, E.hasar + .35 + m / 80); E.sars = Math.max(E.sars, .8); titre(120); if (O.can <= 0) { O.can = 0; O.oldur?.(kim); } }
const alan = tip => { const p = O.p; let i = 0; for (const k of D.kart) if (k[0] === tip) { i++; if (p.x > k[1] && p.x < k[3] && p.z > k[2] && p.z < k[4]) return i; } return 0; };
export const havuzda = () => alan('havuz'), masada = () => alan('masaalti');
O.fenerde = (p, pay = 0) => { if (!O.fener) return false; const dx = p.x - O.kam.x, dy = (p.y || 0) + .2 - O.kam.y, dz = p.z - O.kam.z, u = Math.hypot(dx, dy, dz) || 1; return (dx * fy.x + dy * fy.y + dz * fy.z) / u > Math.cos(.50 + pay); };
O.gorur = (p, r = .5) => { const dx = p.x - O.kam.x, dy = p.y - O.kam.y, dz = p.z - O.kam.z, u = Math.hypot(dx, dy, dz) || 1; if ((dx * O.bakis.x + dy * O.bakis.y + dz * O.bakis.z) / u < Math.cos(Math.atan(Math.tan(kam.fov * Math.PI / 360) * Math.max(1, kam.aspect)) * 1.02 + r / u)) return false; return F.gorur(O.kam, p, .5); };
O.maskeDusur = () => { if (!O.maske) return; O.maske = false; O.maskeKirik = true; S.cal('maske_cikar'); E.sars = .5; sonra(6, () => { O.maskeKirik = false; }); };
export function oyuncuAdim(dt) {
  const kontrol = !O.dondur && !O.olu; if (kontrol) { O.yaw += G.bx; O.pitch = kis(O.pitch + G.by * (ayar.tersY ? -1 : 1), -1.45, 1.45); } G.bx = G.by = 0;
  let ix = 0, iy = 0; if (kontrol && !O.kabin) { ix = G.x; iy = G.y; } O.egil = kontrol ? G.egil : O.egil; const masa = masada(), havuz = havuzda(); if (O.boy < 1 && !O.egil && masa) O.egil = true; O.taban = yak(O.taban, havuz ? .22 : 0, 8, dt);
  const git = Math.hypot(ix, iy), kosI = G.kos && iy < -.2 && git > .5 && !O.egil && O.guc > 0 && !O.yorgun; O.kos = kosI && kontrol; if (O.kos) { O.guc -= O.adrenalin ? 0 : dt / 8.5; if (O.guc <= 0) { O.guc = 0; O.yorgun = true; } } else { O.guc = Math.min(1, O.guc + dt / (git > .1 ? 9 : 5.5)); if (O.guc > .35) O.yorgun = false; }
  const hiz = (O.egil ? 1.35 : O.kos ? 5.2 : 2.9) * O.carpan * (havuz ? .6 : 1) * (O.maske ? .88 : 1) * (O.hizK || 1); const s = Math.sin(O.yaw), c = Math.cos(O.yaw); w.set((ix * c + iy * s) * hiz, 0, (-ix * s + iy * c) * hiz); const iv = 1 - Math.exp(-(git ? 11 : 14) * dt); O.v.x += (w.x - O.v.x) * iv; O.v.z += (w.z - O.v.z) * iv; O.p.x += O.v.x * dt; O.p.z += O.v.z * dt; if (O.itme) { O.p.x += O.itme.x * dt; O.p.z += O.itme.z * dt; O.itme.multiplyScalar(Math.exp(-6 * dt)); if (O.itme.length() < .1) O.itme = null; } if (O.gecir) O.boyEk = kis((O.boyEk || 0) - iy * Math.sin(O.pitch) * hiz * dt, -1.4, 40); else if (!O.kabin) F.it(O.p, .28, O.boy < 1 || O.egil ? .66 : 1.7);
  const h = Math.hypot(O.v.x, O.v.z); O.hareket = h; O.boy = yak(O.boy, O.egil ? .60 : 1.62, 9, dt); O.yol += h * dt; O.ses = O.kabin ? 0 : h < .3 ? 0 : O.kos ? 11 : O.egil ? .8 : 4.2; const adim = O.kos ? 1.75 : O.egil ? .95 : 1.35; if (O.yol - tk > adim) { tk = O.yol; const z = zeminTur(); S.cal(z + Math.floor(rast(z === 'adim_karo' ? 4 : 3)), { v: O.egil ? .12 : O.kos ? .75 : .42, y: .5 }); O.adimAt?.(); }
  O.gizli = !!O.hayalet || !!O.kabin || (O.boy < 1 && !!(masa || havuz)); O.gizliYer = O.kabin ? O.kabin.id : O.gizli ? (masa ? 'masa' + masa : 'havuz') : null; if (!O.gizli) O.gizliGordu = false; if (O.canT > 0) O.canT -= dt; else if (!O.regenYok) O.can = Math.min(100, O.can + dt * 9);
  const f = O.yol * Math.PI / adim, a = kis(h / 4, 0, 1.2) * ayar.sarsinti / 100; sal = yak(sal, a, 8, dt); O.kam.set(O.p.x + Math.cos(f) * .018 * sal * c, O.p.y + O.taban + O.boy + (O.boyEk || 0) - Math.abs(Math.sin(f)) * .042 * sal + Math.sin(zaman.t * 1.4) * .004, O.p.z - Math.cos(f) * .018 * sal * s); if (O.kabin) { { const q = O.kabin; O.kam.set(q.x + (q.cx - q.x) * .72, 1.42 + Math.sin(zaman.t * 1.7) * .008, q.z + (q.cz - q.z) * .72); } } if (O.sahneKam) { O.sahneKam(dt); } else { kam.position.copy(O.kam); kam.rotation.set(O.pitch, O.yaw, Math.cos(f) * .0035 * sal - ix * .006); }
  kam.updateMatrixWorld(); kam.getWorldDirection(O.bakis); E.fov = yak(E.fov ?? ayar.fov, ayar.fov + (O.kos && h > 3.5 ? 6 : 0) + (O.maske ? -8 : 0) + (O.fovEk || 0), 7, dt);
  // maske
  if (O.maske) { O.maskeS = Math.max(0, O.maskeS - dt / 22); if (O.maskeS <= 0) O.maskeDusur(); } else O.maskeS = Math.min(1, O.maskeS + dt / 14); E.maske = yak(E.maske, O.maske ? 1 : 0, 9, dt); ortak.uMaske.value = E.maske;
  // fener
  fy.lerp(O.bakis, 1 - Math.exp(-13 * dt)).normalize(); sag.set(1, 0, 0).applyQuaternion(kam.quaternion); yuk.set(0, 1, 0).applyQuaternion(kam.quaternion); const sol = O.kolVar ? -1 : 1; v.copy(kam.position).addScaledVector(sag, .17 * sol).addScaledVector(yuk, -.15).addScaledVector(O.bakis, -.05); isik.position.copy(v); hedefI.position.copy(kam.position).addScaledVector(fy, 9); const gx = O.fener ? (O.fenerSon > zaman.t ? (Math.random() < .5 ? 0 : 1) : 1) : 0; O.fG = yak(O.fG || 0, gx, 30, dt); { const u = F.isin(kam.position, O.bakis.x, O.bakis.y, O.bakis.z, 7); O.fY = yak(O.fY ?? 1, kis(u / 5, .16, 1), 7, dt); } isik.intensity = O.fG * 84 * O.fY; isik.shadow.autoUpdate = O.fG > .01; ortak.uFlas.value.multiplyScalar(Math.exp(-6 * dt));
  kolAdim(dt, sag, yuk); if (kontrol) etkAdim(); else secili = null; S.dinleyici(kam.position, O.yaw, O.pitch);
}
function etkAdim() {
  if (O.vur_ && al('maske')) at('kokla');
  if (al('fener') && O.fenerVar) { O.fener = !O.fener; S.cal('fener', { y: 0 }); O.fenerBas = true; } if (al('maske') && O.maskeVar && !O.maskeKirik) { if (!O.maske && O.maskeS < .12) S.cal('yanlis', { v: .3 }); else { O.maske = !O.maske; S.cal(O.maske ? 'maske_tak' : 'maske_cikar', { y: .1 }); O.maskeBas = true; } }
  if (O.kabin) { secili = null; if (al('etk') || al('kol') || al('dokunEl')) { S.cal('kagit', { v: .7 }); O.p.set(O.kabin.cx, 0, O.kabin.cz); O.kabin = null; O.kabinCik = zaman.t; } return; }
  if (O.vur_) { secili = null; const v1 = al('etk'), v2 = al('kol'), v3 = al('dokunEl'); if (v1 || v2 || v3) O.vur_(); return; }
  let iyi = null, en = 1e9; for (const e of etkiler) { if (e.kapali || (e.acik && !e.acik())) continue; const mu = e.kol && O.kolVar ? (e.kolU || 10) : e.u; v.copy(e.p).sub(kam.position); const u = v.length(); if (u > mu) continue; const t = v.dot(O.bakis); if (t < 0 && u > .6) continue; const y = Math.sqrt(Math.max(0, u * u - t * t)); const r = e.r + Math.min(u, 4) * .05; if (y > r) continue; if (u > 1 && !e.duvar && !F.gorur(kam.position, e.p, .55)) continue; const k = y + u * .12; if (k < en) { en = k; iyi = e; e.uzak = u > e.u; } } secili = iyi;
  const bE = al('etk'), bK = al('kol'), bD = al('dokunEl'); if (!(bE || bK || bD)) return; if (secili && !secili.uzak && (bE || bD || (bK && (!O.kolVar || !secili.kol)))) { if (!secili.basili) { secili.f('el'); } return; } if ((bK || bD || (bE && secili?.uzak)) && O.kolVar && kolD.d === 'bos') kolAt(secili);
}
function kolAt(e) { kolD.d = 'git'; kolD.t = 0; kolD.etk = e?.kol ? e : null; if (e?.kol) kolD.hedef.copy(e.p); else { const u = Math.min(10, F.isin(kam.position, O.bakis.x, O.bakis.y, O.bakis.z, 10)); kolD.hedef.copy(kam.position).addScaledVector(O.bakis, u - .12); if (kolD.hedef.y < .05) { const k = (kam.position.y - .05) / Math.max(.01, -O.bakis.y); kolD.hedef.copy(kam.position).addScaledVector(O.bakis, k); } kolD.bos = u >= 9.99; } kolD.uc.copy(kol.dunyaP('uc')); S.cal('kol_at', { y: .2 }); O.kolBas = true; }
export function kolAdim(dt, sag, yuk) {
  kol.g.visible = O.kolVar && !O.sahneKam; if (!kol.g.visible) return; const k = kolD, t = zaman.t, tp = k.d === 'git' ? .03 : 0; kol.p.copy(kam.position).addScaledVector(sag, .24 + Math.sin(O.yol * 2.3) * .006).addScaledVector(yuk, -.25 - Math.abs(Math.cos(O.yol * 2.3)) * .008 + (O.maske ? -.05 : 0)).addScaledVector(O.bakis, .20 - tp); kol.g.quaternion.copy(kam.quaternion); kol.g.updateMatrixWorld(); const uc = kol.k.uc, b0 = kol.b0.uc; let ac = .15 + Math.sin(t * 2) * .05;
  if (k.d === 'bos') { uc.position.lerp(b0, 1 - Math.exp(-14 * dt)); }
  else if (k.d === 'git') { const u = k.uc.distanceTo(k.hedef), a = Math.min(u, 34 * dt); v.copy(k.hedef).sub(k.uc).normalize(); k.uc.addScaledVector(v, a); ac = 1; if (u - a < .05) { k.d = 'tut'; k.t = 0; if (!k.bos || k.etk) S.cal('kol_yapis', { p: k.uc, v: .9 }); titre(20); if (k.etk) k.sonuc = k.etk.f?.('kol'); k.sur = k.etk ? (k.etk.kolS ?? .18) : .10; } }
  else if (k.d === 'tut') { ac = .5; k.t += dt; if (k.etk?.takip) k.uc.copy(k.etk.p); if (k.t > k.sur && !(k.etk?.basili && G.basili)) { k.d = 'don'; S.cal('kol_cek', { v: .4 }); } }
  else if (k.d === 'don') { v.copy(b0).applyMatrix4(kol.g.matrixWorld); const u = k.uc.distanceTo(v), a = Math.min(u, 38 * dt); if (u - a < .06) { k.d = 'bos'; k.etk = null; } else { v.sub(k.uc).normalize(); k.uc.addScaledVector(v, a); } if (k.tasi) k.tasi.position.copy(k.uc); }
  if (k.d !== 'bos') { v.copy(k.uc); kol.k.kok.worldToLocal(v); uc.position.copy(v); } for (let i = 0; i < 4; i++) { const q = kol.k['v' + i], a = i * Math.PI / 2 + Math.PI / 4, m = (ac * 46 - 8) * Math.PI / 180; q.rotation.x = yak(q.rotation.x, Math.cos(a) * m, 18, dt); q.rotation.y = yak(q.rotation.y, Math.sin(a) * m, 18, dt); }
  if (O.elde) { const g = O.elde.g; v.copy(b0).add(w.set(0, 0, -.16)).applyMatrix4(kol.g.matrixWorld); if (k.d === 'bos') g.position.lerp(v, 1 - Math.exp(-25 * dt)); else if (k.d === 'don' || k.d === 'tut') g.position.copy(k.uc); g.quaternion.slerp(kol.g.quaternion, .3); }
}
export function eldeAl(ad, g) { g.userData.hepGor = true; g.children.forEach(m => { m.visible = true; m.castShadow = false; }); O.elde = { ad, g }; } export function eldeBirak() { const e = O.elde; O.elde = null; if (e) nesneSil(e.g); return e; }
