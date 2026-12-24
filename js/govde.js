'use strict';
/* Gövde: insan ve yaratık bedenleri. Bedenler işaretli uzaklık alanlarıyla (SDF) tarif edilir,
   yüzey ağı (surface nets) ile çokgene çevrilir, kemik ağırlıkları otomatik hesaplanır. */
{
  const { sin, cos, abs, min, max, sqrt, hypot, exp, floor, PI } = Math;

  /* ---------- SDF ilkelleri ---------- */
  const S = O.sdf = {
    kure: (x, y, z, r) => (a, b, c) => sqrt((a - x) ** 2 + (b - y) ** 2 + (c - z) ** 2) - r,
    elips: (x, y, z, rx, ry, rz) => (a, b, c) => {
      a -= x; b -= y; c -= z; const k0 = sqrt((a / rx) ** 2 + (b / ry) ** 2 + (c / rz) ** 2), k1 = sqrt((a / (rx * rx)) ** 2 + (b / (ry * ry)) ** 2 + (c / (rz * rz)) ** 2);
      return k1 < 1e-9 ? -min(rx, ry, rz) : k0 * (k0 - 1) / k1;
    },
    kapsul: (ax, ay, az, bx, by, bz, r1, r2 = r1) => { const dx = bx - ax, dy = by - ay, dz = bz - az, l = dx * dx + dy * dy + dz * dz; return (a, b, c) => { const px = a - ax, py = b - ay, pz = c - az, t = O.sik((px * dx + py * dy + pz * dz) / l, 0, 1); return sqrt((px - t * dx) ** 2 + (py - t * dy) ** 2 + (pz - t * dz) ** 2) - (r1 + (r2 - r1) * t); }; },
    kutu: (x, y, z, hx, hy, hz, r = .005) => (a, b, c) => { const qx = abs(a - x) - hx + r, qy = abs(b - y) - hy + r, qz = abs(c - z) - hz + r; return sqrt(max(qx, 0) ** 2 + max(qy, 0) ** 2 + max(qz, 0) ** 2) + min(max(qx, qy, qz), 0) - r; },
    /* y ekseninde eliptik bant (kemer, yaka, etek) */
    bant: (x, y, z, rx, rz, h, r = .006) => (a, b, c) => { a -= x; c -= z; const k0 = hypot(a / rx, c / rz), k1 = hypot(a / (rx * rx), c / (rz * rz)); const d = k1 < 1e-9 ? -min(rx, rz) : k0 * (k0 - 1) / k1; const q = abs(b - y) - h; return min(max(d, q), 0) + hypot(max(d, 0), max(q, 0)) - r; },
    /* f alanını (x,y,z) çevresinde döndürür */
    don: (f, x, y, z, rx, ry, rz) => { const m = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx, ry, rz)).transpose().elements; return (a, b, c) => { a -= x; b -= y; c -= z; return f(m[0] * a + m[4] * b + m[8] * c + x, m[1] * a + m[5] * b + m[9] * c + y, m[2] * a + m[6] * b + m[10] * c + z); }; },
    kirisik: (f, g, s) => (a, b, c) => f(a, b, c) + g * sin(b * s + sin(a * 34 + c * 21) * 1.7) * sin(a * 23 - c * 27 + 1.3),
  };

  /* ---------- yüzey ağı ----------
     p: [{f,k,c:[r,g,b],g:bölge,kem:kemik no,oy:oyma}], kutu: [x0,y0,z0,x1,y1,z1] */
  O.agOlustur = (p, kut, h, kemikFn) => {
    const [x0, y0, z0, x1, y1, z1] = kut, nx = Math.ceil((x1 - x0) / h) + 1, ny = Math.ceil((y1 - y0) / h) + 1, nz = Math.ceil((z1 - z0) / h) + 1;
    /* blok başına yalnız yakındaki ilkeller hesaplanır */
    let L = p; const alan = (a, b, c) => { let d = 1e3; for (let i = 0; i < L.length; i++) { const q = L[i], e = q.f(a, b, c), k = q.k; if (q.oy) { const w = max(k - abs(d + e), 0) / k; d = max(d, -e) + w * w * k * .25; } else if (e < d + k) { const w = max(k - abs(d - e), 0) / k; d = min(d, e) - w * w * k * .25; } } return d; };
    const v = new Float32Array(nx * ny * nz), I = (i, j, k) => i + nx * (j + ny * k), B = 4, bx = Math.ceil(nx / B), bly = Math.ceil(ny / B), blok = [], R = h * B * .9 * 1.35;
    for (let k = 0; k < nz; k += B) for (let j = 0; j < ny; j += B) for (let i = 0; i < nx; i += B) {
      const cx = x0 + (i + 1.5) * h, cy = y0 + (j + 1.5) * h, cz = z0 + (k + 1.5) * h; L = p; const d = alan(cx, cy, cz), uz = abs(d) > h * B * 1.7;
      if (!uz) { L = p.filter(q => q.f(cx, cy, cz) < abs(d) + R * 2 + q.k); blok[i / B + bx * (j / B + bly * (k / B))] = L; }
      for (let c = k; c < min(k + B, nz); c++) for (let b = j; b < min(j + B, ny); b++) for (let a = i; a < min(i + B, nx); a++) v[I(a, b, c)] = uz ? d : alan(x0 + a * h, y0 + b * h, z0 + c * h);
    }
    const no = new Int32Array(nx * ny * nz).fill(-1), P = [], ind = [], c = new Float64Array(8), nxy = nx * ny;
    for (let k = 0; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 0, t0 = I(0, j, k); i < nx - 1; i++, t0++) {
      let m = 0; if (v[t0] < 0) m = 1; if (v[t0 + 1] < 0) m |= 2; if (v[t0 + nx] < 0) m |= 4; if (v[t0 + nx + 1] < 0) m |= 8; if (v[t0 + nxy] < 0) m |= 16; if (v[t0 + nxy + 1] < 0) m |= 32; if (v[t0 + nxy + nx] < 0) m |= 64; if (v[t0 + nxy + nx + 1] < 0) m |= 128;
      if (m === 0 || m === 255) continue; let n = 0, sx = 0, sy = 0, sz = 0;
      for (let q = 0; q < 8; q++) c[q] = v[t0 + (q & 1) + (q >> 1 & 1) * nx + (q >> 2) * nxy];
      for (let a = 0; a < 8; a++) for (let e = 0; e < 3; e++) { const b = a | (1 << e); if (b === a || ((m >> a & 1) === (m >> b & 1))) continue; const t = c[a] / (c[a] - c[b]); sx += (a & 1) + (e === 0 ? t : 0); sy += (a >> 1 & 1) + (e === 1 ? t : 0); sz += (a >> 2) + (e === 2 ? t : 0); n++; }
      no[t0] = P.length / 3; P.push(x0 + (i + sx / n) * h, y0 + (j + sy / n) * h, z0 + (k + sz / n) * h);
    }
    const dort = (a, b, c, d, t) => { if (a < 0 || b < 0 || c < 0 || d < 0) return; if (t) ind.push(a, c, b, a, d, c); else ind.push(a, b, c, a, c, d); };
    for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
      const o = v[I(i, j, k)] < 0;
      if (o !== v[I(i + 1, j, k)] < 0) dort(no[I(i, j, k)], no[I(i, j - 1, k)], no[I(i, j - 1, k - 1)], no[I(i, j, k - 1)], !o);
      if (o !== v[I(i, j + 1, k)] < 0) dort(no[I(i, j, k)], no[I(i, j, k - 1)], no[I(i - 1, j, k - 1)], no[I(i - 1, j, k)], !o);
      if (o !== v[I(i, j, k + 1)] < 0) dort(no[I(i, j, k)], no[I(i - 1, j, k)], no[I(i - 1, j - 1, k)], no[I(i, j - 1, k)], !o);
    }
    const N = P.length / 3, nor = new Float32Array(N * 3), col = new Float32Array(N * 3), bol = new Float32Array(N), si = new Uint8Array(N * 4), sw = new Float32Array(N * 4), pos = new Float32Array(P), dd = new Float64Array(p.length), e = h * .35;
    for (let i = 0; i < N; i++) {
      let a = pos[i * 3], b = pos[i * 3 + 1], c = pos[i * 3 + 2];
      L = blok[floor((a - x0) / h / B) + bx * (floor((b - y0) / h / B) + bly * floor((c - z0) / h / B))] || p;
      const k1 = alan(a + e, b - e, c - e), k2 = alan(a - e, b - e, c + e), k3 = alan(a - e, b + e, c - e), k4 = alan(a + e, b + e, c + e); let gx = k1 - k2 - k3 + k4, gy = -k1 - k2 + k3 + k4, gz = -k1 + k2 - k3 + k4; const gl = hypot(gx, gy, gz) || 1; gx /= gl; gy /= gl; gz /= gl;
      const kd = O.sik((k1 + k2 + k3 + k4) / 4, -h * .5, h * .5); a -= gx * kd; b -= gy * kd; c -= gz * kd;
      pos[i * 3] = a; pos[i * 3 + 1] = b; pos[i * 3 + 2] = c; nor[i * 3] = gx; nor[i * 3 + 1] = gy; nor[i * 3 + 2] = gz;
      const pn = L.length; let dm = 1e9, en = 0; for (let q = 0; q < pn; q++) { dd[q] = L[q].oy ? 1e9 : L[q].f(a, b, c); if (dd[q] < dm) { dm = dd[q]; en = q; } }
      let r = 0, g = 0, bl = 0, w = 0; for (let q = 0; q < pn; q++) { const u = dd[q] - dm < h ? exp(-(dd[q] - dm) / (h * .22)) : 0; if (u > .02) { const k = L[q].c; r += k[0] * u; g += k[1] * u; bl += k[2] * u; w += u; } }
      col[i * 3] = r / w; col[i * 3 + 1] = g / w; col[i * 3 + 2] = bl / w; bol[i] = L[en].g;
      const kw = {}; if (kemikFn) kemikFn(a, b, c, kw); else for (let q = 0; q < pn; q++) { const u = exp(-(dd[q] - dm) / .022); if (u > .01) kw[L[q].kem] = max(kw[L[q].kem] || 0, u); }
      const s = Object.entries(kw).sort((m, n) => n[1] - m[1]).slice(0, 4), tp = s.reduce((t, m) => t + m[1], 0) || 1; s.forEach((m, t) => { si[i * 4 + t] = +m[0]; sw[i * 4 + t] = m[1] / tp; });
    }
    return { pos, nor, col, bol, si, sw, ind };
  };
  /* hazır three geometrisini tek kemiğe bağlı parçaya çevirir */
  O.parca = (geo, kem, c, bolge = 0, m) => {
    if (m) geo = geo.clone().applyMatrix4(m); const n = geo.attributes.position.count, col = new Float32Array(n * 3), si = new Uint8Array(n * 4), sw = new Float32Array(n * 4);
    for (let i = 0; i < n; i++) { col.set(c, i * 3); si[i * 4] = kem; sw[i * 4] = 1; }
    return { pos: geo.attributes.position.array, nor: geo.attributes.normal.array, col, bol: new Float32Array(n).fill(bolge), si, sw, ind: geo.index ? geo.index.array : [...Array(n).keys()] };
  };
  O.parcaBirlestir = l => {
    let n = 0, m = 0; l.forEach(a => { n += a.pos.length / 3; m += a.ind.length; });
    const T = { pos: new Float32Array(n * 3), nor: new Float32Array(n * 3), col: new Float32Array(n * 3), bol: new Float32Array(n), si: new Uint8Array(n * 4), sw: new Float32Array(n * 4) }, ind = new Uint32Array(m); let o = 0, q = 0;
    l.forEach(a => { T.pos.set(a.pos, o * 3); T.nor.set(a.nor, o * 3); T.col.set(a.col, o * 3); T.bol.set(a.bol, o); T.si.set(a.si, o * 4); T.sw.set(a.sw, o * 4); for (let i = 0; i < a.ind.length; i++) ind[q++] = a.ind[i] + o; o += a.pos.length / 3; });
    const g = new THREE.BufferGeometry(); const A = (ad, d, s) => g.setAttribute(ad, new THREE.BufferAttribute(d, s));
    A('position', T.pos, 3); A('normal', T.nor, 3); A('color', T.col, 3); A('aBol', T.bol, 1); A('skinIndex', T.si, 4); A('skinWeight', T.sw, 4); g.setIndex(new THREE.BufferAttribute(ind, 1)); g.computeBoundingSphere(); return g;
  };

  /* ---------- kemik düzeni ---------- */
  const K = O.K = { kalca: 0, bel: 1, gogus: 2, boyun: 3, kafa: 4, cene: 5, ustKolL: 6, onKolL: 7, elL: 8, ustKolR: 9, onKolR: 10, elR: 11, uylukL: 12, baldirL: 13, ayakL: 14, uylukR: 15, baldirR: 16, ayakR: 17 };
  const KOL = .7;
  O.OLCU = {
    insan: { kalca: [0, .93, 0], bel: [0, .13, 0], gogus: [0, .19, 0], boyun: [0, .235, -.012], kafa: [0, .085, .01], cene: [0, .075, .012], omuz: [.178, .172, -.012], kol: .285, onkol: .255, legx: .094, legy: -.02, uyluk: .41, baldir: .4, aci: KOL },
    yaratik: { kalca: [0, 1.06, 0], bel: [0, .17, 0], gogus: [0, .25, 0], boyun: [0, .27, .02], kafa: [0, .12, .03], cene: [0, .075, .012], omuz: [.2, .2, 0], kol: .42, onkol: .44, legx: .1, legy: -.02, uyluk: .5, baldir: .48, aci: KOL },
  };
  O.kemikKur = o => {
    const b = [...Array(18)].map(() => new THREE.Bone()), ad = Object.keys(K); ad.forEach((a, i) => b[i].name = a);
    const bag = (c, p, x, y, z) => { b[p].add(b[c]); b[c].position.set(x, y, z); };
    b[0].position.set(...o.kalca); bag(1, 0, ...o.bel); bag(2, 1, ...o.gogus); bag(3, 2, ...o.boyun); bag(4, 3, ...o.kafa); bag(5, 4, ...o.cene);
    [[6, 1], [9, -1]].forEach(([i, s]) => { bag(i, 2, o.omuz[0] * s, o.omuz[1], o.omuz[2]); b[i].rotation.z = o.aci * s; bag(i + 1, i, 0, -o.kol, 0); bag(i + 2, i + 1, 0, -o.onkol, 0); });
    [[12, 1], [15, -1]].forEach(([i, s]) => { bag(i, 0, o.legx * s, o.legy, 0); bag(i + 1, i, 0, -o.uyluk, 0); bag(i + 2, i + 1, 0, -o.baldir, 0); });
    return b;
  };

  /* ---------- insan gövdesi ---------- */
  const TEN = [.72, .46, .33], KMF = [.42, .43, .3], DERI = [.045, .04, .036], HAKI = [.2, .2, .13], KOYU = [.09, .09, .07], ALTIN = [.85, .6, .18];
  const say = (n, a) => [...Array(n)].map((_, i) => a(i));
  const mat4 = (x, y, z, rx = 0, ry = 0, rz = 0, s = 1) => new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), typeof s === 'number' ? new THREE.Vector3(s, s, s) : new THREE.Vector3(...s));

  /* el: bilek (0,0,0), parmaklar -y yönünde, avuç içi s*-x yönünde */
  O.elSdf = (s, kivrim, ten, bolge, kem, eldiven) => {
    const p = [], c = ten, ek = (f, k = .008, r = c) => p.push({ f, k, c: r, g: bolge, kem });
    ek(S.elips(0, -.008, 0, .021, .034, .027), .012); ek(S.kutu(0, -.052, 0, .0125, .036, .039, .012), .016);
    ek(S.elips(-s * .008, -.045, .026, .013, .026, .014), .012);
    [.029, .0098, -.0095, -.028].forEach((z, i) => {
      let x = 0, y = -.084, a = kivrim * .55; const L = [[.036, .04, .037, .029], [.022, .026, .024, .018], [.018, .02, .019, .016]], R = [.0088, .0092, .0088, .0078][i];
      for (let t = 0; t < 3; t++) { const l = L[t][i], x2 = x - s * sin(a) * l, y2 = y - cos(a) * l; ek(S.kapsul(x, y, z, x2, y2, z * (1 + t * .02), R * (1 - t * .07), R * (.95 - t * .08)), .005); x = x2; y = y2; a += kivrim; }
    });
    ek(S.kapsul(-s * .006, -.03, .034, -s * .018, -.058, .054, .0125, .0105), .01); ek(S.kapsul(-s * .018, -.058, .054, -s * (.022 + kivrim * .012), -.084, .05 - kivrim * .012, .0102, .0085), .005);
    if (eldiven) ek(S.bant(0, .004, 0, .026, .031, .012, .004), .003, [c[0] * .7, c[1] * .7, c[2] * .7]);
    return p;
  };
  const kaydir = (l, m) => { const e = m.clone().invert().elements; return l.map(q => ({ ...q, f: ((f) => (a, b, c) => f(e[0] * a + e[4] * b + e[8] * c + e[12], e[1] * a + e[5] * b + e[9] * c + e[13], e[2] * a + e[6] * b + e[10] * c + e[14]))(q.f) })); };

  function govdeInsan(tip, ko) {
    const L = [], o = O.OLCU.insan, sx = o.omuz[0], sy = 1.422, sz = -.012, dx = sin(KOL), dy = -cos(KOL), hL = .91;
    const sivil = tip === 'terorist', pakt = tip === 'pakt', yelek = tip === 'savas' || pakt || sivil, subay = tip === 'subay';
    const C = sivil ? [.2, .17, .13] : KMF, CB = sivil ? 0 : 1, PC = sivil ? [.13, .12, .1] : KMF;
    const p = [], ek = (f, k, kem, c = C, g = CB, x = {}) => p.push({ f, k, c, g, kem, ...x }), kr = (f, g = .0035, s = 62) => S.kirisik(f, g, s);
    /* gövde */
    ek(kr(S.elips(0, 1.31, -.006, .166, .165, .116), .003, 48), .05, K.gogus);
    ek(S.kapsul(-.135, 1.418, -.018, .135, 1.418, -.018, .058), .05, K.gogus);
    ek(S.elips(0, 1.36, .055, .125, .07, .055), .04, K.gogus);
    ek(kr(S.elips(0, 1.12, 0, .15, .17, .112), .004, 70), .05, K.bel);
    ek(kr(S.bant(0, .915, -.002, .152, .114, .07, .012), .005, 40), .03, K.kalca);
    ek(S.kapsul(0, 1.43, -.02, 0, 1.5, -.012, .07, .056), .05, K.boyun, C, CB); ek(S.elips(0, .87, -.006, .1, .08, .088), .04, K.kalca, PC, CB);
    ek(S.don(S.bant(0, 1.505, -.004, .062, .064, .017, .006), 0, 1.5, 0, .2, 0, 0), .008, K.boyun); ek(S.kapsul(-.04, 1.497, .058, 0, 1.463, .07, .013), .01, K.boyun); ek(S.kapsul(.04, 1.497, .058, 0, 1.463, .07, .013), .01, K.boyun);
    [1, -1].forEach(s => {
      const l = s > 0, a = l ? 6 : 9, b = l ? 12 : 15, ex = s * (sx + dx * o.kol), ey = sy + dy * o.kol, wx = ex + s * dx * o.onkol, wy = ey + dy * o.onkol;
      ek(kr(S.kapsul(s * sx, sy, sz, ex, ey, sz, .063, .05), .0045, 75), .035, a);
      ek(kr(S.kapsul(ex, ey, sz, wx - s * dx * .02, wy - dy * .02, sz, .05, .04), .004, 90), .02, a + 1);
      ek(S.kapsul(wx - s * dx * .035, wy - dy * .035, sz, wx - s * dx * .008, wy - dy * .008, sz, .0365), .004, a + 1);
      ek(kr(S.kapsul(s * .092, .9, 0, s * .1, .5, .01, .092, .068), .005, 58), .04, b, PC, CB);
      ek(S.elips(s * .08, .93, -.05, .085, .08, .075), .04, b, PC, CB);
      ek(kr(S.kapsul(s * .1, .5, .01, s * .1, .26, -.008, .067, .062), .006, 66), .02, b + 1, PC, CB);
      ek(S.elips(s * .1, .262, -.008, .072, .042, .076), .015, b + 1, PC, CB);
      ek(S.don(S.kutu(s * .186, .68, 0, .016, .085, .066, .012), s * .186, .68, 0, 0, 0, s * .03), .008, b, PC, CB);
      ek(S.don(S.kutu(s * .19, .755, 0, .017, .022, .07, .008), s * .19, .755, 0, 0, 0, s * .03), .002, b, PC, CB);
      if (!sivil && !yelek) { ek(S.don(S.kutu(s * .074, 1.335, .112, .048, .055, .012, .008), s * .074, 1.335, .112, -.12, s * .3, 0), .006, K.gogus); ek(S.don(S.kutu(s * .074, 1.383, .112, .05, .016, .0145, .005), s * .074, 1.383, .112, -.18, s * .3, 0), .002, K.gogus); }
      if (!sivil) { ek(S.don(S.kutu(s * (sx + dx * .12) + s * .036, sy + dy * .12 + .03, sz, .01, .045, .042, .008), s * (sx + dx * .12) + s * .036, sy + dy * .12 + .03, sz, 0, 0, s * KOL), .004, a); }
      /* bot */
      const m = K.ayakL + (l ? 0 : 3), bk = b + 1, x = s * .1;
      ek(S.kapsul(x, .27, -.008, x, .1, -.006, .05, .046), .012, bk, DERI, 3);
      ek(S.elips(x, .07, .0, .047, .06, .06), .02, m, DERI, 3); ek(S.elips(x, .052, .085, .046, .042, .085), .025, m, DERI, 3); ek(S.elips(x, .05, .135, .043, .036, .045), .015, m, DERI, 3);
      ek(S.kutu(x, .014, .055, .047, .014, .13, .012), .003, m, [.03, .028, .026], 0); ek(S.kutu(x, .02, -.05, .042, .022, .034, .008), .003, m, [.03, .028, .026], 0);
    });
    if (!sivil) { ek(S.bant(0, 1.352, .0, .03, .112, .1, .004), .001, K.gogus, C, CB); }
    /* kemer */
    ek(S.bant(0, 1.02, -.001, .158, .12, .02, .004), .003, K.bel, sivil ? [.12, .07, .03] : KOYU, 3);
    ek(S.kutu(0, 1.02, .124, .026, .02, .006, .004), .002, K.bel, [.35, .32, .24], 4);
    if (yelek) {
      const V = pakt ? [.13, .14, .15] : sivil ? [.24, .2, .11] : [.23, .23, .15], V2 = V.map(a => a * .72), V3 = V.map(a => a * .9);
      if (!sivil) {
        ek(S.don(S.kutu(0, 1.29, .108, .124, .128, .024, .016), 0, 1.29, .108, -.06, 0, 0), .008, K.gogus, V, 5); ek(S.kutu(0, 1.29, -.125, .135, .16, .028, .02), .02, K.gogus, V, 5);
        ek(S.bant(0, 1.2, 0, .172, .128, .07, .008), .012, K.gogus, V2, 5);
        [1, -1].forEach(s => { ek(S.kapsul(s * .095, 1.4, .105, s * .1, 1.485, -.02, .02), .008, K.gogus, V, 5); ek(S.kapsul(s * .1, 1.485, -.02, s * .095, 1.42, -.12, .02), .008, K.gogus, V, 5); });
        ek(S.kutu(0, 1.375, .143, .1, .02, .006, .003), .002, K.gogus, V2, 5);
      } else { ek(S.don(S.bant(0, 1.24, 0, .176, .13, .035, .007), 0, 1.24, 0, 0, 0, 0), .008, K.gogus, V, 5);[1, -1].forEach(s => ek(S.kapsul(s * .08, 1.27, .118, s * .1, 1.47, -.01, .012), .006, K.gogus, V, 5)); }
      [-.088, 0, .088].forEach(x => { ek(S.don(S.kutu(x, 1.2, .152 - abs(x) * .16, .0365, .06, .025, .006), x, 1.2, .152, 0, x * 1.6, 0), .0015, K.gogus, V3, 5); ek(S.don(S.kutu(x, 1.252, .156 - abs(x) * .16, .039, .017, .0275, .005), x, 1.252, .156, 0, x * 1.6, 0), .001, K.gogus, V2, 5); });
      if (!sivil) { ek(S.kutu(-.165, 1.18, .02, .025, .06, .045, .01), .004, K.gogus, V2, 5); ek(S.kutu(.165, 1.2, .02, .024, .075, .03, .008), .004, K.gogus, KOYU, 5); ek(S.kutu(0, 1.27, -.17, .09, .1, .03, .018), .01, K.gogus, V2, 5); }
      if (tip !== 'terorist') [1, -1].forEach(s => ek(S.elips(s * .102, .5, .062, .052, .07, .03), .006, s > 0 ? K.baldirL : K.baldirR, V2, 5));
    }
    L.push(O.agOlustur(p, [-.64, -.02, -.24, .64, 1.56, .24], .0165 * ko));
    /* eller */
    [1, -1].forEach(s => {
      const wx = s * (sx + dx * (o.kol + o.onkol)), wy = sy + dy * (o.kol + o.onkol), k = s > 0 ? K.elL : K.elR;
      const m = mat4(wx, wy, sz, 0, 0, s * KOL);
      L.push(O.agOlustur(kaydir(O.elSdf(s, .42, (yelek && !sivil) ? [.1, .1, .08] : TEN, (yelek && !sivil) ? 5 : 2, k, yelek && !sivil), m), [min(wx - .02 * s, wx + .16 * s) - .05, wy - .19, -.09, max(wx - .02 * s, wx + .16 * s) + .05, wy + .06, .09], .0062 * ko));
    });
    const kut = (x, y, z, w, h, d, kem, c, g = 0, rx = 0, ry = 0, rz = 0) => L.push(O.parca(new THREE.BoxGeometry(w, h, d), kem, c, g, mat4(x, y, z, rx, ry, rz)));
    if (ko < 1.5) {
      /* bot bağcıkları, tokalar */
      [1, -1].forEach(s => { for (let i = 0; i < 5; i++) kut(s * .1, .1 + i * .032, .056 - i * .0035 + (i ? 0 : .012), .05, .005, .006, s > 0 ? K.baldirL : K.baldirR, [.12, .11, .09], 0, -.3, 0, (i % 2 ? .22 : -.22)); });
      if (yelek && !sivil) { L.push(O.parca(new THREE.CylinderGeometry(.003, .004, .2, 6), K.gogus, [.02, .02, .02], 0, mat4(.168, 1.37, .02, 0, 0, -.06))); kut(-.1, 1.4, .135, .014, .05, .012, K.gogus, [.03, .03, .03], 0, -.2); }
    }
    if (subay) [1, -1].forEach(s => {
      kut(s * .128, 1.469, -.016, .09, .008, .048, K.gogus, KOYU, 0, 0, 0, -s * .4);
      const yildiz = new THREE.Shape(); say(10, i => { const r = i % 2 ? .0048 : .0115, a = i * PI / 5; yildiz[i ? 'lineTo' : 'moveTo'](sin(a) * r, cos(a) * r); });
      const g = new THREE.ExtrudeGeometry(yildiz, { depth: .003, bevelEnabled: false });
      [-.028, 0, .028].forEach(q => L.push(O.parca(g, K.gogus, ALTIN, 4, mat4(s * (.128 + q), 1.4745 - q * .42, -.016, -PI / 2, -s * .4, 0))));
    });
    return O.parcaBirlestir(L);
  }

  /* ---------- kafa ---------- */
  O.GOZ = [.0318, 1.6735, .0712];
  const KAFALAR = O.KAFALAR = {
    /* cene genişliği, burun, elmacık, yüz uzunluğu, bıyık, sakal hacmi, saç */
    memo: { ce: 1.12, bu: 1.05, el: 1.15, yz: .98, biyik: 0 }, yusuf: { ce: .94, bu: 1.3, el: .92, yz: 1.05, biyik: 0 }, baris: { ce: .92, bu: .9, el: .95, yz: 1.0, biyik: 0, gozluk: 1 },
    hasan: { ce: 1.06, bu: 1.12, el: 1.1, yz: 1.03, biyik: 1 }, yuzbasi: { ce: 1.1, bu: 1.1, el: 1.02, yz: 1.04, biyik: 1.1 }, bascavus: { ce: 1.22, bu: 1.2, el: 1.2, yz: 1, biyik: 1.7 },
    elif: { ce: .82, bu: .78, el: 1.0, yz: .96, biyik: 0, kadin: 1 }, albay: { ce: .98, bu: 1.05, el: .85, yz: 1.09, biyik: .6 }, pusi: { ce: 1, bu: 1, el: 1, yz: 1, biyik: 0, pusi: 1 }, maske: { ce: 1, bu: .9, el: 1, yz: 1, biyik: 0, maske: 1 },
  };
  const cenePay = (y, z) => O.yumusak(1.6125, 1.6095, y) * O.yumusak(-.005, .035, z) * O.yumusak(1.53, 1.565, y);
  function kafaInsan(ad, ko) {
    const q = KAFALAR[ad], L = [], p = [], SA = [.05, .035, .025], ek = (f, k, c = TEN, g = 2, x = {}) => p.push({ f, k, c, g, kem: K.kafa, ...x }), zy = (q.yz - 1) * .05;
    ek(S.elips(0, 1.705, -.014, .0745, .089, .092), .03); ek(S.elips(0, 1.652, .022, .0595, .085, .061), .03);
    ek(S.elips(0, 1.604 - zy, .03, .0465 * q.ce, .034, .05), .03); ek(S.kure(0, 1.581 - zy, .068, .0165 + .002 * q.ce), .025);
    [1, -1].forEach(s => {
      ek(S.kapsul(s * .058 * q.ce, 1.632, -.002, s * .03 * q.ce, 1.59 - zy, .052, .02, .014), .03);
      ek(S.elips(s * .042, 1.65, .053, .021, .015 * q.el, .02), .03);
      ek(S.kapsul(s * .012, 1.692, .083, s * .045, 1.694, .064, .0085, .0095), .016);
      ek(S.elips(s * .0755, 1.663, -.004, .0085, .029, .0165), .006); ek(S.elips(s * .0815, 1.664, .001, .006, .02, .0095), .004, TEN, 2, { oy: 1 });
      ek(S.elips(s * .021, 1.628, .076, .013, .016, .012), .016);
      ek(S.elips(s * .0318, 1.674, .0945, .019, .0125, .019), .011, TEN, 2, { oy: 1 }); ek(S.elips(s * .0318, 1.6735, .0712, .0149, .0195, .0125), .004);
    });
    ek(S.kapsul(0, 1.686, .083, 0, 1.6455, .104, .0072 * q.bu, .0098 * q.bu), .013); ek(S.kure(0, 1.642, .1035, .0098 * q.bu), .008);
    [1, -1].forEach(s => { ek(S.kure(s * .0112 * q.bu, 1.6395, .0955, .0076 * q.bu), .006); ek(S.kure(s * .0066, 1.632, .101, .0036), .002, [.2, .08, .06], 2, { oy: 1 }); });
    const d = q.kadin ? 1.18 : 1;[1, -1].forEach(s => ek(S.kapsul(s * .003, 1.6166, .086, s * .021, 1.6124, .0745, .0056 * d, .0028), .006)); ek(S.kapsul(-.011, 1.606, .0832, .011, 1.606, .0832, .0064 * d), .009);
    
    ek(S.kapsul(0, 1.63, -.024, 0, 1.45, -.022, .046, .05), .03);
    ek(S.kapsul(0, 1.55, .031, 0, 1.53, .03, .009), .02);
    if (q.biyik) { const b = q.biyik;[1, -1].forEach(s => ek(S.kapsul(s * .003, 1.6262, .0945, s * .022, 1.6205, .0805, .0058 + .0016 * b, .0042 + .0016 * b), .006)); }
    if (q.kadin) { ek(S.elips(0, 1.713, -.02, .0785, .0885, .0915), .004, [.07, .035, .02], 6); ek(S.kure(0, 1.67, -.125, .036), .015, [.07, .035, .02], 6); }
    if (q.pusi) { const c = [.36, .32, .27]; ek(S.kirisik(S.elips(0, 1.612, .02, .077, .046, .092), .0022, 160), .012, c, 7); ek(S.kirisik(S.bant(0, 1.545, .002, .078, .082, .024, .014), .004, 110), .02, c, 7); ek(S.kirisik(S.elips(0, 1.737, -.014, .086, .067, .103), .0028, 130), .006, c, 7); ek(S.elips(-.06, 1.5, .05, .03, .06, .02), .02, c, 7); }
    if (q.maske) { const c = [.035, .037, .042]; ek(S.elips(0, 1.6, .018, .07, .062, .09), .012, c, 7); ek(S.elips(0, 1.705, -.014, .08, .093, .098), .006, c, 7); }
    L.push(O.agOlustur(p, [-.11, 1.445, -.175, .11, 1.835, .135], .0052 * ko, (a, b, c, w) => {
      const t = O.yumusak(1.5, 1.575, b), j = cenePay(b + zy * .5, c); w[K.boyun] = 1 - t; w[K.kafa] = t * (1 - j); w[K.cene] = t * j;
    }));
    /* gözlük */
    if (q.gozluk) {
      const c = [.03, .03, .03];[1, -1].forEach(s => { L.push(O.parca(new THREE.TorusGeometry(.0205, .0016, 6, 22), K.kafa, c, 4, mat4(s * .0325, 1.6715, .099, 0, s * .14, 0, [1.12, .92, 1]))); L.push(O.parca(new THREE.CylinderGeometry(.0013, .0013, .105, 5), K.kafa, c, 4, mat4(s * .067, 1.676, .05, PI / 2 - .05, 0, s * .16))); });
      L.push(O.parca(new THREE.CylinderGeometry(.0014, .0014, .02, 5), K.kafa, c, 4, mat4(0, 1.6745, .101, 0, 0, PI / 2)));
    }
    return O.parcaBirlestir(L);
  }

  /* ---------- yaratık ---------- */
  function govdeYaratik(ko) {
    const o = O.OLCU.yaratik, p = [], T = [.36, .32, .28], ko2 = [.17, .12, .1], ek = (f, k, kem, c = T, g = 8, x = {}) => p.push({ f, k, c, g, kem, ...x });
    const by = 1.06, gy = by + .17 + .25, dx = sin(KOL), dy = -cos(KOL), sy = gy + .2;
    ek(S.elips(0, gy + .06, -.01, .165, .2, .115), .04, K.gogus); ek(S.kapsul(-.16, gy + .19, -.01, .16, gy + .19, -.01, .045), .05, K.gogus);
    ek(S.kapsul(0, by + .1, -.02, 0, gy - .05, -.015, .075, .09), .06, K.bel); ek(S.elips(0, by - .01, -.01, .125, .09, .085), .05, K.kalca);
    for (let i = 0; i < 7; i++) { ek(S.kure(0, by + .06 + i * .095, -.115 + abs(i - 4) * .008, .019), .02, i < 2 ? K.kalca : i < 4 ? K.bel : K.gogus, ko2); }
    for (let i = 0; i < 5; i++)[1, -1].forEach(s => ek(S.don(S.bant(s * .012, gy - .06 + i * .052, .004, .15 - abs(i - 2) * .008, .115, .004, .007), 0, gy, 0, -.28, 0, s * .08), .012, K.gogus, [.42, .37, .32]));
    ek(S.elips(0, by + .22, .1, .085, .1, .06), .05, K.bel, T, 8, { oy: 1 });
    ek(S.kapsul(0, gy + .2, 0, 0, gy + .36, .035, .045, .04), .04, K.boyun);[1, -1].forEach(s => ek(S.kapsul(s * .02, gy + .22, .05, s * .03, gy + .37, .05, .009), .012, K.boyun));
    [1, -1].forEach(s => {
      const l = s > 0, a = l ? 6 : 9, b = l ? 12 : 15, X = s * .2, ex = X + s * dx * o.kol, ey = sy + dy * o.kol, wx = ex + s * dx * o.onkol, wy = ey + dy * o.onkol;
      ek(S.kapsul(X, sy, 0, ex, ey, 0, .046, .03), .04, a); ek(S.kure(ex, ey, -.004, .037), .02, a + 1); ek(S.kapsul(ex, ey, 0, wx, wy, 0, .036, .021), .02, a + 1);
      ek(S.elips(X + s * dx * .16, sy + dy * .16, .012, .035, .08, .035), .04, a);
      /* uzun pençeli el */
      const hx = wx + s * dx * .06, hy = wy + dy * .06; ek(S.elips(hx, hy, 0, .03, .045, .045), .02, a + 2);
      [.036, .012, -.013, -.036].forEach((z, i) => { let qx = hx + s * dx * .03, qy = hy + dy * .03, qa = KOL; for (let t = 0; t < 3; t++) { const ln = .075 - t * .008, n1 = qx + s * sin(qa) * ln, n2 = qy - cos(qa) * ln; ek(S.kapsul(qx, qy, z * (1 + t * .35), n1, n2, z * (1.35 + t * .35), t === 2 ? .008 : .0095, t === 2 ? .0025 : .009), .006, a + 2, t === 2 ? [.08, .06, .05] : T); qx = n1; qy = n2; qa -= .3; } });
      ek(S.kapsul(hx, hy, .035, hx - s * .01, hy - .1, .085, .011, .004), .012, a + 2);
      const lx = s * .1, ky = by - .02 - o.uyluk, ay = ky - o.baldir;
      ek(S.kapsul(lx, by - .02, 0, lx, ky, 0, .07, .042), .04, b); ek(S.kure(lx, ky, .012, .046), .02, b + 1); ek(S.kapsul(lx, ky, 0, lx, ay, 0, .042, .025), .02, b + 1); ek(S.elips(lx, ky - .13, -.022, .036, .1, .035), .03, b + 1);
      ek(S.elips(lx, ay - .02, .06, .038, .028, .1), .025, b + 2);[-.022, 0, .022].forEach(q => ek(S.kapsul(lx + q, ay - .03, .13, lx + q * 1.6, ay - .045, .19, .011, .003), .01, b + 2, [.1, .08, .07]));
      /* yırtık üniforma artıkları */
      ek(S.kirisik(S.kapsul(lx, by - .02, 0, lx, ky + .06, 0, .088, .066), .014, 55), .01, b, KMF, 1);
    });
    ek(S.kirisik(S.bant(0, by + .01, 0, .13, .098, .06, .012), .014, 60), .02, K.kalca, KMF, 1);
    ek(S.don(S.kirisik(S.elips(-.12, gy + .14, 0, .12, .12, .125), .014, 50), -.12, gy + .14, 0, 0, 0, .3), .008, K.gogus, KMF, 1);
    const L = [O.agOlustur(p, [-1, -.03, -.24, 1, 1.9, .26], .0185 * ko)];
    /* kafa: gerilmiş insan yüzü */
    const h = [], B = [0, gy + .27 + .12, .05], e2 = (f, k, c = T, g = 8, x = {}) => h.push({ f, k, c, g, kem: K.kafa, ...x }), Y = B[1] + .09;
    e2(S.elips(0, Y + .035, 0.02, .08, .1, .1), .03); e2(S.elips(0, Y - .03, .05, .058, .1, .06), .03); e2(S.kapsul(-.05, Y + .02, .088, .05, Y + .02, .088, .012), .02);
    [1, -1].forEach(s => { e2(S.elips(s * .034, Y - .005, .112, .024, .021, .03), .012, [.05, .03, .03], 8, { oy: 1 }); e2(S.elips(s * .05, Y - .035, .07, .016, .02, .02), .015); e2(S.elips(s * .05, Y - .075, .06, .02, .04, .035), .02, T, 8, { oy: 1 }); });
    e2(S.kapsul(0, Y, .1, 0, Y - .035, .108, .006, .008), .012); e2(S.elips(0, Y - .083, .1, .042, .026, .05), .01, [.12, .03, .03], 8, { oy: 1 });
    e2(S.elips(0, Y - .118, .058, .044, .03, .056), .03, T, 8, { kem: K.cene }); e2(S.kapsul(0, Y - .1, -.01, 0, Y - .26, -.02, .045, .045), .04, T, 8, { kem: K.boyun });
    L.push(O.agOlustur(h, [-.13, Y - .29, -.13, .13, Y + .16, .17], .0062 * ko, (a, b, c, w) => { const j = O.yumusak(Y - .078, Y - .09, b) * O.yumusak(-.01, .035, c), t = O.yumusak(Y - .22, Y - .13, b); w[K.boyun] = 1 - t; w[K.kafa] = t * (1 - j); w[K.cene] = t * j; }));
    for (let i = 0; i < 11; i++) { const a = (i - 5) * .24, z = .058 + cos(a) * .044, x = sin(a) * .042; const g = new THREE.ConeGeometry(.0036, .024 + (i % 3) * .005, 5); L.push(O.parca(g, K.kafa, [.75, .68, .5], 4, mat4(x, Y - .072, z, PI, 0, 0))); L.push(O.parca(g, K.cene, [.75, .68, .5], 4, mat4(x * .94, Y - .098, z - .004))); }
    O.OLCU.yaratik.goz = [.034, Y - .004, .092];
    return O.parcaBirlestir(L);
  }

  const bellek = {};
  const KG = O.ayar.kalite ? [1, 1.55, 2.45] : [1.45, 2, 2.8], KK = O.ayar.kalite ? [1, 1.55, 2.4] : [1.3, 1.9, 2.7];
  O.geoGovde = (tip, lod = 0) => { const k = tip + lod, q = KG[lod]; return bellek[k] || (bellek[k] = tip === 'yaratik' ? govdeYaratik(q) : govdeInsan(tip, q)); };
  O.geoKafa = (ad, lod = 0) => { const k = 'k' + ad + lod, q = KK[lod]; return bellek[k] || (bellek[k] = kafaInsan(ad, q)); };

  /* ayrıntı kademelerini tek geometride arka arkaya dizer: userData.lod = [[başlangıç, adet], ...] */
  O.geoLod = (tur, ad) => {
    const k = 'L' + tur + ad; if (bellek[k]) return bellek[k]; const l = [0, 1, 2].map(i => tur === 'govde' ? O.geoGovde(ad, i) : O.geoKafa(ad, i)), g = new THREE.BufferGeometry(), n = l.reduce((t, q) => t + q.attributes.position.count, 0), m = l.reduce((t, q) => t + q.index.count, 0);
    for (const a in l[0].attributes) { const b = l[0].attributes[a], d = new b.array.constructor(n * b.itemSize); let o = 0; l.forEach(q => { d.set(q.attributes[a].array, o); o += q.attributes[a].array.length; }); g.setAttribute(a, new THREE.BufferAttribute(d, b.itemSize, b.normalized)); }
    const ix = new Uint32Array(m), L = []; let o = 0, v = 0; l.forEach(q => { const x = q.index.array; for (let i = 0; i < x.length; i++) ix[o + i] = x[i] + v; L.push([o, x.length]); o += x.length; v += q.attributes.position.count; }); g.setIndex(new THREE.BufferAttribute(ix, 1)); g.userData.lod = L; for (let i = 0; i < 3; i++) delete bellek[(tur === 'govde' ? '' : 'k') + ad + i]; return bellek[k] = g;
  };

  /* ---------- şapkalar ---------- */
  O.geoSapka = tip => {
    const k = 's' + tip; if (bellek[k]) return bellek[k]; const p = [], ek = (f, kk, c, g, x = {}) => p.push({ f, k: kk, c, g, kem: 0, ...x }); let kt = [-.16, 1.66, -.16, .16, 1.87, .19], h = .0062;
    if (tip === 'bere' || tip === 'bereK') {
      const c = tip === 'bere' ? [.03, .09, .26] : [.26, .02, .045];
      ek(S.don(S.bant(0, 1.744, -.012, .078, .096, .006, .003), 0, 1.744, 0, .08, 0, 0), .002, [.02, .02, .022], 3);
      ek(S.don(S.elips(0, 1.765, -.012, .083, .03, .1), 0, 1.76, 0, .08, 0, .05), .02, c, 7); ek(S.don(S.elips(-.026, 1.784, -.014, .096, .024, .104), -.02, 1.784, 0, .1, 0, .26), .03, c, 7); ek(S.elips(-.088, 1.752, .0, .03, .022, .066), .03, c, 7);
    } else if (tip === 'kep') {
      ek(S.bant(0, 1.758, -.012, .08, .097, .02, .004), .01, KMF, 1); ek(S.elips(0, 1.776, -.014, .081, .027, .098), .012, KMF, 1);
      ek(S.don(S.elips(0, 1.742, .118, .066, .0055, .066), 0, 1.742, .1, .2, 0, 0), .006, KMF, 1); kt[5] = .2;
    } else if (tip === 'migfer' || tip === 'migferP') {
      const c = tip === 'migfer' ? KMF : [.13, .14, .15], g = tip === 'migfer' ? 1 : 5;
      ek(S.elips(0, 1.73, -.008, .106, .1, .123), .01, c, g); ek(S.kutu(0, 1.6, 0, .2, .112, .1, .01), .008, c, g, { oy: 1 }); ek(S.kutu(0, 1.6, .13, .2, .124, .1, .01), .008, c, g, { oy: 1 }); ek(S.elips(0, 1.725, -.008, .092, .092, .109), .004, c, g, { oy: 1 });
      ek(S.don(S.bant(0, 1.752, -.008, .106, .124, .009, .002), 0, 1.752, 0, -.03, 0, 0), .002, KOYU, 5); ek(S.kutu(0, 1.775, .107, .017, .015, .012, .003), .002, [.03, .03, .03], 0);
      [1, -1].forEach(s => { ek(S.kapsul(s * .094, 1.71, .01, s * .07, 1.6, .035, .0045), .002, KOYU, 5); ek(S.kutu(s * .1, 1.7, -.01, .008, .026, .03, .006), .003, c, g); }); ek(S.kapsul(-.07, 1.6, .035, 0, 1.566, .06, .0045), .002, KOYU, 5); ek(S.kapsul(.07, 1.6, .035, 0, 1.566, .06, .0045), .002, KOYU, 5);
      kt = [-.14, 1.55, -.15, .14, 1.85, .15]; h = .0068;
    }
    const PL = [O.agOlustur(p, kt, h)]; if (tip[0] === 'b') { PL.push(O.parca(new THREE.CylinderGeometry(.0125, .0125, .004, 20), 0, ALTIN, 4, mat4(.03, 1.774, .088, 1.15, .3, 0))); const yz = new THREE.TorusGeometry(.009, .0014, 6, 20, 4.6); PL.push(O.parca(yz, 0, [1, .82, .4], 4, mat4(.0302, 1.7745, .0905, -.42, .3, .9))); }
    const g = O.parcaBirlestir(PL); g.deleteAttribute('skinIndex'); g.deleteAttribute('skinWeight'); return bellek[k] = g;
  };

  /* ---------- beden malzemesi: dijital kamuflaj, ten boyama, kumaş dokusu ---------- */
  O.KAMUF = { tsk: [0x8d8763, 0x5b6340, 0xb0a27a, 0x3f3b2a], pakt: [0x6c757c, 0x4a535a, 0x929ba0, 0x2d3338] };
  let gur3; const gurDoku = () => { if (gur3) return gur3; const d = new Uint8Array(32768), r = O.rastgele(77); for (let i = 0; i < d.length; i++) d[i] = r() * 256; gur3 = new THREE.Data3DTexture(d, 32, 32, 32); gur3.format = THREE.RedFormat; gur3.type = THREE.UnsignedByteType; gur3.minFilter = gur3.magFilter = THREE.LinearFilter; gur3.wrapS = gur3.wrapT = gur3.wrapR = THREE.RepeatWrapping; gur3.unpackAlignment = 1; gur3.needsUpdate = true; return gur3; };
  O.bedenMalzeme = (q = {}) => {
    const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .86, metalness: 0 });
    const cl = h => new THREE.Color(h), k = O.KAMUF[q.kamuf || 'tsk'];
    const u = m.userData.u = { uGur: { value: gurDoku() }, uTen: { value: cl(q.ten || 0xffffff) }, uSac: { value: cl(q.sac || 0x1c1410) }, uSakal: { value: q.sakal ?? .35 }, uKadin: { value: q.kadin ? 1 : 0 }, uK1: { value: cl(k[0]) }, uK2: { value: cl(k[1]) }, uK3: { value: cl(k[2]) }, uK4: { value: cl(k[3]) }, uYas: { value: q.yas || 0 }, uBiyik: { value: (O.KAFALAR[q.kafa] || {}).biyik || 0 }, uKir: { value: q.kir || 0 }, uCuru: { value: 0 }, uTon: { value: cl(q.ton || 0xffffff) } };
    m.onBeforeCompile = s => {
      Object.assign(s.uniforms, u);
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float aBol; flat varying float vBol; varying vec3 vP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvBol=aBol; vP=position;');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
flat varying float vBol; varying vec3 vP; uniform vec3 uTen,uSac,uK1,uK2,uK3,uK4,uTon; uniform float uBiyik,uSakal,uKadin,uYas,uKir,uCuru;
/* gürültü 3B dokudan okunur: sekiz karma yerine tek örnekleme */
uniform mediump sampler3D uGur; float n3(vec3 x){ vec3 i=floor(x),f=x-i; f=f*f*(3.-2.*f); return texture(uGur,(i+f+.5)/32.).r; }`)
        .replace('#include <color_fragment>', `
vec3 taban=vColor.rgb; float bol=floor(vBol+.5); float puruz=.88, met=0.; 
if(bol==1.){ vec3 q=(floor(vP/.0085)+.5)*.0085; float a=n3(q*vec3(17.,9.,15.)+3.)*.7+n3(q*45.)*.3, b=n3(q*vec3(15.,10.,19.)+31.)*.7+n3(q*52.+9.)*.3, c=n3(q*vec3(24.,14.,22.)+57.)*.65+n3(q*60.)*.35;
  taban=uK1; if(a>.53)taban=uK2; if(b>.6)taban=uK3; if(c>.655)taban=uK4; taban*=uTon;
  float dk=sin(vP.x*2100.+vP.z*1500.)*sin(vP.y*2300.); taban*=.93+.07*dk; taban*=.8+.4*n3(vP*24.); }
else if(bol==2.||bol==6.){ vec3 p=vP; float ax=abs(p.x);
  if(bol==2.){ taban*=uTen*vec3(.81,.725,.665); taban*=.92+.16*n3(p*70.); taban=mix(taban,taban*vec3(1.1,.84,.8),.5*(smoothstep(.03,.0,length(p-vec3(sign(p.x)*.045,1.645,.06)))+smoothstep(.02,.0,length(p-vec3(0.,1.643,.106))))); }
  else taban=uSac*(.7+.6*n3(p*vec3(500.,60.,500.))); puruz=.58;
  if(p.y>1.55&&bol==2.){
    float sak=smoothstep(1.648,1.628,p.y+smoothstep(.02,.07,ax)*-.012)*smoothstep(-.035,.02,p.z)*smoothstep(1.535,1.565,p.y); sak*=1.-smoothstep(.006,.0,abs(p.y-1.6115))*smoothstep(.026,.02,ax);
    taban=mix(taban,taban*vec3(.5,.5,.55),sak*uSakal*(.55+.6*n3(p*520.)));
    float cz=mix(1.648,1.748,smoothstep(.014,.06,p.z)); cz=mix(cz,1.615,smoothstep(-.02,-.07,p.z)); float sc=smoothstep(cz-.006,cz+.01,p.y+.006*n3(p*170.)); sc*=1.-smoothstep(.071,.077,ax)*smoothstep(1.7,1.69,p.y);
    taban=mix(taban,uSac*(.6+.7*n3(p*vec3(420.,120.,420.))),sc*.93);
    float ke=1.7005-6.*(ax-.031)*(ax-.031)+(uKadin*.003); float kas=smoothstep(.0064-.0032*uKadin,.0024,abs(p.y-ke+.002))*smoothstep(.0115,.0155,ax)*smoothstep(.0505,.044,ax)*step(.03,p.z); taban=mix(taban,uSac*.8,kas*(.6+.4*n3(p*vec3(700.,200.,700.))));
    float dy=p.y-1.6112, dg=smoothstep(.0245,.0195,ax)*step(.06,p.z), dst=smoothstep(.0105*(1.-ax/.034),.0052*(1.-ax/.034),abs(dy)); taban=mix(taban,taban*mix(vec3(.88,.6,.56),vec3(.92,.45,.45),uKadin),dg*dst); taban*=1.-.72*dg*smoothstep(.0014,.0002,abs(dy-.0004));
    if(uBiyik>0.){ float bw=.0035*uBiyik, my=1.6245-ax*ax*9.; float bm=smoothstep(.0052+bw,.0032+bw,abs(p.y-my-.0005))*smoothstep(.0255+bw,.0225+bw,ax)*step(.062,p.z); taban=mix(taban,uSac*(.6+.9*n3(p*vec3(900.,120.,500.))),bm); }
    vec2 gz=vec2(ax-.0318,p.y-1.6735); taban*=1.-.3*smoothstep(.02,.012,length(gz*vec2(.9,1.35)))*step(.05,p.z);
    taban=mix(taban,taban*.72,uYas*smoothstep(.0012,.0,abs(fract((p.y-1.708)*110.)-.5)*.009)*step(1.712,p.y)*step(.055,p.z)*smoothstep(.045,.02,ax)); }
  taban=mix(taban,vec3(dot(taban,vec3(.33)))*vec3(.8,.86,.8),uCuru); }
else if(bol==3.){ puruz=.38+.25*n3(vP*55.); taban*=.8+.5*n3(vP*40.); }
else if(bol==4.){ met=.85; puruz=.33; }
else if(bol==5.){ taban*=(.86+.14*sin(vP.x*1700.)*sin(vP.y*1700.))*(.8+.35*n3(vP*30.)); float ml=abs(fract(vP.y*38.)-.5); taban*=1.-.34*smoothstep(.42,.47,ml)*step(1.1,vP.y); taban*=1.-.2*smoothstep(.45,.49,abs(fract(vP.x*26.)-.5))*step(1.1,vP.y)*smoothstep(.36,.3,ml); }
else if(bol==7.){ taban*=.84+.3*n3(vP*vec3(240.,240.,240.)); puruz=.97; }
else if(bol==8.){ float d=n3(vP*22.),e=n3(vP*vec3(90.,30.,90.)); taban*=.6+.65*d; taban=mix(taban,vec3(.2,.035,.03),smoothstep(.62,.78,n3(vP*13.+4.))*.75); taban=mix(taban,vec3(.12,.1,.13),smoothstep(.57,.6,e)*.5); puruz=.42; }
if(uKir>0.){ float k=smoothstep(.42,.72,n3(vP*9.)+.25*n3(vP*60.)+uKir*.3-.25-vP.y*.06); taban=mix(taban,vec3(.17,.12,.08),k*uKir*.85); }
diffuseColor.rgb*=taban*(bol==1.?1.:1.);`)
        .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=puruz;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=met;');
    };
    m.customProgramCacheKey = () => 'beden'; return m;
  };
}
