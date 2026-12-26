// Cok oyunculu baglanti. Herkes yalniz kendi durumunu yayar; ayni arayuzu uc yol saglar: claude.ai odasi, sunucu.mjs (WebSocket), ayni tarayicinin sekmeleri
// Baglanti: { ben, koy(yama), esler() -> [[kimlik, durum]], ayril(), koptu }
const SURE = 4500; // bu kadar ms ses gelmeyen es dusmus sayilir (sekme ve sunucu yollari)
const kimlik = () => Math.random().toString(36).slice(2, 10);
let oda = null, odaD = 'bekle';
export const odaHazir = (async () => { // null donmesi bir dakikayi bulabilir; menu bunu beklemez
  try { oda = window.claude?.use ? await window.claude.use('room') : null; } catch { oda = null; } odaD = oda ? 'var' : 'yok'; return oda;
})();
export const yol = () => odaD === 'var' ? 'oda' : odaD === 'bekle' && window.claude ? 'bekle' : sunucuVar ? 'sunucu' : 'sekme';
let sunucuVar = false; export const sunucuBak = (async () => { if (window.claude) return false; try { const r = await fetch('oda-var', { cache: 'no-store' }); sunucuVar = r.ok && (await r.text()).trim() === 'hollowgrin'; } catch { sunucuVar = false; } return sunucuVar; })();

async function odadan(ad) {
  const n = await oda.join('hg-' + ad); let L = n.peers || [], kopuk = false; const b = [n.onPeers(l => { L = l; }), n.onConnection?.(c => { kopuk = c === false || c === 'disconnected' || c?.connected === false; })]; let ben = null;
  return {
    get ben() { return ben ?? (ben = L.find(p => p.sameTab)?.peer ?? null); }, get koptu() { return kopuk; },
    koy(d) { try { const s = n.presence(d); s?.catch?.(() => { }); } catch { /* dusen yayin bir sonrakiyle kapanir */ } },
    esler: () => L.filter(p => !p.sameTab && p.presence).map(p => [String(p.peer), p.presence]),
    ayril() { b.forEach(f => typeof f === 'function' && f()); try { const s = n.leave(); s?.catch?.(() => { }); } catch { /* */ } },
  };
}
// ortak: tam durumu yayan, susani dusuren basit yol
function yayin(gonder, kapat) {
  const ben = kimlik(), E = new Map(); let d = {}, kirli = true, son = 0;
  const z = setInterval(() => { const s = performance.now(); if (kirli || s - son > 1000) { kirli = false; son = s; gonder({ i: ben, d }); } for (const [k, e] of E) if (s - e.s > SURE) E.delete(k); }, 55);
  return { ben, koptu: false, al(m) { if (!m || typeof m.i !== 'string' || m.i.length > 24 || m.i === ben) return; if (m.g) E.delete(m.i); else if (m.d && typeof m.d === 'object') { if (E.size < 24 || E.has(m.i)) E.set(m.i, { d: m.d, s: performance.now() }); } }, koy(y) { d = { ...d, ...y }; kirli = true; }, esler: () => [...E].map(([k, e]) => [k, e.d]), ayril() { clearInterval(z); try { gonder({ i: ben, g: 1 }); } catch { /* */ } kapat(); } };
}
function sekmeden(ad) { const k = new BroadcastChannel('hollowgrin-' + ad), y = yayin(m => k.postMessage(m), () => setTimeout(() => k.close(), 50)); k.onmessage = e => y.al(e.data); return y; }
async function sunucudan(ad) {
  let w = null, bitti = false; const y = yayin(m => { if (w?.readyState === 1) w.send(JSON.stringify(m)); }, () => { bitti = true; w?.close(); });
  const ac = () => new Promise((tamam, hata) => { w = new WebSocket(new URL('oda/' + ad, location.href).href.replace(/^http/, 'ws')); w.onopen = () => { y.koptu = false; y.koy({}); tamam(); }; w.onerror = () => hata(new Error('ws')); w.onmessage = e => { try { y.al(JSON.parse(e.data)); } catch { /* bozuk mesaj */ } }; w.onclose = () => { if (bitti) return; y.koptu = true; setTimeout(() => { if (!bitti) ac().catch(() => { }); }, 1500); }; }); try { await ac(); } catch (e) { y.ayril(); throw e; } return y;
}
export async function katil(ad) { const y = yol(); if (y === 'oda') return odadan(ad); await sunucuBak; return yol() === 'sunucu' ? sunucudan(ad) : sekmeden(ad); }
