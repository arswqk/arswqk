'use strict';
/* Çekirdek: matematik, gürültü, ayarlar, girdi, senaryo bekleme sistemi. Her şey O altında yaşar. */
const O = window.O = { dt: 0.016, zaman: 0, gercek: 0, hazir: false };

/* ---------- matematik ---------- */
O.sik = (v, a, b) => v < a ? a : v > b ? b : v;
O.ara = (a, b, t) => a + (b - a) * t;
O.yumusak = (a, b, v) => { const t = O.sik((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
O.sonum = (a, b, hiz, dt) => a + (b - a) * (1 - Math.exp(-hiz * dt));
O.aciFark = (a, b) => { let d = (b - a) % (Math.PI * 2); if (d > Math.PI) d -= Math.PI * 2; if (d < -Math.PI) d += Math.PI * 2; return d; };
O.rastgele = tohum => { let s = tohum >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
O.r = Math.random;
O.sec = a => a[(Math.random() * a.length) | 0];
/* olasılıklara göre sıra numarası */
O.agirlikli = w => { let t = 0; for (const x of w) t += x; t *= Math.random(); for (let i = 0; i < w.length; i++) if ((t -= w[i]) < 0) return i; return w.length - 1; };
O.aralik = (a, b) => a + Math.random() * (b - a);
O.karistir = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = (Math.random() * (i + 1)) | 0;[a[i], a[j]] = [a[j], a[i]]; } return a; };

const hash = (x, y, z) => { let h = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(z, 1274126177); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
/* p verilirse gürültü p periyoduyla döşenir (doku üretimi için) */
O.gur2 = (x, y, p, s = 0) => {
  let xi = Math.floor(x), yi = Math.floor(y); const fx = x - xi, fy = y - yi;
  const u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy);
  let x1 = xi + 1, y1 = yi + 1;
  if (p) { xi = ((xi % p) + p) % p; yi = ((yi % p) + p) % p; x1 = ((x1 % p) + p) % p; y1 = ((y1 % p) + p) % p; }
  const a = hash(xi, yi, s), b = hash(x1, yi, s), c = hash(xi, y1, s), d = hash(x1, y1, s);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
};
O.fbm = (x, y, okt = 4, p = 0, s = 0) => { let t = 0, g = .5, n = 0; for (let i = 0; i < okt; i++) { t += g * O.gur2(x, y, p, s + i * 17); n += g; g *= .5; x *= 2; y *= 2; if (p) p *= 2; } return t / n; };

/* ---------- ayarlar / kayıt ---------- */
O.dokunmatik = matchMedia('(pointer:coarse)').matches || /[?&]dokun/.test(location.search);
const oku = (k, y) => { try { const v = JSON.parse(localStorage.getItem('dogucephesi.' + k)); return v == null ? y : v; } catch { return y; } };
O.yaz = (k, v) => { try { localStorage.setItem('dogucephesi.' + k, JSON.stringify(v)); } catch { } };
O.oku = oku;
O.ayar = Object.assign({ kalite: O.dokunmatik ? 0 : 2, hassas: 1, ses: .8, muzik: .7, konusma: false, tersY: false, zorluk: 1, dugme: 1, saydam: .85, rehber: true, kan: false, kose: !O.dokunmatik, yayin: true, sakin: matchMedia('(prefers-reduced-motion: reduce)').matches }, oku('ayar', {}));
O.ayarUygula = () => { O.azHareket = O.ayar.sakin; const k = document.documentElement.style; k.setProperty('--d', Math.round(42 * O.ayar.dugme) + 'px'); k.setProperty('--dg', O.ayar.saydam); }; O.ayarUygula();
O.ayarYaz = () => { O.yaz('ayar', O.ayar); O.ayarUygula(); };

/* ---------- senaryo: await edilebilir koşullar ---------- */
const bekleyen = new Set();
O.IPTAL = { iptal: true };
O.kosul = f => new Promise((ok, red) => bekleyen.add({ f, ok, red }));
O.bekle = sn => { let t = 0; return O.kosul(() => (t += O.dt * (O.hizli || 1)) >= sn); };
O.bekleyenGuncelle = () => { for (const b of [...bekleyen]) { if (!bekleyen.has(b)) continue; let r; try { r = b.f(); } catch (e) { bekleyen.delete(b); b.red(e); continue; } if (r) { bekleyen.delete(b); b.ok(r); } } };
O.senaryoIptal = () => { const k = [...bekleyen]; bekleyen.clear(); k.forEach(b => b.red(O.IPTAL)); };

/* ---------- girdi ---------- */
const G = O.giris = { x: 0, z: 0, bx: 0, by: 0, ates: false, nisan: false, kos: false, tus: {}, yeni: {}, kilit: false, surukle: false };
/* sorulan tuşlar kaydedilir: dokunmatik düğme yalnız oyun o tuşu beklerken görünür */
O.istek = {}; O.basildi = k => { O.istek[k] = O.gercek; if (G.yeni[k]) { G.yeni[k] = 0; return true; } return false; };
O.bas = k => { G.yeni[k] = 1; };
const ESLEME = { KeyE: 'kullan', KeyF: 'fener', KeyR: 'sarjor', KeyG: 'bomba', KeyC: 'comel', ControlLeft: 'comel', KeyZ: 'yat', KeyX: 'yat', Space: 'zipla', KeyH: 'ilkyardim', KeyJ: 'defter', Tab: 'defter', KeyN: 'gazete', KeyM: 'harita', Escape: 'dur', KeyP: 'dur', Enter: 'kullan', Digit1: 's1', Digit2: 's2', Digit3: 's3', Digit4: 's4', Digit5: 's5', KeyQ: 'silah', ArrowUp: 'yukari', ArrowDown: 'asagi', KeyW: 'yukari', KeyS: 'asagi', KeyT: 'kisayol' };
addEventListener('keydown', e => {
  if (e.target.tagName === 'INPUT') return;
  if (['Tab', 'Space', 'ArrowUp', 'ArrowDown'].includes(e.code)) e.preventDefault();
  if (!e.repeat && ESLEME[e.code]) O.bas(ESLEME[e.code]);
  G.tus[e.code] = 1;
});
addEventListener('keyup', e => { G.tus[e.code] = 0; });
addEventListener('blur', () => { G.tus = {}; G.ates = G.nisan = G.el = false; });
/* basılı tutulan el: klavyede E, dokunmatikte el düğmesi ya da yazının kendisi */
O.elBasili = () => !!(G.el || G.tus.KeyE || G.tus.Enter); for (const o of ['pointerup', 'pointercancel']) addEventListener(o, e => { if (e.pointerId === G.elNo) G.el = false; }, true);

O.girisKur = tuval => {
  document.addEventListener('pointerlockchange', () => {
    G.kilit = document.pointerLockElement === tuval; if (G.kilit) { basarisiz = 0; if (O.ui && O.ui.acik) { document.exitPointerLock(); return; } }
    if (!G.kilit) { G.ates = false; G.nisan = false; if (O.kilitDustu) O.kilitDustu(); }
  });
  /* tarayıcı Escape'ten hemen sonraki kilit isteğini reddeder; tek redde vazgeçme, ama çerçeve hiç izin vermiyorsa kilitsiz bakışa geç */
  let basarisiz = 0; const olmadi = h => { if (/sandbox|support/i.test(String(h && (h.name + ' ' + h.message)))) basarisiz = 9; if (++basarisiz >= 4) G.kilitYok = true; else if (O.oyunda && O.ui && !O.ui.acik) O.ui.ipucu('Fareyle bakmak için ekrana tıkla', 4); };
  O.kilitle = () => {
    if (O.dokunmatik || G.kilit || G.kilitYok || (O.ui && O.ui.acik)) return;
    try { const p = tuval.requestPointerLock(); if (p && p.catch) p.catch(olmadi); } catch (h) { olmadi(h); }
  };
  O.kilitAc = () => { if (document.pointerLockElement) document.exitPointerLock(); };
  tuval.addEventListener('mousedown', e => {
    if (O.dokunmatik) return;
    if (!G.kilit && !G.kilitYok) { O.kilitle(); return; }
    if (e.button === 0) { G.ates = true; O.bas('tik'); } if (e.button === 2) { G.nisan = true; }
    if (G.kilitYok) G.surukle = true;
  });
  addEventListener('mouseup', e => { if (e.button === 0) G.ates = false; if (e.button === 2) G.nisan = false; G.surukle = false; });
  tuval.addEventListener('contextmenu', e => e.preventDefault());
  addEventListener('mousemove', e => {
    /* imleç kilidi verilmeyen çerçevelerde basılı tutmadan da bakış çalışır */
    if (G.kilit || (G.kilitYok && e.target === tuval)) { G.bx += O.sik(e.movementX, -160, 160); G.by += O.sik(e.movementY, -160, 160); }
    G.kenar = G.kilitYok && e.target === tuval ? (e.clientX > innerWidth * .94 ? 1 : e.clientX < innerWidth * .06 ? -1 : 0) : 0;
  });
  addEventListener('wheel', e => { if (G.kilit || G.kilitYok) O.bas(e.deltaY > 0 ? 'asagi' : 'yukari'); }, { passive: true });

  /* dokunmatik */
  const jz = document.getElementById('cubuk'), jt = document.getElementById('cubukTopu');
  const tap = {}; let jid = null, jx = 0, jy = 0, lid = null, lx = 0, ly = 0;
  tuval.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse') return;
    if (e.clientX < innerWidth * .42 && jid === null) { jid = e.pointerId; jx = e.clientX; jy = e.clientY; jz.style.left = jx + 'px'; jz.style.top = jy + 'px'; jz.classList.add('acik'); }
    else if (lid === null) { lid = e.pointerId; lx = e.clientX; ly = e.clientY; }
    tap[e.pointerId] = [e.clientX, e.clientY, e.timeStamp];
    try { tuval.setPointerCapture(e.pointerId); } catch { }
  });
  tuval.addEventListener('pointermove', e => {
    if (e.pointerId === jid) {
      let dx = (e.clientX - jx) / 52, dy = (e.clientY - jy) / 52; const u = Math.hypot(dx, dy); if (u > 1) { dx /= u; dy /= u; }
      G.jx = dx; G.jz = dy; G.jkos = u > 1.55; jt.style.transform = `translate(${dx * 38}px,${dy * 38}px)`;
    } else if (e.pointerId === lid) { G.bx += (e.clientX - lx) * 2.4; G.by += (e.clientY - ly) * 2.4; lx = e.clientX; ly = e.clientY; }
  });
  const birak = e => {
    /* kısa dokunuş konuşmayı geçer */
    const d = tap[e.pointerId]; delete tap[e.pointerId]; if (d && e.type === 'pointerup' && e.timeStamp - d[2] < 240 && Math.hypot(e.clientX - d[0], e.clientY - d[1]) < 12) O.bas('dokun');
    if (e.pointerId === jid) { jid = null; G.jx = G.jz = 0; G.jkos = false; jz.classList.remove('acik'); jt.style.transform = ''; }
    if (e.pointerId === lid) lid = null;
  };
  tuval.addEventListener('pointerup', birak); tuval.addEventListener('pointercancel', birak);
  const el = document.getElementById('etki'); el.addEventListener('pointerdown', e => { if (e.pointerType === 'mouse') return; e.preventDefault(); O.bas('kullan'); G.el = true; G.elNo = e.pointerId; }); for (const e of [el, document.getElementById('dokunma')]) e.addEventListener('contextmenu', h => h.preventDefault());
  document.querySelectorAll('#dokunma [data-t]').forEach(b => {
    const t = b.dataset.t;
    b.addEventListener('pointerdown', e => {
      e.preventDefault(); e.stopPropagation(); b.classList.add('bas');
      if (t === 'ates') { G.ates = true; O.bas('tik'); lid = null; b.setPointerCapture(e.pointerId); b._x = e.clientX; b._y = e.clientY; }
      else if (t === 'nisan') { G.nisan = !G.nisan; b.classList.toggle('secili', G.nisan); }
      else { O.bas(t); if (t === 'kullan') { G.el = true; G.elNo = e.pointerId; } }
    });
    b.addEventListener('pointermove', e => { if (t === 'ates' && G.ates && b._x != null) { G.bx += (e.clientX - b._x) * 2; G.by += (e.clientY - b._y) * 2; b._x = e.clientX; b._y = e.clientY; } });
    const son = () => { b.classList.remove('bas'); if (t === 'ates') { G.ates = false; b._x = null; } };
    b.addEventListener('pointerup', son); b.addEventListener('pointercancel', son);
  });
};
O.girisOku = () => {
  const t = G.tus;
  G.x = (t.KeyD || t.ArrowRight ? 1 : 0) - (t.KeyA || t.ArrowLeft ? 1 : 0) + (G.jx || 0);
  G.z = (t.KeyS || t.ArrowDown ? 1 : 0) - (t.KeyW || t.ArrowUp ? 1 : 0) + (G.jz || 0);
  G.kos = !!(t.ShiftLeft || t.ShiftRight || G.jkos);
};
