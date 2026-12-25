// Ayarlar, kayit, matematik, zamanlayici
import * as THREE from 'three';
export const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const kis = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const kar = (a, b, t) => a + (b - a) * t;
export const yum = (a, b, x) => { const t = kis((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const yak = (a, b, h, dt) => kar(b, a, Math.exp(-h * dt));           // kare hizindan bagimsiz yaklasma
export const rast = (a = 1, b) => b === undefined ? Math.random() * a : a + Math.random() * (b - a);
export const sec = a => a[Math.floor(Math.random() * a.length)];
export const aciFark = (a, b) => { let d = (b - a) % (Math.PI * 2); if (d > Math.PI) d -= Math.PI * 2; if (d < -Math.PI) d += Math.PI * 2; return d; };
export const dokunmatik = matchMedia('(pointer:coarse)').matches || /Android|iPhone|iPad|Mobile/i.test(navigator.userAgent);
const ANA = 'gulumse_';
export const depo = {
  al(k, v) { try { const s = localStorage.getItem(ANA + k); return s ? JSON.parse(s) : v; } catch { return v; } },
  koy(k, v) { try { localStorage.setItem(ANA + k, JSON.stringify(v)); } catch { /* gizli sekme */ } },
  sil(k) { try { localStorage.removeItem(ANA + k); } catch { /* */ } },
};
export const VARSAYILAN = {
  kalite: dokunmatik ? 1 : 2, olcek: 100, golge: dokunmatik ? 0 : 2, isilti: true, kum: true, sapma: true, toz: !dokunmatik || true, fov: dokunmatik ? 72 : 75, parlak: 100, fps: 0, fpsGoster: false, otoOlcek: true,
  ana: 90, muzik: 70, efekt: 100, konusma: 100, titresim: true,
  hassas: 100, tersY: false, dugme: 100, solak: false, kosuKilit: false, dokunHassas: 100,
  zorluk: 1, ipucu: 60, kan: true, altyazi: true, altyaziBoy: 100, nisan: true, ok: true,
  sarsinti: 100, ani: true, isikYanip: true,
};
export const ayar = Object.assign({}, VARSAYILAN, depo.al('ayar', {}));
const din = [];
export const ayarDinle = f => din.push(f);
export const ayarYaz = (k, v) => { ayar[k] = v; depo.koy('ayar', ayar); din.forEach(f => f(k, v)); };
export const KALITE = [
  { ad: 'Düşük', k: true, dpr: 1, post: false, msaa: 0, env: false },
  { ad: 'Orta', k: true, dpr: 1.3, post: true, msaa: 0, env: true },
  { ad: 'Yüksek', k: false, dpr: 1.5, post: true, msaa: 4, env: true },
  { ad: 'Ultra', k: false, dpr: 2, post: true, msaa: 4, env: true },
];
export const kalite = () => KALITE[ayar.kalite];
// sahne zamani: duraklatinca durur
const isler = [];
export const zaman = { t: 0, dt: 0 };
export const sonra = (s, f) => { const i = { t: zaman.t + s, f }; isler.push(i); return i; };
export const bekle = s => new Promise(r => sonra(s, r));
export const surec = (s, f, bit) => { const i = { b: zaman.t, s, a: f, bit }; isler.push(i); return i; };     // f(0..1)
export const iptal = i => { const k = isler.indexOf(i); if (k >= 0) isler.splice(k, 1); };
export const isTemizle = () => { isler.length = 0; };
export function isYurut() {
  for (const i of [...isler]) {
    if (i.a) { const q = kis((zaman.t - i.b) / i.s); i.a(q); if (q >= 1) { iptal(i); i.bit?.(); } }
    else if (zaman.t >= i.t) { iptal(i); i.f(); }
  }
}
export const titre = p => { if (ayar.titresim) try { navigator.vibrate?.(p); } catch { /* */ } };
