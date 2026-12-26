// Klavye, fare, dokunmatik, oyun kolu
import { ayar, dokunmatik, titre } from './cekirdek.js';
export const G = { x: 0, y: 0, kos: false, egil: false, bx: 0, by: 0, basili: false, dokun: dokunmatik, kilit: false, etkin: false };
const kuyruk = []; export const al = a => { const i = kuyruk.indexOf(a); if (i < 0) return false; kuyruk.splice(i, 1); return true; }; export const at = a => { if (kuyruk.length < 8 && !kuyruk.includes(a)) kuyruk.push(a); }; export const bosalt = () => { kuyruk.length = 0; G.bx = G.by = 0; };
const tus = new Set(); let tuval, surukle = null, egilT = false, sonEl = 0; const $ = i => document.getElementById(i);
const HAR = { KeyF: 'fener', KeyQ: 'maske', KeyE: 'etk', KeyH: 'kokla', Escape: 'dur', KeyP: 'dur', Tab: 'not', KeyJ: 'not', Digit1: 'e1', Digit2: 'e2', Digit3: 'e3', Digit4: 'e4', Digit5: 's1', Digit6: 's2', Digit7: 's3', Digit8: 's4' };
export function girdiKur(tv, durum) {
  tuval = tv;
  addEventListener('keydown', e => { if (e.target.closest?.('input,select') && e.code !== 'Escape') return; if (G.etkin && ['Space', 'Tab', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(e.code)) e.preventDefault(); if (e.repeat) return; tus.add(e.code); G.dokun = false; durum(); if (HAR[e.code]) at(HAR[e.code]); if (e.code === 'KeyE' || e.code === 'Space') { G.basili = true; if (e.code === 'Space') at('etk'); } if (e.code === 'KeyC') egilT = !egilT; if (e.code === 'ShiftLeft') egilT = false; });
  addEventListener('keyup', e => { tus.delete(e.code); if (e.code === 'KeyE' || e.code === 'Space') G.basili = false; }); addEventListener('blur', () => { tus.clear(); G.basili = false; if (G.etkin) at('dur'); });
  document.addEventListener('visibilitychange', () => { if (document.hidden && G.etkin) at('dur'); });
  tv.addEventListener('mousedown', e => { if (!G.etkin) return; if (e.button === 0) { if (!G.kilit && !G.dokun) { kilitle(); surukle = { x: e.clientX, y: e.clientY, u: 0 }; } G.basili = true; if (G.kilit || G.kilitYok) at('kol'); } if (e.button === 2) at('fener'); });
  addEventListener('mouseup', () => { G.basili = false; surukle = null; }); tv.addEventListener('contextmenu', e => e.preventDefault());
  addEventListener('mousemove', e => { if (!G.etkin) return; const h = .0021 * ayar.hassas / 100; if (G.kilit) { if (Math.abs(e.movementX) < 400) { G.bx -= e.movementX * h; G.by -= e.movementY * h; } } else if (surukle) { G.bx -= (e.clientX - surukle.x) * h * 1.6; G.by -= (e.clientY - surukle.y) * h * 1.6; surukle.x = e.clientX; surukle.y = e.clientY; } });
  document.addEventListener('pointerlockchange', () => { const y = document.pointerLockElement === tv; if (G.kilit && !y && G.etkin) at('dur'); G.kilit = y; }); document.addEventListener('pointerlockerror', () => { G.kilitYok = true; });
  dokunKur(durum);
}
export function kilitle() { if (G.dokun || G.kilitYok) return; try { const s = tuval.requestPointerLock?.(); s?.catch?.(() => { G.kilitYok = true; }); if (!tuval.requestPointerLock) G.kilitYok = true; } catch { G.kilitYok = true; } }
export function birak() { try { document.exitPointerLock?.(); } catch { /* */ } }
let jid = null, jx = 0, jy = 0, bid = null, sx = 0, sy = 0, bt = 0, by_ = 0, dkos = false, degil = false; const dy = { x: 0, y: 0 };
function dokunKur(durum) {
  const al_ = $('dokun'), jo = $('joy'), jt = $('joyT');
  addEventListener('touchstart', () => { if (!G.dokun) { G.dokun = true; durum(); } }, { passive: true });
  al_.addEventListener('touchstart', e => {
    if (!G.etkin) return; e.preventDefault(); for (const t of e.changedTouches) { if (t.target.closest('button')) continue; const sol = ayar.solak ? t.clientX > innerWidth * .55 : t.clientX < innerWidth * .45; if (sol && jid === null) { jid = t.identifier; jx = t.clientX; jy = t.clientY; jo.style.left = jx + 'px'; jo.style.top = jy + 'px'; jo.classList.add('ac'); } else if (bid === null) { bid = t.identifier; sx = t.clientX; sy = t.clientY; bt = performance.now(); by_ = 0; } }
  }, { passive: false });
  al_.addEventListener('touchmove', e => {
    e.preventDefault(); for (const t of e.changedTouches) {
      if (t.identifier === jid) { let a = t.clientX - jx, b = t.clientY - jy, u = Math.hypot(a, b), m = 52; if (u > m) { a *= m / u; b *= m / u; } dy.x = a / m; dy.y = b / m; if (Math.hypot(dy.x, dy.y) < .14) dy.x = dy.y = 0; dkos = u > 78 && dy.y < -.4; jo.classList.toggle('kos', dkos || $('dKos').classList.contains('ac')); jt.style.transform = `translate(${a}px,${b}px)`; }
      else if (t.identifier === bid) { const h = .0052 * ayar.dokunHassas / 100; by_ += Math.abs(t.clientX - sx) + Math.abs(t.clientY - sy); G.bx -= (t.clientX - sx) * h; G.by -= (t.clientY - sy) * h; sx = t.clientX; sy = t.clientY; }
    }
  }, { passive: false });
  const bit = e => { for (const t of e.changedTouches) { if (t.identifier === jid) { jid = null; dy.x = dy.y = 0; dkos = false; jo.classList.remove('ac', 'kos'); jt.style.transform = ''; } else if (t.identifier === bid) { bid = null; if (by_ < 10 && performance.now() - bt < 230) at('dokunEl'); } } }; al_.addEventListener('touchend', bit); al_.addEventListener('touchcancel', bit);
  const d = (id, f, b) => { const q = $(id); q.addEventListener('touchstart', e => { e.preventDefault(); e.stopPropagation(); if (!G.etkin) return; q.classList.add('bas'); titre(8); f(); }, { passive: false }); const u = e => { e.preventDefault(); q.classList.remove('bas'); b?.(); }; q.addEventListener('touchend', u); q.addEventListener('touchcancel', u); q.addEventListener('click', () => { if (G.etkin && performance.now() - sonEl > 400) f(); }); };
  d('dEl', () => { sonEl = performance.now(); at('dokunEl'); G.basili = true; }, () => { G.basili = false; sonEl = performance.now(); }); d('dFener', () => { sonEl = performance.now(); at('fener'); }); d('dMaske', () => { sonEl = performance.now(); at('maske'); }); d('dDur', () => { sonEl = performance.now(); at('dur'); }); d('dKokla', () => { sonEl = performance.now(); at('kokla'); }); d('dDosya', () => { sonEl = performance.now(); at('not'); });
  d('dEgil', () => { sonEl = performance.now(); degil = !degil; $('dEgil').classList.toggle('ac', degil); }); d('dKos', () => { sonEl = performance.now(); $('dKos').classList.toggle('ac'); if (degil) { degil = false; $('dEgil').classList.remove('ac'); } });
}
let gpO = {};
export function girdiOku(dt) {
  let x = 0, y = 0; if (tus.has('KeyD') || tus.has('ArrowRight')) x++; if (tus.has('KeyA') || tus.has('ArrowLeft')) x--; if (tus.has('KeyW') || tus.has('ArrowUp')) y--; if (tus.has('KeyS') || tus.has('ArrowDown')) y++;
  let kos = tus.has('ShiftLeft') || tus.has('ShiftRight'), egil = egilT || tus.has('ControlLeft'); if (dy.x || dy.y) { x += dy.x; y += dy.y; } kos ||= dkos || (G.dokun && $('dKos').classList.contains('ac')); if (ayar.kosuKilit) kos = !kos; egil ||= degil;
  const gp = navigator.getGamepads?.()?.[0]; if (gp?.connected) { const z = v => Math.abs(v) < .17 ? 0 : v, b = i => gp.buttons[i]?.pressed, k = (i, a) => { if (b(i) && !gpO[i]) { at(a); G.dokun = false; } gpO[i] = b(i); }; x += z(gp.axes[0] || 0); y += z(gp.axes[1] || 0); G.bx -= z(gp.axes[2] || 0) * dt * 2.7 * ayar.hassas / 100; G.by -= z(gp.axes[3] || 0) * dt * 2 * ayar.hassas / 100; k(0, 'etk'); k(7, 'kol'); k(2, 'fener'); k(3, 'maske'); k(9, 'dur'); k(12, 'kokla'); k(8, 'not'); k(13, 'e1'); k(14, 'e2'); k(15, 'e3'); k(5, 'e4'); if (b(1) && !gpO.e) egilT = !egilT; gpO.e = b(1); kos ||= b(6) || b(10); if (b(0) || b(7)) G.basili = true; else if (gpO.b) G.basili = false; gpO.b = b(0) || b(7); }
  const u = Math.hypot(x, y); if (u > 1) { x /= u; y /= u; } G.x = x; G.y = y; G.kos = kos; G.egil = egil;
}
export const dik = () => { egilT = false; degil = false; $('dEgil').classList.remove('ac'); };
