'use strict';
/* Oyuncu: birinci şahıs hareket, eller ve silah görünümü, etkileşim, oturma, elde taşınan eşyalar. */
{
  const { sin, cos, abs, min, max, hypot, PI, atan2 } = Math, V3 = THREE.Vector3, Q4 = THREE.Quaternion, S = O.sdf;
  const SIL = O.SILAHLAR = {
    tufek: { ad: 'MPT-76', hasar: 42, ara: .105, kap: 30, geri: .0125, dag: .012, dagN: .0025, oto: true, sure: 1.9, hip: [.135, -.2, -.225], nis: [0, -.159, -.19], fov: 50 },
    keskin: { ad: 'Keskin nişancı tüfeği', hasar: 130, ara: 1.1, kap: 5, geri: .05, dag: .03, dagN: .0004, oto: false, sure: 2.6, hip: [.135, -.2, -.225], nis: [0, -.168, -.17], fov: 18 },
  };
  const oy = O.oy = { p: new V3(-40, 0, -18), yon: 0, egim: 0, vy: 0, boy: 1.68, durus: 'ayakta', can: 100, nefes: 100, moral: 70, tok: 60, ilkyardim: 2, bomba: 0, silah: null, silahta: false, mermi: { tufek: [30, 120], keskin: [5, 20] }, sarj: 0, atesT: 0, geri: 0, hiz: 0, kilit: 0, evre: 0, sag: true, oldurme: 0 };
  const kok = new THREE.Group(); let eller, silK, sG = {}, tutG, sal = { x: 0, y: 0 }, ge = 0, ns = 0, kaldir = 0, darY = 0;
  const bul = (yp, u) => { const y = new V3(...yp).normalize().negate(), x = new V3(...u); x.addScaledVector(y, -x.dot(y)).normalize(); return new Q4().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, new V3().crossVectors(x, y))); };

  O.elKur = () => {
    const m = O.bedenMalzeme({}), KM = [.42, .43, .3], EL = [.1, .1, .08], kur = (s, kiv) => { const p = O.elSdf(s, kiv, EL, 5, 0, true); p.push({ f: S.kirisik(S.kapsul(0, .055, 0, 0, .42, -.0, .041, .06), .004, 80), k: .004, c: KM, g: 1, kem: 0 }, { f: S.kapsul(0, .028, 0, 0, .05, 0, .0385), k: .003, c: KM, g: 1, kem: 0 }); const g = O.parcaBirlestir([O.agOlustur(p, [-.1, -.19, -.1, .1, .47, .1], O.ayar.kalite ? .0044 : .006)]); g.deleteAttribute('skinIndex'); g.deleteAttribute('skinWeight'); const k = new THREE.Mesh(g, m); k.receiveShadow = true; k.frustumCulled = false; return k; };
    eller = { R: kur(-1, .62), L: kur(1, .5) }; silK = new THREE.Group(); silK.rotation.order = 'YXZ'; silK.add(eller.R, eller.L); kok.add(silK); O.kamera.add(kok);
    for (const a of ['tufek', 'keskin']) { const g = sG[a] = O.silahModel(a); g.visible = false; g.traverse(o => { o.castShadow = false; o.frustumCulled = false; o.receiveShadow = true; }); silK.add(g); }
    if (O.ayar.kalite) { const nk = new THREE.Mesh(new THREE.CircleGeometry(.0011, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(6, .5, .3), side: THREE.DoubleSide })); nk.position.set(0, .159, .088); sG.tufek.add(nk); }
  };
  O.silahAl = ad => { oy.silah = ad; if (ad) O.elBosalt(); oy.silahta = !!ad; kaldir = 1; O.ui.mermi(); };
  O.silahKaldir = a => { if (!oy.silah) return; oy.silahta = !a; if (!a) O.elBosalt(); O.ui.mermi(); };
  O.eldeTut = (g, tur, kullan) => { O.elBosalt(); oy.silahta = false; tutG = g; g.tur = tur; g.kullan = kullan; g.k = 0; g.scale.setScalar(1); kok.add(g); g.traverse(o => { o.castShadow = false; o.frustumCulled = false; }); O.ui.mermi(); return g; };
  O.elBosalt = () => { if (tutG) { kok.remove(tutG); tutG = null; } }; O.eldeki = () => tutG;

  const EL_T = { R: bul([.08, -.3, 1], [1, .1, 0]), L: bul([-.62, .2, .75], [0, -1, .1]) }, BAR = { R: bul([.55, .05, 1], [1, 0, -.5]) }, GAZ = { R: bul([.25, .5, .9], [.8, 0, -.35]), L: bul([-.25, .5, .9], [-.8, 0, -.35]) };
  function ellerGuncelle(dt) {
    const G = O.giris, w = oy.silah && SIL[oy.silah], var_ = oy.silahta && w && !oy.oturuyor; ns = O.sonum(ns, var_ && G.nisan && !oy.sarj && !(oy.bombaT > .3) && oy.hiz < 4.6 ? 1 : 0, 13, dt); O.nisanK = ns; ge = O.sonum(ge, 0, 11, dt); kaldir = O.sonum(kaldir, 0, 6, dt);
    { /* silahın ağırlığı: az sönümlü yay */ const hx = O.sik(G.bx * .0007, -.055, .055), hy = O.sik(G.by * .0007, -.055, .055), u = min(dt, .033); sal.vx = (sal.vx || 0) + ((hx - sal.x) * 130 - (sal.vx || 0) * 15) * u; sal.vy = (sal.vy || 0) + ((hy - sal.y) * 130 - (sal.vy || 0) * 15) * u; sal.x += sal.vx * u; sal.y += sal.vy * u; } const y = min(1, oy.hiz / 4), f = oy.evre * PI, sl = (1 - ns * .88) * y, bx = cos(f) * .012 * sl, by = -abs(sin(f + .35)) * .014 * sl - (oy.adimO || 0) * .12 - (oy.cok || 0) * .35 - O.sik(oy.vy * .006, -.03, .03), n = sin(O.zaman * 1.5) * .0022 * (1 - ns * .7);
    for (const a in sG) sG[a].visible = var_ && a === oy.silah && !(a === 'keskin' && ns > .92); eller.R.visible = eller.L.visible = false; silK.visible = true; let dar = 0; if (var_) { const d = O.isin(O.kamera.position, O.kamera.getWorldDirection(t1), .85, true); dar = darY = O.sonum(darY, O.sik((.8 - d) / .5, 0, 1), 12, dt); } else darY = 0;
    if (var_) {
      const h = w.hip, k = w.nis, kos = O.sik((oy.hiz - 4.4) / 1.5, 0, 1) * (1 - ns), sj = oy.sarj > 0 ? sin(O.sik(1 - oy.sarj / w.sure, 0, 1) * PI) : 0; oy.kosK = O.sonum(oy.kosK || 0, kos, 9, dt); const q = oy.kosK;
      silK.position.set(O.ara(h[0], k[0], ns) + bx - sal.x * (1 - ns * .7) - q * .06, O.ara(h[1], k[1], ns) + by + n + sal.y * .6 - kaldir * .4 - sj * .035 - q * .03 - dar * .05, O.ara(h[2], k[2], ns) + ge * .06 * (1 - ns * .4) + dar * .22); silK.rotation.set(-ge * .07 * (1 - ns * .75) + sal.y * .8 + sj * .3 + q * .35 + dar * .5 + kaldir * .8, PI - sal.x * 1.2 + q * .75, bx * 1.5 - sj * .5 + sal.x * .9);
      eller.R.visible = true; eller.L.visible = true; const u = sG[oy.silah].userData; eller.R.position.copy(u.kabza); eller.R.quaternion.copy(EL_T.R); sarjorOyna(u, oy.sarj > 0 ? 1 - oy.sarj / w.sure : -1); eller.L.quaternion.copy(EL_T.L); if (oy.silah === 'keskin' && ns > .92) silK.visible = false; atisOyna(eller.L, 1);
    } else if (tutG) {
      silK.position.set(0, 0, 0); silK.rotation.set(0, PI, 0); const g = tutG; g.k = O.sonum(g.k, g.icis > 0 ? 1 : 0, 7, dt); if (g.icis > 0) g.icis -= dt; const k = g.k;
      if (g.tur === 'bardak') { g.position.set(O.ara(.13, .015, k) + bx, O.ara(-.16, -.105, k) + by + n, O.ara(-.36, -.17, k)); g.rotation.set(k * .85, -.5, 0); eller.R.visible = true; eller.R.position.set(-g.position.x - .035, g.position.y - .005, -g.position.z - .078); eller.R.quaternion.copy(BAR.R); if (O.r() < dt * 9 && k < .3 && g.sicak !== false) { t1.copy(g.position).add(t2.set(0, .1, 0)).applyMatrix4(O.kamera.matrixWorld); O.efekt.buhar(t1.x, t1.y, t1.z, .75); } }
      else if (g.tur === 'gazete') { g.position.set(bx, -.08 + by + n - (1 - min(1, (g.acil = (g.acil || 0) + dt * 2.4))) * .4, -.46); g.rotation.set(-.18, 0, 0); eller.R.visible = eller.L.visible = true; eller.R.position.set(-.27, -.2 + by, .4); eller.L.position.set(.27, -.2 + by, .4); eller.R.quaternion.copy(GAZ.R); eller.L.quaternion.copy(GAZ.L); }
      else if (g.tur === 'bomba') { g.position.set(.16 + bx, -.13 + by, -.34); eller.R.visible = true; eller.R.position.set(-g.position.x - .02, g.position.y - .02, -g.position.z - .06); eller.R.quaternion.copy(BAR.R); }
      else if (g.tur === 'kutu') { g.position.set(bx, -.3 + by, -.5); eller.R.visible = eller.L.visible = true; eller.R.position.set(-.2, -.25 + by, .4); eller.L.position.set(.2, -.25 + by, .4); eller.R.quaternion.copy(GAZ.R); eller.L.quaternion.copy(GAZ.L); }
    } else if (oy.bombaT > 0) { silK.position.set(-.03, -.13, -.2); silK.rotation.set(0, PI, 0); eller.R.quaternion.copy(AT_R); atisOyna(eller.R, -1); }
    if (bomG) bomG.visible = !!oy.bombaElde && !(tutG && !var_);
  }
  const t1 = new V3(), t2 = new V3();
  /* bomba atışı: kol geriye açılır, bomba başın yanından fırlar, el toparlanır. y: silah varken sol el (1), yokken sağ el (-1) */
  let bomG = null; const AT_R = bul([.62, .2, .75], [0, 1, -.1]), AT = [[0, .2, -.34, .2], [.2, .27, .02, .06], [.32, .2, .06, .02], [.46, .04, .1, .62], [.62, .06, -.12, .6], [.85, .2, -.42, .3], [1, .2, -.5, .2]];
  function atisOyna(el, y) {
    if (!(oy.bombaT > 0)) return; const f = 1 - oy.bombaT / ATIS; let i = 1; while (i < AT.length - 1 && f > AT[i][0]) i++; const a = AT[i - 1], b = AT[i], k = O.yumusak(a[0], b[0], f); el.visible = true; t2.set(O.ara(a[1], b[1], k) * y, O.ara(a[2], b[2], k), O.ara(a[3], b[3], k)); if (y > 0) el.position.lerp(t2, O.yumusak(0, .14, f) * (1 - O.yumusak(.8, 1, f))); else el.position.copy(t2);
    if (!bomG) { bomG = O.bombaModel(); bomG.traverse(o => { o.castShadow = false; o.frustumCulled = false; }); silK.add(bomG); } bomG.position.copy(el.position).add(t2.set(-.05 * y, .05, .06)); bomG.rotation.set(.35, 0, .5 * y);
  }
  /* şarjör değiştirme: sol el şarjörü çeker, yenisini takar, kurma kolunu bırakır */
  const SA = [[0, null], [.15, 0, -.1, .1], [.23, 0, -.1, .1], [.4, .12, -.42, -.06], [.52, .12, -.42, -.06], [.68, .005, -.125, .1], [.73, 0, -.095, .1], [.8, 0, -.1, .1], [.89, .05, .1, -.02], [.94, .055, .1, -.09], [1, null]];
  function sarjorOyna(u, f) {
    const L = eller.L.position, m = u.sarjor; L.copy(u.on); if (m) { m.visible = true; m.position.set(0, 0, 0); m.rotation.x = 0; } if (f < 0) return; let i = 1; while (i < SA.length - 1 && f > SA[i][0]) i++; const a = SA[i - 1], b = SA[i], k = O.yumusak(a[0], b[0], f), A = a[1] == null ? u.on : t1.set(a[1], a[2], a[3]), B = b[1] == null ? u.on : t2.set(b[1], b[2], b[3]); L.lerpVectors(A, B, k);
    if (m) { if (f > .23 && f < .73) { m.position.set(L.x, L.y + .1, L.z - .1); m.rotation.x = -(L.y + .1) * .9; } m.visible = f < .4 || f > .5; }
  }

  /* ---------- hareket ---------- */
  O.oturt = q => { oy.oturuyor = { kalk: true, ...q }; oy.durus = 'ayakta'; oy.eski = [oy.p.x, oy.p.z]; if (q.yon != null) { oy.yon = q.yon; oy.egim = q.egim ?? -.1; } }; O.kaldir = () => { if (!oy.oturuyor) return; const o = oy.oturuyor; oy.oturuyor = null; const e = o.cikis || oy.eski; if (e) { oy.p.set(e[0], O.zemin(e[0], e[1], 2), e[1]); } };
  O.isinla = (x, z, yon, egim = 0, y) => { oy.p.set(x, y ?? O.zemin(x, z, O.tunelde ? 99 : 2.2), z); oy.vy = 0; oy.adimO = 0; oy.kY = null; if (yon != null) oy.yon = yon; oy.egim = egim; oy.oturuyor = null; oy.bak = null; oy.durus = 'ayakta'; };
  O.bakYum = (x, y, z, sure = .7) => { oy.bak = { x, y, z, t: sure }; };
  const BOY = { ayakta: 1.68, comel: 1.05, yat: .36 };
  /* gövde basamağa anında oturur, göz yumuşakça yetişir: eşikte zıplama olmaz */
  const yereBas = zy => { oy.adimO = O.sik((oy.adimO || 0) + oy.p.y - zy, -.42, .42); oy.p.y = zy; oy.vy = 0; oy.yerde = true; };
  O.oyuncuGuncelle = dt => {
    const G = O.giris, k = O.kamera, has = .0021 * O.ayar.hassas * (1 - ns * (oy.silah === 'keskin' ? .8 : .45)), ser = !oy.kilit && oy.sag; if (!oy.bakKilit) { oy.yon -= G.bx * has; oy.egim -= G.by * has * (O.ayar.tersY ? -1 : 1); } if (oy.bak) { const b = oy.bak; b.t -= dt; const h = atan2(-(b.x - oy.p.x), -(b.z - oy.p.z)), u = hypot(b.x - oy.p.x, b.z - oy.p.z), v = atan2(b.y - (k.position.y), u); oy.yon += O.aciFark(oy.yon, h) * min(1, dt * 6); oy.egim += (v - oy.egim) * min(1, dt * 6); if (b.t < 0) oy.bak = null; }
    oy.egim = O.sik(oy.egim, -1.5, 1.45); let hx = 0, hz = 0; const o = oy.oturuyor;
    if (o) { oy.hiz = 0; if (o.sinirYon) { const f = O.aciFark(o.yon, oy.yon); oy.yon = o.yon + O.sik(f, -o.sinirYon, o.sinirYon); } if (o.kalk && !oy.kilit && (abs(G.x) + abs(G.z) > .5 || O.basildi('zipla'))) { o.bekle = (o.bekle || 0) + dt; if (o.bekle > .25) O.kaldir(); } k.position.set(o.x, O.sonum(k.position.y, o.y, 9, dt), o.z); oy.p.set(o.x, o.zy ?? O.zemin(o.x, o.z, 2), o.z); }
    else {
      if (ser) { if (O.basildi('comel')) oy.durus = oy.durus === 'comel' ? 'ayakta' : 'comel'; if (O.basildi('yat')) oy.durus = oy.durus === 'yat' ? 'ayakta' : 'yat'; if (oy.durus !== 'ayakta' && O.basildi('zipla')) oy.durus = 'ayakta'; }
      /* dikenli tel altında ayağa kalkılmaz */
      const ust = O.kutular.find(q => q.diken && !q.yok && oy.p.x > q.x0 - .3 && oy.p.x < q.x1 + .3 && oy.p.z > q.z0 && oy.p.z < q.z1 && q.y0 > oy.p.y + .3); if (ust) oy.durus = 'yat';
      const kos = G.kos && G.z < -.2 && oy.durus === 'ayakta' && oy.nefes > 1 && ns < .5 && !oy.yuk, su = !O.tunelde && oy.p.y < O.BATAKLIK.su + .15 ? .58 : 1, mx = (oy.durus === 'yat' ? 1.25 : oy.durus === 'comel' ? 1.9 : kos ? 5.7 : 3.25) * su * (oy.yuk ? .75 : 1) * (1 - ns * .35) * (oy.yavas || 1); let ix = ser ? G.x : 0, iz = ser ? G.z : 0; const u = hypot(ix, iz); if (u > 1) { ix /= u; iz /= u; }
      hx = (cos(oy.yon) * ix + sin(oy.yon) * iz) * mx; hz = (-sin(oy.yon) * ix + cos(oy.yon) * iz) * mx; oy.vx = O.sonum(oy.vx || 0, hx, oy.yerde ? 11 : 2.5, dt); oy.vz = O.sonum(oy.vz || 0, hz, oy.yerde ? 11 : 2.5, dt); oy.kosuyor = kos && u > .3; oy.nefes = O.sik(oy.nefes + dt * (oy.kosuyor ? -9 : oy.hiz > .5 ? 7 : 14) * (oy.kosuyor && oy.kafein > 0 ? .55 : 1), 0, 100);
      const boy = oy.durus === 'yat' ? .55 : oy.durus === 'comel' ? 1.15 : 1.75; let n = [oy.p.x, oy.p.z]; const ad = Math.ceil(hypot(oy.vx, oy.vz) * dt / .2) || 1; for (let i = 0; i < ad; i++) n = O.cozum(n[0] + oy.vx * dt / ad, n[1] + oy.vz * dt / ad, oy.p.y, .32, boy);
      for (const c of O.karakterler) { if (c.gizli || !c.sag || c.yaratik || c.silindi) continue; const dx = n[0] - c.x, dz = n[1] - c.z, u = dx * dx + dz * dz; if (u < .29 && u > 1e-6 && abs(c.y - oy.p.y) < 1.4) { const m = Math.sqrt(u), k = min((.54 - m) * 9, 1.9) * dt; n = O.cozum(n[0] + dx / m * k, n[1] + dz / m * k, oy.p.y, .32, boy); } }
      if (!O.tunelde) { const s = O.oySinir || O.SINIR; const x = O.sik(n[0], s.x0 + 1, s.x1 - 1), z = O.sik(n[1], s.z0 + 1, s.z1 - 1); if (x !== n[0] || z !== n[1]) O.ui.ipucu('Görev bölgesinden ayrılma!', 1); n = [x, z]; }
      oy.hiz = hypot(n[0] - oy.p.x, n[1] - oy.p.z) / dt; oy.p.x = n[0]; oy.p.z = n[1]; const zy = O.zemin(n[0], n[1], oy.p.y + O.BASAMAK + .01); if (ser && oy.yerde && oy.durus === 'ayakta' && O.basildi('zipla')) { const t = O.kutular.find(q => q.tirman && hypot(max(q.x0 - oy.p.x, oy.p.x - q.x1, 0), max(q.z0 - oy.p.z, oy.p.z - q.z1, 0)) < .75); oy.vy = t && oy.nefes > 8 ? 6.2 : 4.4; oy.nefes = max(0, oy.nefes - (t ? 12 : 6)); oy.yerde = false; }
      oy.vy -= 13.5 * dt; oy.p.y += oy.vy * dt; if (oy.vy > 0) { const tv = O.tavan(oy.p.x, oy.p.z, oy.p.y + boy * .6, .2) - .02; if (oy.p.y + boy > tv) { oy.p.y = max(zy, tv - boy); oy.vy = 0; } } if (oy.p.y <= zy) { if (oy.vy < -4 && !oy.yerde) { O.ses.adim(oy.p, 1); oy.cok = .12; } yereBas(zy); } else if (oy.p.y > zy + .3) oy.yerde = false; else if (oy.vy <= 0) yereBas(zy);
      if (oy.yerde && oy.hiz > .4) { oy.evre += oy.hiz * dt / (kos ? 1.35 : .82); const a = Math.floor(oy.evre); if (a !== oy.sonA) { oy.sonA = a; O.ses.adim(oy.p, oy.durus === 'ayakta' ? .5 : .22); if (kos && O.yuzey(oy.p.x, oy.p.z) !== 'beton') O.efekt.toz(oy.p.x, oy.p.y, oy.p.z, 1, .35); } }
      oy.cok = O.sonum(oy.cok || 0, 0, 8, dt); oy.adimO = O.sonum(oy.adimO || 0, 0, 13, dt); oy.boy = O.sonum(oy.boy, BOY[oy.durus], 9, dt); const sl = min(1, oy.hiz / 4) * (oy.yerde ? 1 : 0) * (1 - ns * .75); k.position.set(oy.p.x, oy.p.y + oy.boy - oy.cok + oy.adimO + (oy.ekY || 0) + abs(sin(oy.evre * PI)) * .032 * sl, oy.p.z); { const s = cos(oy.evre * PI) * .016 * sl; k.position.x += cos(oy.yon) * s; k.position.z -= sin(oy.yon) * s; oy.salla = O.sonum(oy.salla || 0, cos(oy.evre * PI) * .0045 * sl, 12, dt); } if (O.fx.korku > .3) k.position.x += sin(O.zaman * 2.1) * .01;
    }
    const sr = O.fx.sarsinti = O.sonum(O.fx.sarsinti, 0, 3.2, dt), s2 = sr * sr * .06; oy.geri = O.sonum(oy.geri, 0, 9, dt); oy.yan = O.sonum(oy.yan || 0, (oy.sag ? -G.x * .012 : .9), oy.sag ? 6 : 2.5, dt); const sol = sin(O.zaman * 2.3) * max(0, 1 - oy.nefes / 55) * .006 * (O.azHareket ? 0 : 1); k.rotation.set(oy.egim + oy.geri + sol + (O.r() - .5) * s2, oy.yon + (O.r() - .5) * s2, oy.yan + (O.azHareket ? 0 : oy.salla || 0) + (O.r() - .5) * s2 + (oy.sars || 0)); if (!oy.sag) k.position.y = max(O.zemin(oy.p.x, oy.p.z, 3) + .22, k.position.y - 0);
    const fv = O.ara(O.dikey ? 84 : 72, ns > 0 && oy.silah ? SIL[oy.silah].fov : 72, ns) + (oy.kosK || 0) * 5 + (O.fovEk || 0); if (abs(k.fov - fv) > .05) { k.fov = O.sonum(k.fov, fv, 14, dt); k.updateProjectionMatrix(); }
    if (O.basildi('fener') && oy.fenerVar) { O.fenerAcik = !O.fenerAcik; O.ses.tik(); } if (O.basildi('ilkyardim') && oy.ilkyardim > 0 && oy.can < 95 && oy.sag) { oy.ilkyardim--; oy.can = min(100, oy.can + 45); O.ses.kagit(); O.ui.bildir('İlk yardım paketi kullanıldı', 'iyi'); O.ui.mermi(); }
    oy.sonH = (oy.sonH || 9) + dt; if (oy.sag && oy.sonH > 5 && oy.can < 60) oy.can = min(60, oy.can + dt * 5); if (oy.kafein > 0) oy.kafein -= dt; ellerGuncelle(dt); atesGuncelle(dt);
  };

  /* ---------- ateş ---------- */
  const ATIS = 1.05; /* bir bomba atışı: kol geri, fırlatma, toparlanma (sn) */
  O.sarjorDegis = () => { const w = SIL[oy.silah], m = oy.mermi[oy.silah]; if (!oy.silahta || oy.sarj > 0 || m[0] >= w.kap || (m[1] <= 0 && !oy.sinirsiz)) return; oy.sarj = w.sure; O.ses.sarjor(); };
  const kaz = () => { const w = SIL[oy.silah], m = oy.mermi[oy.silah]; const al = oy.sinirsiz ? w.kap - m[0] : min(w.kap - m[0], m[1]); m[0] += al; if (!oy.sinirsiz) m[1] -= al; O.ui.mermi(); };
  function atesGuncelle(dt) {
    const G = O.giris; oy.atesT -= dt; if (oy.sarj > 0) { oy.sarj -= dt; if (oy.sarj <= 0) { oy.sarj = 0; kaz(); } } if (oy.kilit || !oy.sag || O.ui.acik) return; if (O.basildi('sarjor')) O.sarjorDegis(); if (O.basildi('silah') && oy.silah) { if (oy.silahKilit) O.ui.ipucu('Şu an silah taşınmıyor'); else O.silahKaldir(oy.silahta); }
    /* bekleme sayacı sıfırın altına düşmesin: eksi değer "hâlâ bekliyor" sayılıp ikinci atışı engelliyordu */ oy.bombaT = max(0, (oy.bombaT || 0) - dt); if (O.basildi('bomba') && oy.bomba > 0 && oy.bombaT <= 0 && !oy.oturuyor && !oy.yuk) { oy.bombaT = ATIS; oy.bombaElde = true; O.ses.tik(); } if (oy.bombaElde && oy.bombaT < ATIS - .34) { oy.bombaElde = false; O.bombaAt(); }
    if (tutG && O.basildi('tik') && tutG.kullan && !(tutG.icis > 0)) tutG.kullan(tutG); if (!oy.silahta || oy.oturuyor) return; const w = SIL[oy.silah], m = oy.mermi[oy.silah]; if (!G.ates || oy.atesT > 0 || oy.sarj > 0 || (oy.kosK || 0) > .5) return; if (!w.oto && !O.basildi('tik')) return; if (m[0] <= 0) { oy.atesT = .3; O.ses.kurusiki(); O.sarjorDegis(); return; }
    m[0]--; oy.atesT = w.ara; O.ui.mermi(); O.ses.silah(oy.silah); if (O.kargaKorkut) O.kargaKorkut(oy.p.x, oy.p.z, 60); oy.atisSay = (oy.atisSay || 0) + 1; const k = O.kamera, d = k.getWorldDirection(new V3()), du = oy.durus === 'yat' ? .45 : oy.durus === 'comel' ? .7 : 1, s = O.ara(w.dag, w.dagN, ns) * du * (1 + oy.hiz * .25) * (oy.moral < 25 ? 1.6 : 1); d.x += (O.r() - .5) * s * 2; d.y += (O.r() - .5) * s * 2; d.z += (O.r() - .5) * s * 2; d.normalize();
    ge = min(1.6, ge + 1); oy.geri += w.geri * .5 * du; oy.egim += w.geri * .32 * du; oy.yon += (O.r() - .5) * w.geri * .5 * du; O.fx.sarsinti = max(O.fx.sarsinti, .16); const g = sG[oy.silah]; k.updateMatrixWorld(true); const nm = g.localToWorld(g.userData.namlu.clone()); O.efekt.namlu(nm, d, 0); const kv = g.localToWorld(new V3(-.03, .09, .04)); O.kovanEkle(kv, new V3(cos(oy.yon) * 1.6, 1.9, -sin(oy.yon) * 1.6)); const mr = O.mermiYolla(k.position, d, w.hasar, { oyuncu: true, izBas: nm }); if (O.cokluda) O.coklu.ates(mr.p);
  }

  /* ---------- etkileşim ---------- */
  const etk = O.etkiler = new Set(); O.etki = q => { const e = { r: 2.5, ...q }; etk.add(e); return e; }; O.etkiSil = e => etk.delete(e); const ed = new V3();
  O.etkiGuncelle = () => {
    let en = null, ep = -1; if (!oy.kilit && oy.sag && !O.ui.acik) { const k = O.kamera, v = k.getWorldDirection(ed); for (const e of etk) { if (e.kosul && !e.kosul()) continue; const n = e.npc; if (n && (n.gizli || n.silindi || (!n.sag && !e.olu))) continue; const x = n ? n.x : e.p[0], y = n ? n.y + (n.kafaY ? n.kafaY() * .88 : 1.4) : e.p[1], z = n ? n.z : e.p[2], dx = x - k.position.x, dy = y - k.position.y, dz = z - k.position.z, u = hypot(dx, dy, dz); if (u > e.r) continue; const a = (dx * v.x + dy * v.y + dz * v.z) / (u || 1); if (a < (e.aci ?? .8) - (u < 1 ? .4 : 0)) continue; const p = a * 2 - u * .22 + (e.on || 0); if (p > ep) { ep = p; en = e; } } }
    const yaz = v => typeof v === 'function' ? v() : v, uz = en && en.uzun; O.ui.etki(en ? yaz(en.ad) : null, uz ? yaz(uz.ad) : null); O.etkiSecili = en;
    const yap = f => { O.ses.tik(); const r = f(en); if (r && r.catch) r.catch(h => { if (h !== O.IPTAL) console.error(h); }); };
    /* uzun işi olan etkileşim: kısa basış sorar, bir saniye basılı tutmak kararı verir */
    if (tutma) { const ayni = en === tutma.e && uz; if (tutma.bitti || !ayni) { if (!tutma.bitti) O.ui.ilerleme(null); if (!O.elBasili()) tutma = null; else tutma.bitti = true; } else if (!O.elBasili()) { const t = tutma.t; tutma = null; O.ui.ilerleme(null); if (t < .4) yap(en.f); } else { tutma.t += O.dt; if (tutma.t > .22) O.ui.ilerleme(yaz(uz.ad), min(1, (tutma.t - .22) / .85)); if (tutma.t > 1.07) { tutma.bitti = true; O.ui.ilerleme(null); yap(uz.f); } } O.basildi('kullan'); return; }
    if (en && O.basildi('kullan')) { if (uz) { tutma = { e: en, t: 0 }; return; } if (en.tek) etk.delete(en); yap(en.f); }
  }; let tutma = null;
  /* tutarak yapılan iş: kum torbası taşıma, tel onarma, patlayıcı kurma */
  O.calis = (ad, sure, ses) => new Promise((ok, red) => { oy.kilit++; let t = 0, s = 0; O.kosul(() => { t += O.dt * (O.hizli || 1); s -= O.dt; if (s < 0) { s = .42; (ses || O.ses.tik)(); } O.ui.ilerleme(ad, min(1, t / sure)); return t >= sure; }).then(() => { oy.kilit--; O.ui.ilerleme(null); ok(); }, e => { oy.kilit = 0; O.ui.ilerleme(null); red(e); }); });

  O.hasarAl = (n, yer, ne) => { if (!oy.sag || oy.olumsuz) return; n *= [.6, 1, 1.35][O.ayar.zorluk]; oy.can -= n; oy.sonH = 0; O.fx.hasar = min(1, O.fx.hasar + .35 + n * .012); O.fx.sarsinti = max(O.fx.sarsinti, .45); O.ses.vurul(); if (yer) O.ui.vurusYonu(yer); if (oy.can <= 0 && O.cokluda) { oy.can = 0; O.coklu.yikildi(); return; } if (oy.can <= 0) { oy.can = 0; oy.sag = false; O.olum(ne || 'Vuruldun'); } };
}
