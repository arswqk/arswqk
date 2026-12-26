// Carpisma, isin, yol alani
import { D } from './dunya.js';
import { kis } from './cekirdek.js';
export const dinamik = new Set();      // {x0,z0,x1,z1,y0,y1,acik}
let sabit = [], daire = [];
export function fizikKur() {
  sabit = D.engel.map(e => e.length === 7 ? { cx: e[0], cz: e[1], hx: e[2], hz: e[3], c: Math.cos(e[4]), s: Math.sin(e[4]), y0: e[5], y1: e[6] } : { x0: e[0], z0: e[1], x1: e[2], z1: e[3], y0: e[4], y1: e[5] }); daire = D.kart.filter(k => k[0] === 'daire').map(k => ({ x: k[1], z: k[2], r: k[3], y0: k[4], y1: k[5] }));
}
function* hepsi() { yield* sabit; for (const d of dinamik) if (!d.acik) yield d; }
function itKutu(p, r, b) {
  if (b.c !== undefined) { const dx = p.x - b.cx, dz = p.z - b.cz, lx = dx * b.c - dz * b.s, lz = dx * b.s + dz * b.c, q = itDik(lx, lz, r, -b.hx, -b.hz, b.hx, b.hz); if (!q) return false; p.x = b.cx + q[0] * b.c + q[1] * b.s; p.z = b.cz - q[0] * b.s + q[1] * b.c; return true; }
  const q = itDik(p.x, p.z, r, b.x0, b.z0, b.x1, b.z1); if (!q) return false; p.x = q[0]; p.z = q[1]; return true;
}
function itDik(x, z, r, x0, z0, x1, z1) {
  const cx = kis(x, x0, x1), cz = kis(z, z0, z1), dx = x - cx, dz = z - cz, d2 = dx * dx + dz * dz; if (d2 >= r * r) return null;
  if (d2 > 1e-9) { const d = Math.sqrt(d2), k = r / d; return [cx + dx * k, cz + dz * k]; }
  const a = x - x0, b = x1 - x, c = z - z0, e = z1 - z, m = Math.min(a, b, c, e); return m === a ? [x0 - r, z] : m === b ? [x1 + r, z] : m === c ? [x, z0 - r] : [x, z1 + r];
}
export function it(p, r, boy, taban = 0) {
  let c = false; for (let k = 0; k < 3; k++) { let d = false; for (const b of hepsi()) if (b.y0 < taban + boy && b.y1 > taban + .32) d = itKutu(p, r, b) || d; for (const q of daire) if (q.y0 < boy && q.y1 > .3) { const dx = p.x - q.x, dz = p.z - q.z, u = Math.hypot(dx, dz); if (u < q.r + r) { const f = (q.r + r) / (u || 1); p.x = q.x + dx * f; p.z = q.z + dz * f; d = true; } } if (!d) break; c = true; } return c;
}
export function dolu(x, z, r, boy = 1.6, L = null) { const p = { x, z }; for (const b of L || hepsi()) if (b.y0 < boy && b.y1 > .32 && itKutu({ x: p.x, z: p.z }, r, b)) return true; for (const q of daire) if (q.y1 > .3 && Math.hypot(x - q.x, z - q.z) < q.r + r) return true; return false; }
export function isin(o, dx, dy, dz, mx = 40) {
  let t = mx; for (const b of hepsi()) {
    let ox = o.x, oz = o.z, x = dx, z = dz, x0 = b.x0, x1 = b.x1, z0 = b.z0, z1 = b.z1; if (b.c !== undefined) { const u = o.x - b.cx, v = o.z - b.cz; ox = u * b.c - v * b.s; oz = u * b.s + v * b.c; x = dx * b.c - dz * b.s; z = dx * b.s + dz * b.c; x0 = -b.hx; x1 = b.hx; z0 = -b.hz; z1 = b.hz; }
    let a = 0, e = t; const L = [[ox, x, x0, x1], [o.y, dy, b.y0, b.y1], [oz, z, z0, z1]]; let ok = true; for (const [p, d, q0, q1] of L) { if (Math.abs(d) < 1e-7) { if (p < q0 || p > q1) { ok = false; break; } } else { let u = (q0 - p) / d, v = (q1 - p) / d; if (u > v) [u, v] = [v, u]; a = Math.max(a, u); e = Math.min(e, v); if (a > e) { ok = false; break; } } } if (ok && a < t && a > 0) t = a;
  } return t;
}
export function gorur(a, b, pay = .2) { const dx = b.x - a.x, dy = b.y - a.y, dz = b.z - a.z, d = Math.hypot(dx, dy, dz) || 1; return isin(a, dx / d, dy / d, dz / d, d) >= d - pay; }
// ---- yol alani
const H = .4;
class Ag {
  constructor(x0, z0, x1, z1) { Object.assign(this, { x0, z0, nx: Math.ceil((x1 - x0) / H), nz: Math.ceil((z1 - z0) / H) }); this.kur(); }
  kur() { // kutulari 4 m'lik gozlere dagitip yalniz yakindakileri sina
    const Q = 4, ax = Math.ceil(this.nx * H / Q), az = Math.ceil(this.nz * H / Q), g = Array.from({ length: ax * az }, () => []); this.b = new Uint8Array(this.nx * this.nz);
    for (const b of hepsi()) { let x0 = b.x0, x1 = b.x1, z0 = b.z0, z1 = b.z1; if (b.c !== undefined) { const u = Math.hypot(b.hx, b.hz); x0 = b.cx - u; x1 = b.cx + u; z0 = b.cz - u; z1 = b.cz + u; } const i0 = Math.max(0, Math.floor((x0 - .5 - this.x0) / Q)), i1 = Math.min(ax - 1, Math.floor((x1 + .5 - this.x0) / Q)), j0 = Math.max(0, Math.floor((z0 - .5 - this.z0) / Q)), j1 = Math.min(az - 1, Math.floor((z1 + .5 - this.z0) / Q)); for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) g[j * ax + i].push(b); }
    for (let j = 0; j < this.nz; j++) for (let i = 0; i < this.nx; i++) if (dolu(this.x0 + (i + .5) * H, this.z0 + (j + .5) * H, .4, 1.6, g[Math.floor(j * H / Q) * ax + Math.floor(i * H / Q)])) this.b[j * this.nx + i] = 1; this.surum = (this.surum || 0) + 1;
  }
  h(x, z) { const i = Math.floor((x - this.x0) / H), j = Math.floor((z - this.z0) / H); return i < 0 || j < 0 || i >= this.nx || j >= this.nz ? -1 : j * this.nx + i; }
  bos(k) { if (k < 0) return -1; if (!this.b[k]) return k; const i0 = k % this.nx, j0 = (k / this.nx) | 0; for (let r = 1; r < 12; r++) { let e = 1e9, q = -1; for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const a = i0 + i, c = j0 + j; if (a < 0 || c < 0 || a >= this.nx || c >= this.nz || this.b[c * this.nx + a]) continue; const d = i * i + j * j; if (d < e) { e = d; q = c * this.nx + a; } } if (q >= 0) return q; } return -1; }
  alan(x, z) {
    const s = this.bos(this.h(x, z)), n = this.nx * this.nz, d = new Uint16Array(n).fill(65535); if (s < 0) return d; const q = new Int32Array(n * 2); let a = 0, b = 0; q[b++] = s; d[s] = 0; const nx = this.nx, K = [1, -1, nx, -nx]; while (a < b) { const c = q[a++], e = d[c] + 1, i = c % nx; for (const k of K) { const m = c + k; if (m < 0 || m >= n || (k === 1 && i === nx - 1) || (k === -1 && i === 0) || this.b[m] || d[m] <= e) continue; d[m] = e; q[b++] = m; } } return d;
  }
  duz(ax, az, bx, bz) { const u = Math.hypot(bx - ax, bz - az), n = Math.ceil(u / .2); for (let i = 1; i <= n; i++) { const k = this.h(ax + (bx - ax) * i / n, az + (bz - az) * i / n); if (k < 0 || this.b[k]) return false; } return true; }
  yol(d, x, z) { // sonraki nokta
    let k = this.bos(this.h(x, z)); if (k < 0 || d[k] === 65535) return null; let iyi = null; const nx = this.nx; for (let s = 0; s < 34 && d[k] > 0; s++) { let m = k, e = d[k]; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]]) { const q = k + a + b * nx; if (q < 0 || q >= d.length || d[q] === 65535) continue; if (a && b && (this.b[k + a] || this.b[k + b * nx])) continue; if (d[q] < e) { e = d[q]; m = q; } } if (m === k) break; k = m; const px = this.x0 + (k % nx + .5) * H, pz = this.z0 + (((k / nx) | 0) + .5) * H; if (s < 2 || this.duz(x, z, px, pz)) iyi = { x: px, z: pz, u: d[k] }; else break; } return iyi;
  }
}
export let ag = null; let agAd = ''; const BOLGE = { avm: [-56.4, -34, 62.4, 51.2], akv: [-20.4, -126.4, 65.6, -31.6], cek: [100.4, -18.8, 190.8, 18.8] };
export function agSec(ad) { if (agAd !== ad || !ag) { agAd = ad; ag = new Ag(...BOLGE[ad]); } return ag; }
export function agYenile() { ag?.kur(); }
