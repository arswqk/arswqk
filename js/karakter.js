'use strict';
/* Karakter: iskelet, ters kinematikli prosedürel animasyon, bakış, göz kırpma, yürüme. */
{
  const { sin, cos, abs, min, max, sqrt, acos, atan2, hypot, PI } = Math, K = O.K, V3 = THREE.Vector3, Q4 = THREE.Quaternion;
  const v = (x, y, z) => new V3(x, y, z), EY = new THREE.Euler(), BIR = new Q4();
  const t1 = v(), t2 = v(), t3 = v(), t4 = v(), t5 = v(), t6 = v(), t7 = v(), q1 = new Q4(), q2 = new Q4(), q3 = new Q4(), q4 = new Q4(), m1 = new THREE.Matrix4();
  /* poz dizisi indeksleri */
  const H = 0, HR = 3, SR = 6, CR = 9, NR = 12, KR = 15, LH = 18, LP = 21, RH = 24, RP = 27, LF = 30, RF = 35, JW = 40, IR = 41, IY = 42, IZ = 43, SP = 44, SRo = 47, KO = 50, N = 52;
  const taban = (yp, zp, f, u) => { /* yönlerden dönüş: -y parmak yönü, x avuç ekseni */
    t1.set(...f).normalize().negate(); t2.set(...u); t2.addScaledVector(t1, -t2.dot(t1)).normalize(); t3.crossVectors(t2, t1); return new Q4().setFromRotationMatrix(m1.makeBasis(t2.clone(), t1.clone(), t3.clone()));
  };
  const ELQ = { kabzaR: taban(0, 0, [.05, -.35, 1], [1, .1, 0]), onL: taban(0, 0, [-.62, .12, .8], [0, -1, .1]), selam: taban(0, 0, [.78, .55, -.3], [.35, -.75, -.55]), yerL: taban(0, 0, [0, 1, .3], [0, .3, -1]), yerR: taban(0, 0, [0, 1, .3], [0, -.3, 1]), bardakR: taban(0, 0, [.35, .1, .9], [1, 0, -.35]), masaL: taban(0, 0, [-.2, -.15, 1], [0, 1, .1]), masaR: taban(0, 0, [.2, -.15, 1], [0, -1, -.1]), gazL: taban(0, 0, [-.35, .15, .9], [-.9, 0, -.35]), gazR: taban(0, 0, [.35, .15, .9], [.9, 0, -.35]) };
  O.ELQ = ELQ;

  let gozDoku, gozG; O.LODU = O.ayar.kalite ? [6, 16] : [3.2, 8];
  const gozTuval = (iris, isik) => { const c = document.createElement('canvas'); c.width = 256; c.height = 128; const g = c.getContext('2d'); if (isik) { g.fillStyle = '#000'; g.fillRect(0, 0, 256, 128); g.fillStyle = '#fff'; g.beginPath(); g.arc(64, 64, 13, 0, 7); g.fill(); } else { g.fillStyle = '#e4dcd2'; g.fillRect(0, 0, 256, 128); g.strokeStyle = 'rgba(170,60,50,.25)'; for (let i = 0; i < 26; i++) { const a = i / 26 * 6.28; g.beginPath(); g.moveTo(64 + cos(a) * 46, 64 + sin(a) * 40); g.lineTo(64 + cos(a + .1) * 26, 64 + sin(a + .1) * 26); g.stroke(); } const r = g.createRadialGradient(64, 64, 4, 64, 64, 20); r.addColorStop(0, iris); r.addColorStop(.8, iris); r.addColorStop(1, '#120c08'); g.fillStyle = r; g.beginPath(); g.arc(64, 64, 20, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,220,160,.22)'; for (let i = 0; i < 30; i++) { const a = i / 30 * 6.28; g.beginPath(); g.moveTo(64 + cos(a) * 9, 64 + sin(a) * 9); g.lineTo(64 + cos(a) * 18, 64 + sin(a) * 18); g.stroke(); } g.fillStyle = '#050404'; g.beginPath(); g.arc(64, 64, 8.5, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(70, 57, 3, 0, 7); g.fill(); } const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const cift = (g, x) => { const a = g.clone().translate(x, 0, 0), b = g.clone().translate(-x, 0, 0); return O.birlestir([a, b]); };

  const JEST = { neseli: { hiz: 1.25, guc: 1.4, l: ['acik', 'savur', 'sag', 'gogus', 'omuz', 'bel'] }, sakin: { hiz: .7, guc: .7, l: ['sag', 'kavusuk', 'sol', 'gogus', 'arka'] }, sert: { hiz: 1, guc: 1.3, l: ['isaret', 'bel', 'arka', 'say', 'isaret'] }, resmi: { hiz: .8, guc: .8, l: ['arka', 'arka', 'sag', 'say'] }, tedirgin: { hiz: 1.5, guc: 1, l: ['ense', 'kavusuk', 'sag', 'omuz', 'ense'] }, dertli: { hiz: .6, guc: .6, l: ['gogus', 'kavusuk', 'sol', 'omuz'] }, geveze: { hiz: 1.4, guc: 1.2, l: ['say', 'acik', 'sag', 'savur', 'isaret', 'omuz'] } };
  const hepsi = O.karakterler = [];
  class Karakter {
    constructor(q) {
      Object.assign(this, { ad: '', rutbe: '', can: 100, sag: true, hiz: 0, yon: 0, eylem: 'bos', evre: O.r() * 6, t: O.r() * 10, nefes: true, golge: true, goz: true, kirp: true, nisanP: 0, konusuyor: 0, hedefler: [], maxHiz: 1.45 }, q);
      const yar = this.yaratik = q.tip === 'yaratik'; this.o = O.OLCU[yar ? 'yaratik' : 'insan']; this.boy = q.boy || 1;
      const kok = this.kok = new THREE.Group(), ic = this.ic = new THREE.Group(); kok.add(ic); kok.scale.setScalar(this.boy);
      const b = this.b = O.kemikKur(this.o); ic.add(b[0]); ic.updateMatrixWorld(true); kok.updateMatrixWorld(true); const eski = kok.scale.x; kok.scale.setScalar(1); kok.updateMatrixWorld(true); this.iskelet = new THREE.Skeleton(b); kok.scale.setScalar(eski);
      this.mal = O.bedenMalzeme(q); this.agK(q);
      const ke = this.kafaEk = new THREE.Group(); let y = 0, z = 0; ['kalca', 'bel', 'gogus', 'boyun', 'kafa'].forEach(k => { y += this.o[k][1]; z += this.o[k][2]; }); ke.position.set(0, -y, -z); b[K.kafa].add(ke);
      const gg = this.o.goz || O.GOZ; this.gozY = gg[1];
      if (yar) { this.gozMal = new THREE.MeshBasicMaterial({ color: 0xfff0c0 }); const e = new THREE.Mesh(cift(new THREE.SphereGeometry(.0058, 8, 6), gg[0]), this.gozMal); e.position.set(0, gg[1], gg[2]); ke.add(e); }
      else {
        gozDoku ||= { k: gozTuval('#4a2f1b'), y: gozTuval('#5a6b3c'), m: gozTuval('#51708a'), i: gozTuval('', 1) };
        this.gozMal = new THREE.MeshStandardMaterial({ map: gozDoku[q.gozR || 'k'], emissiveMap: gozDoku.i, emissive: 0xffe9a8, emissiveIntensity: 0, roughness: .12 });
        const sol = new THREE.Mesh(gozG ||= new THREE.SphereGeometry(.0136, 14, 10), this.gozMal), sag = sol.clone(); this.gozler = [sol, sag]; sol.position.set(gg[0], gg[1], gg[2]); sag.position.set(-gg[0], gg[1], gg[2]); ke.add(sol, sag);
        const kg = new THREE.SphereGeometry(.0146, 16, 9, 0, PI * 2, 0, 1.15); kg.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(kg.attributes.position.count * 3).map((_, i) => (i / 3 | 0) >= kg.attributes.position.count - 17 ? .05 : [.72, .46, .33][i % 3]), 3)); kg.setAttribute('aBol', new THREE.Float32BufferAttribute(new Float32Array(kg.attributes.position.count).fill(2), 1));
        this.kapak = new THREE.Mesh(cift2(kg, gg[0]), this.mal); this.kapak.position.set(0, gg[1], gg[2]); ke.add(this.kapak);
      }
      if (q.sapka) this.sapkaTak(q.sapka);
      if (q.isim) this.isimlik(q.isim, q.bayrak !== false);
      this.C = new Float32Array(N); this.T = new Float32Array(N); this.poz(0, 1); this.C.set(this.T);
      if (q.silah) this.silahVer(q.silah);
      this.uygula(); if (!q.bagimsiz) { hepsi.push(this); O.sahne.add(kok); }
    }
    agK(q) {
      /* üç ayrıntı kademesi tek geometride durur, çizim aralığı değişir; gölge her zaman en sade kademeyle atılır */
      const yap = g => { const a = new THREE.SkinnedMesh(g, this.mal), L = g.userData.lod, n = L.length - 1; a.bind(this.iskelet, new THREE.Matrix4()); a.boundingSphere = new THREE.Sphere(v(0, .8, 0), 1.7); a.castShadow = a.receiveShadow = true; a.onBeforeRender = () => { const l = L[min(n, this.lod | 0)]; g.setDrawRange(l[0], l[1]); }; a.onBeforeShadow = () => { g.setDrawRange(L[n][0], L[n][1]); }; this.ic.add(a); return a; };
      this.ag = [yap(O.geoLod('govde', q.tip))]; if (q.tip !== 'yaratik') this.ag.push(yap(O.geoLod('kafa', q.kafa || 'memo')));
      this.ag.forEach(a => a.castShadow = this.golge);
    }
    sapkaTak(t) { if (this.sapkaAg) this.kafaEk.remove(this.sapkaAg); this.sapkaAg = null; if (!t) return; const s = this.sapkaAg = new THREE.Mesh(O.geoSapka(t), this.mal); s.castShadow = this.golge; this.kafaEk.add(s); }
    isimlik(ad, bayrak) {
      const c = document.createElement('canvas'); c.width = 256; c.height = 128; const g = c.getContext('2d'); g.fillStyle = '#4d4c33'; g.fillRect(0, 0, 256, 64); g.strokeStyle = '#26251a'; g.lineWidth = 4; g.strokeRect(4, 4, 248, 56); g.fillStyle = '#14130c'; g.font = 'bold 38px "Barlow Condensed",Arial Narrow,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(ad.toLocaleUpperCase('tr'), 128, 34, 236);
      O.bayrakCiz(g, 0, 64, 96, 64); g.fillStyle = '#d8d2b0'; g.fillRect(96, 64, 160, 64);
      const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.MeshStandardMaterial({ map: t, roughness: .95 }), uv = (p, u0, v0, u1, v1) => { const a = p.attributes.uv; for (let i = 0; i < 4; i++) a.setXY(i, a.getX(i) ? u1 : u0, a.getY(i) ? v1 : v0); return p; };
      const yel = ['savas', 'pakt'].includes(this.tip), s = this.aynali ? -1 : 1, n = new THREE.Mesh(uv(new THREE.PlaneGeometry(.085, .0212), 0, .5, 1, 1), m); n.position.set(s * (yel ? 0 : .074), yel ? .137 : .155, yel ? .162 : .117); n.rotation.set(yel ? -.05 : -.22, yel ? 0 : s * .3, 0); this.b[2].add(n); this.isimAg = n;
      if (bayrak) { const f = new THREE.Mesh(uv(new THREE.PlaneGeometry(.063, .042), 0, 0, .375, .5), m); f.position.set(s * .064, -.115, 0); f.rotation.y = s * PI / 2; this.b[s > 0 ? K.ustKolL : K.ustKolR].add(f); }
    }
    silahVer(ad) { if (this.silahG) this.ic.remove(this.silahG); this.silahAd = ad; this.silahG = null; if (!ad) return; const g = this.silahG = O.silahModel(ad, 1); this.ic.add(g); this.silahDur = this.silahDur || 'sirt'; const T = this.T, C = this.C; this.poz(0, 1); for (let i = SP; i < SP + 6; i++) C[i] = T[i]; }
    tut(o, el = 'R') { if (this.tutG) this.ic.remove(this.tutG); this.tutG = o; this.tutEl = el; if (o) this.ic.add(o); }
    get x() { return this.kok.position.x; } get z() { return this.kok.position.z; } get y() { return this.kok.position.y; }
    koy(x, z, yon, y) { this.kok.position.set(x, y ?? O.zemin(x, z, 3), z); if (yon != null) { this.yon = yon; this.kok.rotation.y = yon; } this.yol = null; this.hiz = 0; return this; }
    sahnede(a) { this.kok.visible = a; this.gizli = !a; return this; }
    sil() { this.silindi = true; O.sahne.remove(this.kok); const i = hepsi.indexOf(this); if (i >= 0) hepsi.splice(i, 1); this.mal.dispose(); }
    gozKonum(o = v()) { const p = this.kok.position; return o.set(p.x + sin(this.yon) * .1, p.y + this.kafaY() * this.boy, p.z + cos(this.yon) * .1); }
    kafaY() { const C = this.C; if (abs(C[IR]) > .9) return C[IY] + .15; return C[H + 1] + (this.gozY - this.o.kalca[1]) * cos(C[SR] * .8 + C[HR]) + C[IY]; }
    don(x, z) { this.hedefYon = atan2(x - this.x, z - this.z); }
    git(x, z, q = {}) { return new Promise(ok => { if (this.yolOk) this.yolOk(); this.yol = O.yolBul && !q.duz ? O.yolBul(this.x, this.z, x, z) : [[x, z]]; this.yolHiz = q.hiz || 1.4; this.yolOk = () => { this.yolOk = null; ok(); }; this.takili = 0; this.yeniden = 0; this.nokta = null; this.sonYon = q.yon; if (q.eylem) this.eylem = q.eylem; else if (!['bos', 'konus', 'nisan', 'hazir'].includes(this.eylem)) this.eylem = 'bos'; }); }
    yolGuncelle(dt) {
      if (!this.yol.length) { this.yol = null; if (this.yolOk) this.yolOk(); return; }
      const n = this.yol[0], dx = n[0] - this.x, dz = n[1] - this.z, d = hypot(dx, dz);
      if (d < (this.yol.length > 1 ? .7 : .22)) { this.yol.shift(); this.takili = 0; if (!this.yol.length) { this.yol = null; if (this.sonYon != null) this.hedefYon = this.sonYon; if (this.yolOk) this.yolOk(); return; } }
      this.hedefYon = atan2(dx, dz); const f = abs(O.aciFark(this.yon, this.hedefYon)), hz = this.yolHiz * (f > 1.2 ? .25 : 1);
      this.hizH = hz; this.takili += dt; if (d < (this.enYakin ?? 1e9) - .12) { this.enYakin = d; this.durT = 0; } else this.durT = (this.durT || 0) + dt; if (this.nokta !== n) { this.nokta = n; this.enYakin = d; this.durT = 0; } if (this.durT > 1.4 && !O.hizli && O.yolBul && (this.yeniden = (this.yeniden || 0) + 1) < 4) { const s = this.yol[this.yol.length - 1]; this.yol = O.yolBul(this.x, this.z, s[0], s[1]); this.durT = 0; this.nokta = null; return; } if (this.takili > 14 * (O.hizli ? .2 : 1)) { const y = this.yol; this.koy(n[0], n[1], this.yon); this.takili = 0; this.yol = y; }
    }
    /* ---------- pozlar ---------- */
    poz(dt, ilk) {
      const T = this.T, o = this.o, t = this.t, s3 = (i, a, b, c) => { T[i] = a; T[i + 1] = b; T[i + 2] = c; }, nf = sin(t * 1.7), e = this.eylem, yar = this.yaratik, ky = o.kalca[1];
      const kl = o.kol + o.onkol, omy = ky + o.bel[1] + o.gogus[1] + o.omuz[1]; T.fill(0);
      s3(H, sin(t * .5) * .006, ky - .018, 0); T[CR] = nf * .012; T[SR] = .015;
      s3(LH, .235, omy - kl + .03, .04); s3(RH, -.235, omy - kl + .03, .04); s3(LP, .35, 0, -1); s3(RP, -.35, 0, -1);
      s3(LF, .1, .1, .02); s3(RF, -.1, .1, -.02); T[LF + 4] = .16; T[RF + 4] = -.16; this.elQL = this.elQR = null; this.tutum = 12; this.tutE = 0;
      const v0 = this.hiz, yur = v0 > .08;
      if (yar) {
        s3(H, sin(t * 1.3) * .03, ky - .2, -.05); T[SR] = .38; T[CR] = .3 + nf * .04; T[NR] = -.35; T[KR] = -.28; s3(LH, .42, .62, .3 + sin(t * 1.1) * .04); s3(RH, -.42, .66, .24 + cos(t * 1.4) * .04); s3(LP, .8, .4, -.7); s3(RP, -.8, .4, -.7); T[JW] = .12 + max(0, sin(t * 2.3)) * .15; s3(LF, .17, .1, .1); s3(RF, -.17, .1, -.14); T[KO] = .35;
      }
      if (yur && !['surun', 'ol', 'otur'].includes(e)) {
        /* basan ayak yerde sabit kalır: adım boyu ve basma oranı burada seçilir, evre hızı ondan hesaplanır */
        const kos = O.sik((v0 - 1.9) / 1.5, 0, 1), uz = this.adimUz = (yar ? 1.35 : 1) * O.ara(.46 + min(v0, 1.8) * .2, .72 + v0 * .13, kos), du = this.basma = O.ara(.61, .37, kos), f = this.evre;
        const ad = (i, x, fz) => { fz = ((fz % 1) + 1) % 1; let z, y = .1, p = 0; if (fz < du) { const u = fz / du; z = O.ara(uz * .52, -uz * .48, u); if (u < .16) p = -O.ara(.34, .1, kos) * (1 - u / .16); else if (u > .58) { const k = (u - .58) / .42; p = k * k * O.ara(.75, .95, kos); y += p * .105; z += p * .035; } } else { const u = (fz - du) / (1 - du), k = u * u * (3 - 2 * u); z = O.ara(-uz * .48 + .035, uz * .52, k); y += .079 * (1 - u) ** 2 + sin(min(1, u * 1.08) * PI) * O.ara(.055, .27, kos) * (1 - u * .35); p = O.ara(O.ara(.75, 1.15, kos), -O.ara(.34, .1, kos), O.yumusak(.05, .85, u)); } T[i] = x; T[i + 1] = y; T[i + 2] = z + kos * .04; T[i + 3] = p; };
        ad(LF, yar ? .13 : .078 - kos * .02, f); ad(RF, yar ? -.13 : -.078 + kos * .02, f + .5); T[LF + 4] = .09; T[RF + 4] = -.09;
        /* leğen: basan bacağa kayar, boştaki tarafa düşer; göğüs ters döner, baş sabit kalır */
        const w = f * PI * 2, sn = sin(w), hv = min(1, v0 / 1.2); T[H + 1] = ky - .03 - kos * .055 - cos(w * 2 - .9) * O.ara(.016, .034, kos) * hv - (yar ? .16 : 0); T[H] = sin(w - .35) * O.ara(.026, .012, kos) * hv; T[H + 2] = kos * .02;
        T[HR + 1] = cos(w) * -O.ara(.09, .15, kos) * hv; T[HR + 2] = sin(w - .35) * -.045 * hv; T[CR + 1] = cos(w) * O.ara(.15, .24, kos) * hv; T[CR + 2] = sin(w - .35) * .035 * hv; T[SR] += O.ara(.035, .19, kos) + cos(w * 2) * .012; T[NR + 1] = -(T[HR + 1] + T[CR + 1]) * .6; T[KR] -= O.ara(.01, .13, kos) + cos(w * 2) * .01; T[KR + 1] = -(T[HR + 1] + T[CR + 1]) * .4;
        const sw = -cos(w - .25), am = O.ara(.21, .3, kos) * hv;
        if (yar) { s3(LH, .36, .7 + max(0, sw) * .3, .35 - sw * .5); s3(RH, -.36, .7 + max(0, -sw) * .3, .35 + sw * .5); T[SR] = .5 + kos * .25; T[JW] = .3 + kos * .35; }
        else { const kl2 = (s, q) => { const o2 = max(0, q), a2 = max(0, -q); return [s * O.ara(.232 - o2 * .03, .235 - o2 * .11 + a2 * .02, kos), O.ara(omy - kl + .045 + o2 * .05 + a2 * .02, 1.03 + o2 * .13 - a2 * .02, kos), O.ara(.035 + q * am, .12 + q * .19, kos)]; }; s3(LH, ...kl2(1, sw)); s3(RH, ...kl2(-1, -sw)); }
        this.tutum = 26;
      }
      if (!yur && !yar && ['bos', 'nobet', 'konus', 'ayaktaic', 'kolbagli'].includes(e)) this.durus(T, t, ky, o, s3, e, dt);
      const otur = () => { const h = (this.oturY || .47) + .085; s3(H, 0, h, 0); s3(LF, .13, .1, .4); s3(RF, -.13, .1, .38); s3(LH, .16, h + .2, .36); s3(RH, -.16, h + .2, .36); s3(LP, .8, -.4, -.5); s3(RP, -.8, -.4, -.5); T[SR] = .06; this.elQL = ELQ.masaL; this.elQR = ELQ.masaR; return h; };
      switch (e) {
        case 'hazirol': s3(LH, .2, omy - kl + .012, .0); s3(RH, -.2, omy - kl + .012, .0); s3(LF, .06, .1, 0); s3(RF, -.06, .1, 0); T[LF + 4] = .4; T[RF + 4] = -.4; T[CR] = -.05; T[H + 1] = ky - .008; T[H] = 0; break;
        case 'rahat': s3(LH, .06, .98, -.17); s3(RH, -.06, .97, -.19); s3(LP, 1, 0, -.3); s3(RP, -1, 0, -.3); s3(LF, .17, .1, 0); s3(RF, -.17, .1, 0); T[CR] = -.04 + nf * .012; break;
        case 'selam': s3(LH, .2, omy - kl + .012, 0); s3(RH, -.213, 1.597, .135); s3(RP, -1, -.12, .1); this.elQR = ELQ.selam; s3(LF, .06, .1, 0); s3(RF, -.06, .1, 0); T[LF + 4] = .4; T[RF + 4] = -.4; T[CR] = -.05; break;
        case 'konus': if (!(this.konusuyor > 0)) this.jest(T, t, s3, .6, dt); break;
        case 'bagir': s3(LH, .26, 1.03, .02); s3(LP, 1, 0, -.4); s3(RH, -.3, 1.32 + sin(t * 7) * .05, .42); s3(RP, -.7, -.7, -.1); T[SR] = .1; T[KR] = -.1; break;
        case 'kolbagli': s3(LH, -.1, 1.2, .2); s3(RH, .1, 1.17, .23); s3(LP, .9, -.6, -.1); s3(RP, -.9, -.6, -.1); break;
        case 'isaret': s3(RH, -.3, 1.4, .5); s3(RP, -.8, -.4, 0); break;
        case 'otur': case 'ye': case 'ic': case 'oku': case 'otkonus': {
          const h = otur(), ag = h + (yar ? .8 : .68);
          if (e === 'ye' && this.yer !== false) { const c = (t * .42) % 1, k = O.yumusak(.2, .42, c) - O.yumusak(.55, .8, c); s3(RH, O.ara(-.12, -.1, k), O.ara(.93, ag - .1, k), O.ara(.4, .235, k)); T[KR] = .18 - k * .12; T[SR] = .16; T[JW] = k > .8 ? .25 : c > .75 || c < .15 ? abs(sin(t * 9)) * .1 : 0; this.elQR = ELQ.bardakR; s3(LH, .2, .8, .36); }
          if (e === 'ic') { const c = (t * .16 + .1) % 1, k = O.yumusak(.3, .42, c) - O.yumusak(.6, .75, c); s3(RH, O.ara(-.2, -.115, k), O.ara(h + .36, ag - .135, k), O.ara(.34, .24, k)); T[KR] = -k * .22; this.elQR = ELQ.bardakR; this.tutE = k; }
          if (e === 'oku') { s3(LH, .2, h + .42, .34); s3(RH, -.2, h + .42, .34); T[KR] = .3; T[NR] = .15; this.elQL = ELQ.gazL; this.elQR = ELQ.gazR; }
          if (e === 'otkonus') { const a = sin(t * 2.2), b = sin(t * 1.4 + 1); s3(RH, -.22 + a * .05, h + .42 + b * .06, .34); this.elQR = null; } break;
        }
        case 'ayaktaic': { const c = (t * .16) % 1, k = O.yumusak(.3, .42, c) - O.yumusak(.6, .75, c); s3(RH, O.ara(-.2, -.115, k), O.ara(1.2, 1.475, k), O.ara(.28, .225, k)); s3(RP, -.8, -.6, -.2); T[KR] = -k * .2; this.elQR = ELQ.bardakR; this.tutE = k; break; }
        case 'comel': case 'comelnisan': s3(H, 0, ky - .4, -.02); s3(LF, .14, .1, .24); s3(RF, -.12, .12, -.26); T[RF + 3] = .7; T[SR] = .18; s3(LH, .2, .8, .35); s3(RH, -.2, .75, .3); break;
        case 'topla': { const c = sin(t * 2.1), a = sin(t * .7); s3(H, 0, ky - .36, -.1); s3(LF, .15, .1, .2); s3(RF, -.14, .12, -.2); T[RF + 3] = .6; T[SR] = .5; T[CR] = .16; s3(LH, .17, .5 + c * .13, .5); s3(RH, -.17, .5 - c * .13, .5); s3(LP, .8, .1, -.5); s3(RP, -.8, .1, -.5); T[KR] = -.1; T[KR + 1] = a * .22; break; }
        case 'uzan': { const c = sin(t * 1.9), a = max(0, c); s3(RH, -.14, 1.72 + a * .16, .34); s3(LH, .2, 1.22 - a * .1, .3); s3(RP, -.9, -.4, 0); s3(LP, .8, -.6, -.2); T[KR] = -.34; T[NR] = -.12; T[H + 1] = ky - .012 + a * .02; break; }
        case 'nobet': s3(LF, .15, .1, .04); s3(RF, -.15, .1, -.04); break;
        case 'korku': s3(LH, .1, 1.5, .14); s3(RH, -.1, 1.5, .14); s3(LP, .8, -.6, .2); s3(RP, -.8, -.6, .2); T[SR] = .35; T[H + 1] = ky - .12; T[KR + 1] = sin(t * 3) * .3; T[KR] = .1 + sin(t * 23) * .02; break;
        case 'yarali': s3(H, 0, .22, 0); s3(LF, .15, .1, .6); s3(RF, -.14, .1, .42); s3(RH, .03, .45, .16); s3(LH, .3, .12, .05); T[SR] = -.2 + nf * .03; T[HR] = -.15; T[KR] = .25; T[KR + 1] = sin(t * .7) * .3; break;
        case 'sinav': { const k = this.sinavK ?? (.5 - .5 * cos(t * 3.2)), y = O.ara(.47, .2, k); T[IR] = PI / 2 - .2; T[IY] = y; T[IZ] = -.75; T[H + 1] = ky; T[H + 2] = 0; const g = y / cos(.2); s3(LH, .27, 1.38, g + .2); s3(RH, -.27, 1.38, g + .2); s3(LP, 1, .1, -.5); s3(RP, -1, .1, -.5); s3(LF, .1, .11, .03); s3(RF, -.1, .11, .03); T[LF + 3] = 1.2 - 1.3; T[RF + 3] = -.1; T[KR] = -.35; this.elQL = ELQ.yerL; this.elQR = ELQ.yerR; this.tutum = 20; break; }
        case 'jimnastik': { const k = this.jimK ?? (.5 - .5 * cos(t * 5)), z = abs(sin((this.jimK ?? 0) * PI)) * .08; T[IY] = z; s3(LF, O.ara(.07, .34, k), .1, 0); s3(RF, -O.ara(.07, .34, k), .1, 0); T[H + 1] = ky - k * .06; s3(LH, .2 + sin(k * PI) * .4, O.ara(.92, 1.93, k), .03); s3(RH, -.2 - sin(k * PI) * .4, O.ara(.92, 1.93, k), .03); s3(LP, .6, -.8 * k, -.6); s3(RP, -.6, -.8 * k, -.6); this.tutum = 30; break; }
        case 'yat': T[IR] = -PI / 2; T[IY] = (this.yatY || .62) + .13; T[H + 1] = ky; s3(LH, .1, 1.12, .17); s3(RH, -.08, 1.08, .18); s3(LP, 1, -.5, 0); s3(RP, -1, -.5, 0); T[KR + 1] = .25; T[CR] = nf * .03; break;
        case 'surun': { const f = this.evre * PI * 2, a = sin(f); T[IR] = PI / 2 - .06; T[IY] = .2; T[IZ] = -.9; T[H + 1] = ky; T[CR + 1] = a * .12; T[HR + 2] = a * .1; s3(LH, .3, 1.62 + a * .16, .14); s3(RH, -.3, 1.62 - a * .16, .14); s3(LP, 1, -.4, .2); s3(RP, -1, -.4, .2); s3(LF, .22 + max(0, -a) * .15, .12 + max(0, -a) * .25, .03); s3(RF, -.22 - max(0, a) * .15, .12 + max(0, a) * .25, .03); T[LF + 3] = .9; T[RF + 3] = .9; T[NR] = -.5; T[KR] = -.45; T[KO] = .8; break; }
        case 'ol': { const k = this.olYon || 1; this.olT = (this.olT || 0) + dt * (O.hizli ? 3 : 1); if (this.olT < .3 && !yar) { const c = O.yumusak(0, .3, this.olT); s3(H, 0, ky - c * .36, k > 0 ? .02 : -.08 * c); T[SR] = k > 0 ? .35 * c : -.2 * c; T[KR] = .35 * c; T[KO] = .3 * c; s3(LF, .15, .1, .12 * c); s3(RF, -.13, .12, -.2 * c); T[RF + 3] = .6 * c; s3(LH, .24, .85, .16 * k * c); s3(RH, -.2, .95, .18 * k * c); this.tutum = 20; break; } T[IR] = k * PI / 2; T[IY] = yar ? .15 : .14; T[IZ] = k > 0 ? -.6 : .6; T[H + 1] = ky; const r = this.olR || (this.olR = [O.r(), O.r(), O.r(), O.r()]); s3(LH, .3 + r[0] * .3, .95 + r[1] * .8, k * .09); s3(RH, -.3 - r[2] * .3, .95 + r[3] * .8, k * .09); s3(LP, 1, 0, -.2); s3(RP, -1, 0, -.2); s3(LF, .15 + r[0] * .15, .13 + r[1] * .2, k * .03); s3(RF, -.15 - r[2] * .15, .13 + r[3] * .15, k * .03); T[LF + 3] = T[RF + 3] = .5; T[KR + 1] = (r[0] - .5) * 1.4; T[KO] = .6; this.tutum = 7.5 + min(6, this.olT * 6); break; }
        case 'saldir': { const c = (this.sT = (this.sT || 0) + dt * 2.4) % 1, k = sin(c * PI); s3(LH, .25, 1.5 + k * .3, .5 + k * .45); s3(RH, -.25, 1.7 - k * .3, .4 + k * .5); T[SR] = .35 + k * .25; T[JW] = .9; this.tutum = 22; break; }
        case 'donusum': { const k = this.donK || 0, j = () => (O.r() - .5) * k; T[NR] = -.4 * k; T[KR] = -.7 * k + j() * .5; T[KR + 1] = j() * 1.4; T[KR + 2] = j() * 1.2; T[JW] = k * 1.25; T[SR] = .3 * k + j() * .3; s3(LH, .3 + k * .2, 1.0 + j() * .4, .2 + j() * .3); s3(RH, -.3 - k * .2, 1.0 + j() * .4, .2 + j() * .3); this.tutum = 30; break; }
        case 'bas': s3(RH, -.14, 1.18, .5); s3(RP, -.8, -.5, 0); break;
        case 'tasi': s3(LH, .17, 1.12, .36); s3(RH, -.17, 1.12, .36); s3(LP, .8, -.6, -.4); s3(RP, -.8, -.6, -.4); break;
      }
      /* silah duruşu */
      if (this.silahG) {
        const d = e === 'nisan' || e === 'comelnisan' ? 'nisan' : ['otur', 'ye', 'ic', 'oku', 'konus', 'bagir', 'selam', 'rahat', 'hazirol', 'ayaktaic', 'sinav', 'jimnastik', 'surun', 'yarali', 'korku', 'otkonus', 'tasi', 'kolbagli', 'isaret', 'donusum', 'topla', 'uzan'].includes(e) ? 'sirt' : e === 'ol' || e === 'yat' ? 'yer' : this.silahDur;
        const cy = T[H + 1] - ky;
        if (d === 'sirt') { s3(SP, .1, 1.22 + cy, -.2); s3(SRo, PI / 2 - .5, PI / 2, 0); this.sirtta = 1; T[SRo] = -1.0; T[SRo + 1] = 1.55; T[SRo + 2] = 0; }
        else if (d === 'nisan') { const p = this.nisanP; T[HR + 1] = -.35; T[CR + 1] = -.2; T[SR] = .1 - p * .3; T[CR] = -p * .4; T[NR + 1] = .3; T[KR + 1] = .22; T[KR + 2] = -.12; T[KR] = -p * .3 + .06; s3(SP, -.075, 1.375 + cy + p * .06, .3); s3(SRo, -p, 0, 0); if (e === 'nisan' && !yur) { s3(LF, .15, .1, .2); s3(RF, -.16, .1, -.2); T[H + 1] -= .05; T[SP + 1] -= .05; } if (this.geri > 0) { T[SP + 2] -= this.geri * .05; this.geri -= dt * 9; } this.sirtta = 0; }
        else if (d === 'yer') { s3(SP, -.55, 1.1, .1); s3(SRo, 0, .3, 1.5); this.sirtta = 0; }
        else { const b = sin(this.evre * PI * 4) * .012 * min(1, v0); s3(SP, -.1, 1.12 + cy + b, .24); s3(SRo, .42, .75, .12); this.sirtta = 0; }
      }
      /* konuşurken çene, bakış */
      if (this.konusuyor > 0) { this.konusuyor -= dt; const he = sin(t * 13.1) * .5 + sin(t * 8.7 + 1) * .35 + sin(t * 21.7) * .25, vu = .6 + .4 * sin(t * 1.9); T[JW] = max(0, he) * .34 * vu; if (!yur && !yar && ['bos', 'konus', 'nobet'].includes(e) && !(this.silahG && !this.sirtta && this.silahDur !== 'sirt')) this.jest(T, t, s3, 1, dt); T[KR] += sin(t * 2.7) * .028 + max(0, sin(t * 1.3)) * .03; T[KR + 2] += sin(t * 1.1 + 2) * .035; }
      if (this.sarsil > 0) { const q = this.sarsil * this.sarsil; T[SR] -= q * .3 * (this.sarsY || 1); T[CR + 1] += q * .4 * (this.sarsX || 0); T[H + 1] -= q * .05; T[KR] += q * .25; this.sarsil = max(0, this.sarsil - dt * 3.2); }
      if (this.egri) T[SR + 2] += this.egri;
      if (this.kizgin) T[JW] = max(T[JW], .8);
      if (this.bakH && this.sag && !['ol', 'yat', 'surun', 'sinav'].includes(e)) {
        const p = this.bakH.isVector3 ? this.bakH : this.bakH(), a = O.aciFark(this.yon, atan2(p.x - this.x, p.z - this.z)) - T[HR + 1] - T[CR + 1], u = hypot(p.x - this.x, p.z - this.z), pi = atan2(p.y - (this.y + this.kafaY() * this.boy), u);
        const L = this.donBas ? 2.9 : 1.15; if (abs(a) < L + .5) { const g = O.sik(a, -L, L), ek = O.sik(-pi, -.5, .6); T[NR + 1] = g * .4; T[KR + 1] = g * .46; T[NR] += ek * .33; T[KR] += ek * .46; T[CR + 1] += g * .12; this.gozH = O.sik(a - (this.C[NR + 1] + this.C[KR + 1]), -.45, .45); this.gozV = O.sik(-pi - this.C[NR] - this.C[KR], -.3, .3) * .6; } else this.gozH = this.gozV = null; } else this.gozH = this.gozV = null;
      if (this.titre) { T[KR + 2] += sin(t * 60) * .06 * this.titre; T[KR + 1] += (O.r() - .5) * .5 * this.titre; }
    }
    /* ayakta bekleme: ağırlık bir bacaktan ötekine geçer, arada küçük bir şey yapılır */
    durus(T, t, ky, o, s3, e, dt) {
      const no = (this.no || 0) + 1; this.agT = (this.agT ?? O.aralik(1, 6)) - dt; if (this.agT < 0) { this.agT = O.aralik(4, 11); this.agH = (this.agH > 0 ? -1 : 1) * O.aralik(.35, 1); } this.agr = O.sonum(this.agr || 0, this.agH ?? .6, 1.5, dt); const a = this.agr, b = abs(a), l = a > 0;
      T[H] = a * .038 + sin(t * .43 + no) * .005; T[H + 1] = ky - .014 - b * .012; T[HR + 2] = a * .055; T[SR + 2] = -a * .05; T[CR + 2] = -a * .022; T[HR + 1] = -a * .05; T[KR + 2] = a * .02;
      s3(l ? RF : LF, (l ? -1 : 1) * (.125 + b * .03), .1, .03 + b * .07); T[(l ? RF : LF) + 4] = (l ? -1 : 1) * .32; T[(l ? RF : LF) + 3] = b * .05; T[KO] = b * .1;
      /* yerinde dönerken ayaklar kalkıp basar */
      const dh = abs(this.donH || 0); if (dh > .35) { this.donE = (this.donE || 0) + dt * (1.1 + dh * .42); const f = this.donE * PI * 2, k = min(1, dh * .6); T[LF + 1] += max(0, sin(f)) * .075 * k; T[RF + 1] += max(0, -sin(f)) * .075 * k; T[LF + 4] += this.donH * .05 * sin(f); T[RF + 4] -= this.donH * .05 * sin(f); T[H] += sin(f) * -.02 * k; this.tutum = 18; }
      if (e !== 'bos' && e !== 'nobet') return; if (this.konusuyor > 0 || (e === 'nobet' && !this.sirtta && this.silahG)) { this.kipT = O.aralik(3, 9); this.kip = null; }
      this.kipT = (this.kipT ?? O.aralik(2, 12)) - dt; if (this.kipT < 0) { if (this.kip) { this.kip = null; this.kipT = O.aralik(5, 16); } else { this.kip = O.sec(this.huylar || ['etraf', 'etraf', 'saat', 'ovus', 'ense', 'sapka', 'bel', 'esne']); this.kipS = this.kipT = { etraf: 4, saat: 2.4, ovus: 3.4, ense: 2.6, sapka: 2, bel: 6, esne: 3 }[this.kip]; } }
      if (!this.kip) return; const g = this.kipS - this.kipT, k = O.yumusak(0, .45, g) * O.yumusak(0, .45, this.kipT), A = O.ara, L = (i, x, y, z) => { T[i] = A(T[i], x, k); T[i + 1] = A(T[i + 1], y, k); T[i + 2] = A(T[i + 2], z, k); };
      switch (this.kip) {
        case 'etraf': { const y = sin(g / 4 * PI * 2) * .85; T[NR + 1] += y * .5 * k; T[KR + 1] += y * .5 * k; T[CR + 1] += y * .15 * k; break; }
        case 'saat': L(LH, -.02, 1.2, .3); L(LP, .9, -.5, -.2); T[KR] += .38 * k; T[KR + 1] += .12 * k; T[NR] += .1 * k; break;
        case 'ovus': { const w = sin(g * 11) * .025; L(LH, .035, 1.13 + w, .3); L(RH, -.035, 1.13 - w, .3); L(LP, .8, -.6, -.2); L(RP, -.8, -.6, -.2); T[KR] += .16 * k; T[SR] += .05 * k; break; }
        case 'ense': L(RH, -.09, 1.55 + sin(g * 9) * .015, -.09); L(RP, -1, .2, .3); T[KR] += .16 * k; T[KR + 2] += .1 * k; break;
        case 'sapka': L(RH, -.1, 1.72, .15); L(RP, -1, -.2, .2); T[KR] += .1 * k; break;
        case 'bel': L(LH, .25, 1.02, .02); L(LP, 1, 0, -.5); L(RH, -.25, 1.02, .02); L(RP, -1, 0, -.5); break;
        case 'esne': L(RH, -.06, 1.5, .15); L(RP, -.9, -.4, .1); T[JW] = max(T[JW], .8 * O.yumusak(.5, 1, g) * O.yumusak(.4, 1, this.kipT)); T[KR] -= .2 * k; T[SR] -= .05 * k; break;
      }
    }
    /* konuşma jestleri: mizaca göre seçilir, cümle boyunca değişir */
    jest(T, t, s3, g, dt) {
      const J = JEST[this.mizac] || JEST.sakin; this.jT = (this.jT ?? 0) - dt; if (this.jT < 0) { this.jT = O.aralik(.8, 2) / J.hiz; this.jS = O.sec(J.l); }
      const b = sin(t * 5.2 * J.hiz), k = J.guc * g, H1 = (i, x, y, z) => { T[i] = O.ara(T[i], x, .3 + .7 * g); T[i + 1] = O.ara(T[i + 1], y, .3 + .7 * g); T[i + 2] = O.ara(T[i + 2], z, .3 + .7 * g); }; T[RP] = -.85; T[RP + 1] = -.6; T[RP + 2] = -.25; T[LP] = .85; T[LP + 1] = -.6; T[LP + 2] = -.25;
      switch (this.jS) {
        case 'acik': H1(RH, -.27, 1.13 + b * .03 * k, .33); H1(LH, .27, 1.13 - b * .02 * k, .33); break;
        case 'sag': H1(RH, -.23 + b * .03 * k, 1.17 + b * .05 * k, .36); break;
        case 'sol': H1(LH, .23, 1.12 + b * .04 * k, .33); break;
        case 'gogus': H1(RH, -.02, 1.27, .17); break;
        case 'say': H1(RH, -.1, 1.22 + b * .02, .32); H1(LH, .06, 1.15, .3); break;
        case 'isaret': H1(RH, -.3, 1.32 + b * .05 * k, .46); T[SR] += .03; break;
        case 'omuz': H1(RH, -.33, 1.12, .24); H1(LH, .33, 1.12, .24); T[CR] -= .04; T[KR + 2] += .12; break;
        case 'bel': H1(LH, .25, 1.02, .02); T[LP] = 1; T[LP + 1] = 0; T[LP + 2] = -.5; H1(RH, -.24, 1.15 + b * .04 * k, .33); break;
        case 'kavusuk': H1(LH, -.09, 1.17, .22); H1(RH, .09, 1.14, .25); break;
        case 'arka': H1(LH, .07, .97, -.18); H1(RH, -.07, .96, -.19); T[LP] = 1; T[LP + 1] = 0; T[LP + 2] = -.3; T[RP] = -1; T[RP + 1] = 0; T[RP + 2] = -.3; break;
        case 'ense': H1(RH, -.09, 1.55, -.07); T[RP + 1] = .1; T[KR] += .1; break;
        case 'savur': H1(RH, -.34 + sin(t * 4) * .08 * k, 1.3 + b * .1 * k, .3); H1(LH, .3, 1.16 - b * .08 * k, .32); T[CR + 1] += sin(t * 2.6) * .07 * k; break;
      }
    }
    ik(ui, S, pq, hedef, kutup, l1, l2, dizz) {
      const d = t2.copy(hedef).sub(S); let L = d.length(); L = O.sik(L, abs(l1 - l2) + .02, (l1 + l2) * .998); d.normalize(); const a = acos(O.sik((l1 * l1 + L * L - l2 * l2) / (2 * l1 * L), -1, 1));
      const b = t3.copy(kutup).addScaledVector(d, -kutup.dot(d)); if (b.lengthSq() < 1e-6) b.set(0, 0, 1); b.normalize();
      const E = t4.copy(d).multiplyScalar(cos(a) * l1).addScaledVector(b, sin(a) * l1), y = t5.copy(E).multiplyScalar(-1 / l1), z = t6.copy(b).multiplyScalar(dizz); z.addScaledVector(y, -z.dot(y)).normalize(); const x = t7.crossVectors(y, z);
      q1.setFromRotationMatrix(m1.makeBasis(x, y, z)); const u = this.b[ui], w = this.b[ui + 1]; u.quaternion.copy(q2.copy(pq).invert()).multiply(q1);
      y.copy(d).multiplyScalar(L).sub(E).multiplyScalar(-1 / l2).normalize(); z.crossVectors(x, y); q3.setFromRotationMatrix(m1.makeBasis(x, y, z)); w.quaternion.copy(q2.copy(q1).invert()).multiply(q3); return q3;
    }
    uygula() {
      const C = this.C, b = this.b, o = this.o, eul = (k, i) => b[k].quaternion.setFromEuler(EY.set(C[i], C[i + 1], C[i + 2], 'YXZ'));
      this.ic.rotation.x = C[IR]; this.ic.position.y = C[IY]; this.ic.position.z = C[IZ]; b[0].position.set(C[H], C[H + 1], C[H + 2]); eul(0, HR); eul(1, SR); eul(2, CR); eul(3, NR); eul(4, KR); b[5].rotation.x = C[JW] * .55;
      const Hq = this._hq || (this._hq = new Q4()), Cq = this._cq || (this._cq = new Q4()), cp = this._cp || (this._cp = v()), S = this._s || (this._s = v()), hd = this._h || (this._h = v()), ku = this._k || (this._k = v());
      Hq.copy(b[0].quaternion); Cq.copy(Hq).multiply(b[1].quaternion); cp.copy(b[1].position).applyQuaternion(Hq).add(b[0].position); S.copy(b[2].position).applyQuaternion(Cq); cp.add(S); Cq.multiply(b[2].quaternion);
      if (this.silahG) { const g = this.silahG; g.position.set(C[SP], C[SP + 1], C[SP + 2]); g.rotation.set(C[SRo], C[SRo + 1], C[SRo + 2], 'YXZ'); if (this.sirtta) { g.position.set(.02, .02, -.19).applyQuaternion(Cq).add(cp); g.quaternion.copy(Cq).multiply(q1.setFromEuler(EY.set(.95, PI / 2, 0, 'YXZ'))); } }
      const el = (i, s, hi, pi, eq) => {
        S.set(o.omuz[0] * s, o.omuz[1], o.omuz[2]).applyQuaternion(Cq).add(cp); hd.set(C[hi], C[hi + 1], C[hi + 2]); ku.set(C[pi], C[pi + 1], C[pi + 2]); let q = eq;
        if (this.silahG && !this.sirtta && this.eylem !== 'ol' && this.eylem !== 'yat') { const g = this.silahG, u = g.userData, a = s < 0 ? u.kabza : u.on; hd.copy(a).applyQuaternion(g.quaternion).add(g.position); ku.set(s * .75, -.75, -.25); q = q4.copy(g.quaternion).multiply(s < 0 ? ELQ.kabzaR : ELQ.onL); }
        const w = this.ik(i, S, Cq, hd, ku, o.kol, o.onkol, -1); if (q) b[i + 2].quaternion.copy(q2.copy(w).invert()).multiply(q); else b[i + 2].quaternion.slerp(BIR, 1);
      };
      el(6, 1, LH, LP, this.elQL); el(9, -1, RH, RP, this.elQR);
      const ay = (i, s, fi) => { S.set(o.legx * s, o.legy, 0).applyQuaternion(Hq).add(b[0].position); hd.set(C[fi], C[fi + 1], C[fi + 2]); ku.set(s * (.12 + C[KO]) + sin(C[fi + 4]) * .5, 0, 1).applyQuaternion(Hq); const w = this.ik(i, S, Hq, hd, ku, o.uyluk, o.baldir, 1); q1.setFromEuler(EY.set(C[fi + 3], C[fi + 4], 0, 'YXZ')); b[i + 2].quaternion.copy(q2.copy(w).invert()).multiply(q1); };
      ay(12, 1, LF); ay(15, -1, RF);
      if (this.tutG) { const R = this.tutEl !== 'L', i = R ? RH : LH, g = this.tutG, u = g.userData.tut || [0, 0, 0]; if (this.tutEl === 'iki') g.position.set((C[LH] + C[RH]) / 2, (C[LH + 1] + C[RH + 1]) / 2 + u[1], C[RH + 2] + u[2]); else g.position.set(C[i] + u[0] * (R ? 1 : -1), C[i + 1] + u[1], C[i + 2] + u[2]); g.rotation.x = -(this.tutE || 0) * .75 + (g.userData.egim || 0); }
    }
    guncelle(dt) {
      if (this.gizli) return; const p = this.kok.position, kam = O.kamera.position, uz = hypot(p.x - kam.x, p.z - kam.z); this.uz = uz; this.t += dt;
      this.hizH = 0; if (this.beyin && this.sag) this.beyin(dt); if (this.yol && this.sag) this.yolGuncelle(dt);
      this.hiz = O.sonum(this.hiz, this.hizH, 9, dt); if (this.hiz < .02) this.hiz = 0;
      if (this.hedefYon != null && this.sag) { const f = O.aciFark(this.yon, this.hedefYon), mx = this.yaratik ? 9 : 6.2, is = O.sik(f * (this.hiz > .2 ? 9 : 6), -mx, mx); this.donH = O.sonum(this.donH || 0, is, 14, dt); if (abs(f) < .004) { this.yon = this.hedefYon; this.donH = 0; } else this.yon += O.sik(this.donH * dt, -abs(f), abs(f)); this.kok.rotation.y = this.yon; } else this.donH = 0; this.egri = O.sonum(this.egri || 0, this.hiz > .8 ? O.sik(this.donH * this.hiz * .022, -.16, .16) : 0, 7, dt);
      if (this.hiz > 0) { const g = this.gitYon ?? this.yon; let nx = p.x + sin(g) * this.hiz * dt, nz = p.z + cos(g) * this.hiz * dt; if (uz < 40 && !O.hizli) for (const q of hepsi) { if (q === this || q.gizli || !q.sag) continue; const dx = nx - q.x, dz = nz - q.z, u = dx * dx + dz * dz; if (u < .3 && u > 1e-6) { const m = sqrt(u), k = (.55 - m) * min(1, dt * 7); nx += dx / m * k - dz / m * k * .5; nz += dz / m * k + dx / m * k * .5; } } const c = O.cozum(nx, nz, p.y, .26, 1.7); p.x = c[0]; p.z = c[1]; this.evre += this.hiz * dt * (this.basma || .6) / (this.adimUz || .7); if (this.eylem === 'surun') this.evre += this.hiz * dt * .5; const ad = floor2(this.evre * 2); if (ad !== this.sonAd) { this.sonAd = ad; if (uz < 16 && O.ses) O.ses.adim(p, .32 * (1 - uz / 16)); } }
      if (!this.sabitY) p.y = O.sonum(p.y, O.zemin(p.x, p.z, p.y + O.BASAMAK + .01), 14, dt);
      this.bd = min(.12, (this.bd || 0) + dt); const gor = uz < 9 || O.gorunur(p); if (!gor && uz > 14) { this.kok.visible = uz < (O.golgeYari || 30) * 1.4 && this.golge; if (!this.kok.visible || (O.kare + this.no) % 6) return; } else this.kok.visible = true;
      { const e = O.LODU, l = this.lod | 0; this.lod = uz > e[1] + (l > 1 ? -.6 : .6) ? 2 : uz > e[0] + (l > 0 ? -.3 : .3) ? 1 : 0; }
      if (uz > 22 && (O.kare + this.no) % (uz > 55 ? 3 : 2)) return; dt = this.bd; this.bd = 0; this.poz(dt); { const C = this.C, T = this.T, V = this.V ||= new Float32Array(N), om = (this.tutum || 12) * 1.55, x = om * dt, ex = 1 / (1 + x + .48 * x * x + .235 * x * x * x); for (let i = 0; i < N; i++) { const c = C[i] - T[i], g = (V[i] + om * c) * dt; V[i] = (V[i] - om * g) * ex; C[i] = T[i] + (c + g) * ex; } } this.uygula();
      if (this.kapak) { this.kapak.visible = uz < 14; this.gozler.forEach(g => g.visible = uz < 30); if (this.kapak.visible) { this.kt = (this.kt ?? 2) - dt; let a = .06; if (this.eylem === 'yat' || !this.sag) a = .78; else if (this.kirp) { if (this.kt < .14) a = .06 + sin(O.sik(this.kt / .14, 0, 1) * PI) * .74; if (this.kt < 0) this.kt = O.aralik(1.6, 5); } else a = -.04; this.kapak.rotation.x = a; this.sek = (this.sek ?? 0) - dt; if (this.sek < 0) { this.sek = O.aralik(.25, 2.2); this.sekX = O.aralik(-1, 1) * (this.gozH == null ? .22 : .05); this.sekY = O.aralik(-1, 1) * (this.gozH == null ? .08 : .035); } const kg = min(1, dt * 28); this.gx = (this.gx || 0) + ((this.gozH || 0) + this.sekX - (this.gx || 0)) * kg; this.gy = (this.gy || 0) + ((this.gozV || 0) + this.sekY - (this.gy || 0)) * kg; this.kapak.rotation.x += this.gy * .35; this.gozler.forEach(g => g.rotation.set(this.gy, this.gx, 0)); } }
      if (this.gozMal.emissive && uz < 26) { let i = 0; if (this.gozParlar && O.fenerAcik) { const d = O.fenerBak(p.x, p.y + 1.6, p.z); i = d * 9; } this.gozMal.emissiveIntensity = O.sonum(this.gozMal.emissiveIntensity, i, 14, dt); }
      if (this.nefes && this.sag && !this.yaratik && O.soguk && uz < 13) { this.nt = (this.nt ?? O.r() * 3) - dt; if (this.nt < 0) { this.nt = O.aralik(2.2, 3.4); const g = this.gozKonum(t1); O.efekt.nefes(g.x + sin(this.yon) * .06, g.y - .07, g.z + cos(this.yon) * .06, this.yon); } }
    }
  }
  const floor2 = Math.floor;
  function cift2(g, x) { const n = g.attributes.position.count, r = new THREE.BufferGeometry(); for (const a of ['position', 'normal', 'color', 'aBol']) { const s = g.attributes[a], z = s.itemSize, d = new Float32Array(n * z * 2); d.set(s.array, 0); d.set(s.array, n * z); if (a === 'position') for (let i = 0; i < n; i++) { d[i * 3] += x; d[(i + n) * 3] -= x; } r.setAttribute(a, new THREE.BufferAttribute(d, z)); } const q = [...g.index.array]; r.setIndex([...q, ...q.map(i => i + n)]); return r; }
  let sayac = 0; O.karakter = q => { const k = new Karakter(q); k.no = sayac++; return k; };
}
