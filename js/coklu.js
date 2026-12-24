'use strict';
/* Çok oyunculu "Ortak nöbet": dört kişiye kadar, hikâyeden ayrı.
   Sunucu yok. Herkes kendi durumunu odaya yazar, odanın sahibi düşmanları yönetir. Sahip ayrılırsa bir başkası kaldığı yerden devralır.
   Odadan gelen her değer yabancıdır: sayılar sınırlanır, yazılar düz metin olarak basılır. */
{
  const { sin, cos, min, max, hypot, atan2, PI, round, floor } = Math, V3 = THREE.Vector3, U = O.ui, E = O.E, oy = O.oy, $ = i => document.getElementById(i), ek = (t, c, y) => { const e = document.createElement(t); if (c) e.className = c; if (y != null) e.textContent = y; return e; };
  const MAKS = 4, HARF = 'ABCDEFGHJKMNPRTUVYZ2345679', TIP = ['yaratik', 'pakt', 'terorist'], EY = ['bos', 'nisan', 'comelnisan', 'saldir', 'surun', 'yarali', 'comel', 'ol'], KAFA = ['memo', 'yusuf', 'hasan', 'baris'], DOST = ['memo', 'elif', 'hasan'], DOSTYER = [[-12.4, 8], [-9, 8], [-15, 8]];
  const SOZ = ['Buraya gelin!', 'Kolla beni!', 'Mermim bitti!', 'İyi iş!'], C = O.coklu = {}, sayi = (v, a, b, d = 0) => typeof v === 'number' && isFinite(v) ? min(b, max(a, v)) : d, yazi = (v, n = 14) => typeof v === 'string' ? v.replace(/[\u0000-\u001f\u200b-\u200f\u2028-\u202e<>]/g, '').trim().slice(0, n) : '', kacta = (v, k = 10) => round(v * k);

  /* ---------- taşıma: canlı oda, yoksa aynı tarayıcının sekmeleri ---------- */
  const odaSar = r => ({ canli: true, ayrilOlay: null, yolla: p => { r.presence(p).catch(() => { }); }, kisiler: () => r.peers().filter(p => p.kind !== 'agent').map(p => ({ id: String(p.peer), ben: p.sameTab, veri: p.presence || {} })), dinle(f) { return r.onPeers(f, () => { if (this.ayrilOlay) this.ayrilOlay(); }); }, katil: async ad => odaSar(await r.join(ad)), ayril: () => r.leave && r.leave().catch(() => { }) });
  const kanalSar = ad => {
    const ben = 's' + floor(O.r() * 1e9).toString(36), K = new Map(), veri = {}, F = new Set(), ch = window.BroadcastChannel ? new BroadcastChannel('dogucephesi.' + ad) : { postMessage() { }, close() { } }; let bek = 0, bitti = false; const gonder = () => { bek = 0; if (!bitti) ch.postMessage({ id: ben, veri }); }, haber = () => F.forEach(f => f());
    ch.onmessage = e => { const m = e.data; if (!m || typeof m.id !== 'string' || m.id === ben) return; if (m.git) K.delete(m.id); else { if (!K.has(m.id)) gonder(); K.set(m.id, { id: m.id, veri: m.veri || {}, t: performance.now() }); } haber(); }; const z = setInterval(() => { gonder(); let d = 0; for (const [i, k] of K) if (performance.now() - k.t > 4500) { K.delete(i); d = 1; } if (d) haber(); }, 900); setTimeout(gonder);
    return { yolla(p) { for (const k in p) if (p[k] === null) delete veri[k]; else veri[k] = p[k]; if (!bek) bek = setTimeout(gonder, 33); haber(); }, kisiler: () => [{ id: ben, ben: true, veri }, ...K.values()], dinle(f) { F.add(f); setTimeout(f); return () => F.delete(f); }, katil: async a => kanalSar(a), ayril() { bitti = true; clearInterval(z); ch.postMessage({ id: ben, git: 1 }); setTimeout(() => ch.close(), 50); F.clear(); } };
  };
  addEventListener('pagehide', () => { if (oda) oda.ayril(); });

  /* ---------- lobi ---------- */
  let lob = null, oda = null, kod = '', benId = '', ev = false, H = null, biten = -1, birak = null, araT = 0, evYok = 0, ad = 'Kaya', mesgul = false;
  const durum = y => { $('cokluDurum').textContent = y; }, kisiler = () => oda ? oda.kisiler() : [], sahip = () => { let e = null; for (const p of kisiler()) if (p.veri.h && typeof p.veri.h === 'object' && (!e || p.id < e.id)) e = p; return e; };
  const sakin = () => kisiler().filter(p => p.veri.b && !p.veri.g).map(p => p.id).sort();
  C.lobi = async () => {
    $('coklu').classList.remove('gizli'); $('cokluAd').value = O.oku('ad', '') || ''; panel(); if (lob) return listele(); durum('Bağlanıyor...'); $('bOdaKur').disabled = true; let oldu = false; const sar = t => { if (oda) return; if (lob) lob.ayril && lob.ayril(); lob = t; oldu = true; $('bOdaKur').disabled = false; lob.dinle(listele); listele(); };
    const al = (async () => { try { const r = window.claude && window.claude.use ? await window.claude.use('room') : null; if (!r) return false; sar(odaSar(r)); return true; } catch { return false; } })(); const c = await Promise.race([al, new Promise(ok => setTimeout(() => ok(null), 9000))]); if (!c && !oldu) sar(kanalSar('lobi'));
  };
  const listele = () => {
    if (!lob || oda) return; const l = $('odaListe'), P = lob.kisiler(), A = P.filter(p => !p.ben && Array.isArray(p.veri.oda) && /^[A-Z0-9]{4}$/.test(p.veri.oda[0])); durum(lob.canli ? (P.length > 1 ? `Bağlandın. Sayfada şu an ${P.length} kişi var.` : 'Bağlandın. Sayfada şu an senden başkası yok.') : 'Canlı bağlantı bu pencerede kurulamadı. Oda kurup yapay zekâ askerlerle yine de oynayabilirsin.');
    const im = A.map(p => p.veri.oda.join()).join('|') + P.length; if (l._im === im) return; l._im = im; l.textContent = ''; if (!A.length) { l.append(ek('p', '', lob.canli ? 'Açık oda yok. Oda kur, arkadaşların bu sayfayı açıp koduyla katılsın. Sayfayı onlarla paylaşman gerekir.' : 'Açık oda yok.')); return; }
    A.slice(0, 8).forEach(p => { const [k, n, d, kim] = p.veri.oda, dolu = sayi(n, 1, 9, 1) >= MAKS, b = ek('button'); b.append(ek('span', '', `${yazi(kim) || 'Er'} odası, ${k}`), ek('small', '', `${sayi(n, 1, 9, 1)}/${MAKS} kişi${sayi(d, 0, 999) ? `, ${sayi(d, 0, 999)}. dalga` : ''}`)); b.disabled = dolu; b.onclick = () => katil(k); l.append(b); });
  };
  const adAl = () => { ad = yazi($('cokluAd').value) || 'Kaya'; O.yaz('ad', ad); $('adAlani').value = ad; };
  const gir = async (k, kur) => {
    if (mesgul || oda) return; adAl(); mesgul = true; durum(kur ? 'Oda kuruluyor...' : 'Odaya giriliyor...'); O.ses.baslat(); try { oda = await lob.katil('nobet-' + k.toLowerCase()); } catch (h) { mesgul = false; oda = null; durum(h && h.code === 'not_permitted' ? 'Bu sayfada oda açma iznin yok.' : 'Odaya bağlanılamadı. Biraz sonra yeniden dene.'); return; }
    kod = k; ev = kur; H = kur ? { n: 1, s: 0, d: 0 } : null; biten = -1; evYok = 0; oda.ayrilOlay = () => { if (oda) { const o = O.cokluda; ayril(); if (o) O.menuyeDon(); $('coklu').classList.remove('gizli'); durum('Bağlantı koptu.'); } }; oda.yolla({ b: [ad, Date.now()], ...(kur ? { h: H } : {}) });
    if (!kur) { let t = 0; while (t < 5000 && !sahip()) { await new Promise(r => setTimeout(r, 120)); t += 120; if (!oda) { mesgul = false; return; } } const n = kisiler().filter(p => !p.ben && p.veri.b).length; if (!sahip() || n >= MAKS) { ayril(); mesgul = false; durum(n >= MAKS ? 'Oda dolu.' : 'Bu kodla açık oda bulunamadı.'); return; } }
    mesgul = false; birak = oda.dinle(odaCiz); odaCiz(); panel();
  };
  const katil = k => { k = String(k).toUpperCase().replace(/[^A-Z0-9]/g, ''); if (k.length !== 4) return durum('Oda kodu dört harf ya da rakamdır.'); gir(k, false); };
  const ayril = () => { if (birak) birak(); birak = null; const o = oda; oda = null; if (o) o.ayril(); if (lob) lob.yolla({ oda: null }); ev = false; H = null; temizle(); panel(); $('odaListe')._im = null; listele(); };
  const panel = () => { $('cokluGiris').classList.toggle('gizli', !!oda); $('cokluOda').classList.toggle('gizli', !oda); $('odaKodYazi').textContent = kod; };
  const odaCiz = () => {
    if (!oda) return; const P = kisiler().filter(p => p.veri.b), s = sahip(); benId = (kisiler().find(p => p.ben) || {}).id || benId; const u = $('odaKisiler'), im = P.map(p => p.id + p.veri.b[0] + (s && s.id === p.id)).join('|'); if (u._im !== im) { u._im = im; u.textContent = ''; P.sort((a, b) => a.id < b.id ? -1 : 1).forEach(p => { const l = ek('li'); l.append(ek('b', '', yazi(p.veri.b[0]) || 'Er'), ek('span', '', [p.ben ? 'sen' : '', s && s.id === p.id ? 'oda sahibi' : ''].filter(Boolean).join(', '))); u.append(l); }); }
    $('bNobetBasla').disabled = !ev; if (!O.cokluda) durum(ev ? (P.length > 1 ? 'Herkes geldiyse başlat. Boş yerleri yapay zekâ askerler doldurur.' : 'Arkadaşların kodla katılabilir. Beklemeden de başlayabilirsin, oyun sürerken girebilirler.') : 'Oda sahibinin başlatması bekleniyor.');
    if (lob && ev) lob.yolla({ oda: [kod, P.length, H && H.s ? H.d : 0, ad] }); if (!O.oyunda && !O.cokluda && s && !s.ben) { const h = s.veri.h; if (sayi(h.s, 0, 3) > 0 && h.s < 3 && h.n !== biten) { H = null; oyna(); } }
  };
  /* sahipsiz kalan odayı en küçük kimlikli kişi devralır */
  setInterval(() => { if (!oda || O.cokluda || mesgul) return; if (sahip()) { evYok = 0; if (ev && sahip() && !sahip().ben) ev = false; } else if (++evYok > 2 && sakin()[0] === benId) { ev = true; H = { n: 1 + max(0, biten), s: 0, d: 0 }; oda.yolla({ h: H }); } odaCiz(); }, 1000);
  C.kur = () => { $('bCokluKapat').onclick = () => { if (oda) ayril(); $('coklu').classList.add('gizli'); }; $('bOdaKur').onclick = () => gir(Array.from({ length: 4 }, () => HARF[floor(O.r() * HARF.length)]).join(''), true); $('odaForm').onsubmit = e => { e.preventDefault(); katil($('odaKodu').value); }; $('bOdaCik').onclick = () => ayril(); $('bNobetBasla').onclick = () => { if (!ev) return; H = { n: (H ? H.n : 0) + 1, s: 1, d: 0, g: 0 }; oda.yolla({ h: H }); oyna(); }; };

  /* ---------- oyun ---------- */
  const A = new Map(), D = new Map(), DS = new Map(); let hazir = false, kid = 1, olayNo = 0, olaylar = [], atisN = 0, atisP = null, isab = new Map(), hasarlar = new Map(), son = { s: -1, d: -1 }, gT = 0, hT = 0, tT = 0, yT = 0, kalT = 0, evreT = 0;
  const olay = (...a) => { olaylar.push([++olayNo, ...a]); if (olaylar.length > 14) olaylar.shift(); };
  const temizle = () => { hazir = false; for (const a of A.values()) avatarSil(a); A.clear(); D.clear(); for (const k of DS.values()) { k.kukla = null; } DS.clear(); olaylar = []; atisN = 0; isab.clear(); hasarlar.clear(); son = { s: -1, d: -1 }; $('takim').textContent = ''; U.isaret(null); oy.yikik = false; $('secenek').textContent = ''; };
  const oyna = () => { $('coklu').classList.add('gizli'); temizle(); O.kilitle(); O.ortakNobet(ad, async () => { const i = max(0, sakin().indexOf(benId)); await O.nobetSahne([-13.2 + i * 1.5, 6.4, PI], false); kid = 1; if (ev) dostKur(); hazir = true; if (ev) dalgalar(H.d + 1).catch(iptal); }); };
  const iptal = h => { if (h !== O.IPTAL) console.error(h); };
  C.cik = () => { temizle(); if (!C.tut) { if (oda) ayril(); $('coklu').classList.add('gizli'); } };
  C.odayaDon = () => { C.tut = true; O.menuyeDon(); C.tut = false; $('coklu').classList.remove('gizli'); if (ev && H) { H = { n: H.n, s: 0, d: 0 }; oda.yolla({ h: H }); } if (oda) oda.yolla({ p: null, o: null }); panel(); odaCiz(); };

  /* odadaki öteki oyuncular */
  const avatarYap = (id, isim) => {
    const i = max(0, sakin().indexOf(id)), k = O.karakter({ ad: isim, rutbe: '', tip: 'savas', kafa: KAFA[i % 4], sapka: 'migfer', isim: isim.toLocaleUpperCase('tr').slice(0, 9), sakal: .1 + i * .15, takim: 'biz', silah: 'tufek', silahDur: 'capraz', boy: .98 + i * .015 }), a = { id, ad: isim, k, son: -1, can: 100, yikik: false };
    k.avatar = id; k.onemli = true; k.koy(-11, 6, PI); k.sahnede(false); k.kukla = (h, q) => { if (!ev || q.oyuncu || a.yikik || !q.kim) return; const x = hasarlar.get(id) || [0, 0, 0]; x[0] += q.kim.yaratik ? q.kim.hasarK || 17 : 8; x[1] = q.kim.x; x[2] = q.kim.z; hasarlar.set(id, x); O.efekt.kan(k.x, k.y + 1.2, k.z, false); k.sarsil = .8; };
    k.beyin = dt => { surukle(k, dt, 7.5); k.eylem = a.yikik ? 'yarali' : a.dur === 2 ? 'surun' : a.dur === 1 ? 'comelnisan' : a.nis || O.gercek - (k.atisT || -9) < 1.3 ? 'nisan' : 'bos'; }; a.et = ek('div', 'adEtiket', isim); $('hud').append(a.et);
    a.etki = O.etki({ npc: k, ad: () => `${a.ad} yaralı, kaldır`, r: 2.4, aci: .45, on: 1, istege: true, kosul: () => a.yikik && !oy.yikik, f: async () => { await O.calis('Yaralıyı kaldırıyorsun', 2.8, () => O.ses.kagit()); if (a.yikik) { olay('k', id); O.moral(3); } } }); A.set(id, a); return a;
  };
  C.oyuncular = () => [...A.values()].filter(a => a.k.ag && !a.uzak).map(a => ({ x: a.k.x, z: a.k.z, ad: a.ad }));
  const avatarSil = a => { O.etkiSil(a.etki); a.et.remove(); a.k.sil(); };
  /* ağdan gelen konuma yürüyerek yetiş */
  const surukle = (k, dt, mx) => { const h = k.ag; if (!h) return; const dx = h.x - k.x, dz = h.z - k.z, u = hypot(dx, dz); if (u > 6) k.koy(h.x, h.z, h.yon); k.hizH = u < .07 ? 0 : min(mx, u * 6.5); k.gitYon = u < .07 ? null : atan2(dx, dz); k.hedefYon = h.yon; k.nisanP = O.sonum(k.nisanP, h.eg || 0, 10, dt); };
  const atisCiz = (k, n, x, y, z, ses) => { k.atisT = O.gercek; for (let i = 0; i < min(n, 3); i++) O.bekle(i * .1).then(() => { if (!k.sag || k.gizli || !k.silahG) return; k.geri = 1; const s = k.silahG, nm = s.localToWorld(s.userData.namlu.clone()), d = new V3(x, y, z).sub(nm), L = d.length() || 1; d.multiplyScalar(1 / L); O.izEkle(nm, d, L); O.efekt.namlu(nm, d, k.uz || 0); O.ses.silah(ses, k.kok.position); }, () => { }); };
  C.ates = p => { atisN++; atisP = p; }; C.bomba = (p, v) => olay('b', ...[p.x, p.y, p.z, v.x, v.y, v.z].map(x => kacta(x, 100)));
  C.soz = i => { const d = $('secenek'); if (i != null) { olay('m', i); U.altyazi(ad, SOZ[i]); O.bekle(1.6).then(() => U.altyazi(), () => { }); d.textContent = ''; return; } if (d.firstChild) { d.textContent = ''; return; } SOZ.forEach((s, j) => { const b = ek('button', '', s); if (!O.dokunmatik) b.prepend(ek('kbd', '', j + 1)); b.onclick = () => C.soz(j); d.append(b); }); };
  const olayAl = (a, o) => {
    if (!Array.isArray(o)) return; let y = a.son; for (const e of o.slice(-14)) {
      if (!Array.isArray(e)) continue; const no = sayi(e[0], 0, 1e9, -1); if (no <= a.son) continue; y = max(y, no); if (a.son < 0) continue; const s = (i, l, k = 10) => sayi(e[i], -l * k, l * k) / k; switch (e[1]) {
        case 'a': atisCiz(a.k, sayi(e[2], 1, 6, 1), s(3, 400), s(4, 90), s(5, 400), 'tufek'); break;
        case 'b': { const v = new V3(s(5, 30, 100), s(6, 30, 100), s(7, 30, 100)); O.firlat(new V3(s(2, 400, 100), s(3, 60, 100), s(4, 400, 100)), v, { zararsiz: true }); break; }
        case 'v': if (ev) for (let i = 2; i + 1 < min(e.length, 22); i += 2) { const k = D.get(e[i]); if (k && k.sag) O.vur(k, sayi(e[i + 1], 0, 600), { kim: a.k, d: new V3(k.x - a.k.x, 0, k.z - a.k.z).normalize() }); } break;
        case 'h': if (e[2] === benId && !oy.yikik) O.hasarAl(sayi(e[3], 0, 60), new V3(s(4, 400), 1, s(5, 400)), 'Yaralandın'); break;
        case 'k': if (e[2] === benId) kalk(50, `${a.ad} seni kaldırdı`); break;
        case 'm': { const m = SOZ[sayi(e[2], 0, SOZ.length - 1)]; if (m) O.laf(a.k, m, 2); break; }
      } } a.son = max(0, y);
  };

  /* yaralanma */
  C.yikildi = () => { if (oy.yikik) return; oy.yikik = true; oy.olumsuz = oy.gorunmez = true; oy.kilit = 1; oy.durus = 'yat'; kalT = 40; C.disarida = false; O.ses.kalp(1.2); O.giris.ates = false; if (oy.oturuyor) O.kaldir(); };
  const kalk = (can, y) => { if (!oy.yikik) return; oy.yikik = false; oy.olumsuz = oy.gorunmez = false; oy.kilit = 0; oy.durus = 'ayakta'; oy.can = can; oy.sag = true; C.disarida = false; O.fx.solgun = 0; if (y) U.bildir(y, 'iyi'); evreYaz(); };

  /* yapay zekâ askerler: boş yerleri doldurur, yaralıyı kaldırır */
  const oyuncuSay = () => 1 + [...A.values()].filter(a => !a.uzak).length;
  const dostKur = () => { const n = max(0, MAKS - oyuncuSay()); DOST.forEach((id, i) => { const k = DS.get(id); if (i >= n) { if (k) { k.sahnede(false); k.beyin = null; DS.delete(id); } return; } if (k && k.sag && !k.gizli) { k.can = 300; return; } dostYap(id, i); }); };
  const dostYap = (id, i) => { delete O.durum.kayip[id]; const y = DOSTYER[i], k = O.koy(id, y[0], y[1], 0, 'nobet', { silah: 'tufek' }); k.kukla = null; O.dostBeyin(k, { can: 300 }); k.zeka = k.beyin; k.olunce = () => { U.bildir(`${O.KISI[id].ad.split(' ')[0]} vuruldu`, 'kotu'); }; DS.set(id, k); return k; };
  const kurtarma = dt => {
    const Y = []; if (oy.yikik && !C.disarida) Y.push(['', oy.p.x, oy.p.z]); for (const a of A.values()) if (a.yikik && !a.cikti && !a.uzak) Y.push([a.id, a.k.x, a.k.z]);
    for (const k of DS.values()) { if (!k.sag) continue; const h = k.kurtar && Y.find(y => y[0] === k.kurtar.id); if (k.kurtar && !h) { k.kurtar = null; k.yol = null; k.beyin = k.zeka; k.eylem = 'bos'; } if (h) { const u = hypot(k.x - h[1], k.z - h[2]); if (u > 1.7) { if (!k.yol) { k.eylem = 'bos'; k.git(h[1], h[2], { hiz: 4.6 }); } } else { k.yol = null; k.eylem = 'comel'; k.don(h[1], h[2]); if ((k.kurtar.t += dt) > 3.4) { k.kurtar.t = 0; if (h[0]) olay('k', h[0]); else kalk(50, `${k.ad.split(' ')[0]} seni kaldırdı`); } } } }
    for (const y of Y) if (![...DS.values()].some(k => k.sag && k.kurtar && k.kurtar.id === y[0])) { let en = null, eu = 1e9; for (const k of DS.values()) if (k.sag && !k.kurtar) { const u = hypot(k.x - y[1], k.z - y[2]); if (u < eu) { eu = u; en = k; } } if (en) { en.kurtar = { id: y[0], t: 0 }; en.beyin = null; en.yol = null; } }
  };

  /* düşman dalgaları: yalnız oda sahibinde çalışır */
  const dalgalar = async (d0, devam) => {
    const B = O.bekle; for (let d = d0; ; d++) {
      if (!ev) return; if (!devam) { H.s = 1; H.d = d; const kis = oyuncuSay(), n = min(30, round((3 + d * 1.4) * (.8 + .28 * kis))); for (let i = 0; i < n; i++) B(1.2 + i * 1.15).then(() => { if (!ev || D.size > 34) return; if (d % 3 === 0 && i % 2) { O.bariyerAc(true); O.dusman(d % 2 ? 'terorist' : 'pakt', 106 + O.aralik(-4, 6), O.aralik(-4, 5), { ileri: [O.aralik(28, 48), O.aralik(-8, 6)] }); } else { const a = O.aralik(-2, 2), r = O.aralik(16, 25); E.yerdenCik(-11 + sin(a) * r, O.sik(8 + cos(a) * r, -22, 50), { can: 125 + d * 13, ...(d % 4 === 0 && i === 0 ? { can: 500 + d * 40 * kis, boy: 1.4, hizK: 3.8 } : {}) }); } }, () => { }); await B(n * 1.15 + 2.4); }
      devam = false; await O.kosul(() => !ev || !O.dusmanlar().length); if (!ev) return; await B(1); if (!ev) return; H.s = 2; dostKur(); for (let i = 12; i > 0; i--) { H.g = i; await B(1); if (!ev) return; }
    } };
  const kuklaKur = k => { k.kb = dt => { surukle(k, dt, 6.5); k.eylem = EY[k.ag ? k.ag.ey : 0]; }; k.kukla = (h, q) => { if (!k.sag || !q.oyuncu) return; const p = q.p || k.kok.position; O.efekt.kan(p.x, p.y, p.z, k.yaratik); k.sarsil = .8; k.benT = O.gercek; const id = k.agId, t = (isab.get(id) || 0) + h; isab.set(id, t); q.kafa ? O.ses.kafa() : O.ses.isabet(); U.isabet((k.agCan ?? 100) - t <= 0); }; };
  /* sahiplik el değiştirince kuklalar gerçek düşmana, gerçekler kuklaya döner */
  const devral = () => { ev = true; evYok = 0; const h = C.sonH || { n: 1, s: 1, d: 1 }; H = { n: sayi(h.n, 0, 1e6, 1), s: sayi(h.s, 1, 2, 1), d: sayi(h.d, 1, 999, 1), g: sayi(h.g, 0, 20) }; for (const [id, k] of D) { k.kukla = null; k.kb = null; k.can = max(20, k.agCan || 100); if (!k.sabitY) k.beyin = k.zeka; kid = max(kid, id + 1); } DOST.forEach((id, i) => { const k = DS.get(id); if (k && k.sag && !k.gizli) { const x = k.x, z = k.z; dostYap(id, i).koy(x, z, k.yon); } }); dostKur(); dalgalar(H.d + (H.s === 2 ? 1 : 0), H.s === 1).catch(iptal); U.bildir('Nöbeti artık sen yönetiyorsun', 'iyi'); };
  const birakEv = () => { ev = false; H = null; oda.yolla({ h: null }); for (const k of D.values()) { kuklaKur(k); k.yol = null; } for (const k of DS.values()) { k.kurtar = null; k.beyin = null; k.yol = null; k.kukla = () => { }; } };
  C.gorunurluk = gizli => { if (!oda) return; if (gizli) { if (ev && sakin().length > 1) birakEv(); oda.yolla({ g: 1 }); } else oda.yolla({ g: null }); };

  const satir = k => { const y = [k.agId, TIP.indexOf(k.tip), kacta(k.x), kacta(k.z), kacta(O.aciFark(0, k.yon), 100), max(0, EY.indexOf(k.eylem)), max(1, round(k.can)), kacta(k.boy)]; if (!k.yaratik) y.push(k.atisN || 0, ...(k.atisH || [0, 0, 0]).map(v => kacta(v)), kacta(k.nisanP || 0, 100)); return y; };
  const dostSatir = (id, k) => [DOST.indexOf(id), kacta(k.x), kacta(k.z), kacta(O.aciFark(0, k.yon), 100), max(0, EY.indexOf(k.eylem)), max(0, round(k.can)), k.sag ? 1 : 0, k.atisN || 0, ...(k.atisH || [0, 0, 0]).map(v => kacta(v)), kacta(k.nisanP || 0, 100)];
  const gonder = () => {
    if (!oda) return; if (atisN) { olay('a', atisN, kacta(atisP.x), kacta(atisP.y), kacta(atisP.z)); atisN = 0; } if (isab.size) { olay('v', ...[...isab].slice(0, 10).flatMap(([i, h]) => [i, round(h)])); isab.clear(); } for (const [i, h] of hasarlar) olay('h', i, round(h[0]), kacta(h[1]), kacta(h[2])); hasarlar.clear();
    const f = (oy.yikik ? 1 : 0) | (C.disarida ? 2 : 0) | (O.giris.nisan && oy.silahta ? 4 : 0), veri = { p: [kacta(oy.p.x), kacta(oy.p.y), kacta(oy.p.z), kacta(O.aciFark(0, oy.yon + PI), 100), kacta(oy.egim, 100), { ayakta: 0, comel: 1, yat: 2 }[oy.durus], round(oy.can), f, H && ev ? H.n : (C.sonH || {}).n || 0], o: olaylar.slice() }; if (ev && H) veri.h = { n: H.n, s: H.s, d: H.d, g: H.g || 0, e: [...D.values()].filter(k => k.sag).slice(0, 36).map(satir), a: [...DS].map(([i, k]) => dostSatir(i, k)) }; oda.yolla(veri);
  };
  const evreYaz = () => { const h = ev ? H : C.sonH; if (!h) return; if (h.s === 1) U.gorev(`${h.d}. dalga`, 'Yan yana durun, birbirinizi kollayın'); else if (h.s === 2) U.gorev(`${h.d}. dalga bitti`, 'Cephaneni doldur'); };
  const bitir = d => { const r = max(d, O.oku('rekorOrtak', 0)); O.yaz('rekorOrtak', r); gonder(); biten = (ev ? H : C.sonH).n; O.senaryoIptal(); O.muzik = 'sessiz'; const kis = oyuncuSay(); U.hud(false); O.kilitAc(); U.son(`${d}. dalga`, [kis > 1 ? `${kis} kişi yan yana durdunuz. Hat burada kırıldı.` : 'Hat burada kırıldı.'], [['Durdurduğun düşman', oy.oldurme], ['En iyi ortak dalga', r]], [['Odaya dön', C.odayaDon], ['Ana menü', O.menuyeDon]]); };
  /* sahibin yazdığı dünya: düşmanlar ve askerler */
  const dunyaAl = h => {
    const G = new Set(); if (Array.isArray(h.e)) for (const y of h.e.slice(0, 40)) {
      if (!Array.isArray(y)) continue; const id = sayi(y[0], 0, 1e7, -1), tip = TIP[y[1]]; if (id < 0 || !tip) continue; G.add(id); let k = D.get(id); const x = sayi(y[2], -2500, 2500) / 10, z = sayi(y[3], -2500, 2500) / 10, ey = sayi(y[5], 0, EY.length - 1); if (!k) { const q = { boy: sayi(y[7], 8, 16, 10) / 10 }; k = tip === 'yaratik' && ey === 0 ? E.yerdenCik(x, z, q) : O.dusman(tip, x, z, q); k.agId = id; k.atisG = sayi(y[8], 0, 1e7); kuklaKur(k); D.set(id, k); }
      k.ag = { x, z, yon: sayi(y[4], -700, 700) / 100, ey, eg: sayi(y[12], -200, 200) / 100 }; k.agCan = sayi(y[6], 0, 9000, 100); if (!k.yaratik) { const n = sayi(y[8], 0, 1e7); if (n > k.atisG) { atisCiz(k, n - k.atisG, sayi(y[9], -4000, 4000) / 10, sayi(y[10], -900, 900) / 10, sayi(y[11], -4000, 4000) / 10, tip === 'terorist' ? 'ak' : 'tufek'); k.atisG = n; } } }
    for (const [id, k] of D) if (!G.has(id)) { D.delete(id); if (k.sag) { k.kukla = null; O.oldur(k, { oyuncu: O.gercek - (k.benT ?? -9) < 1 }); } }
    const V = new Set(); if (Array.isArray(h.a)) for (const y of h.a.slice(0, 3)) {
      const id = Array.isArray(y) && DOST[y[0]]; if (!id) continue; V.add(id); let k = DS.get(id); const x = sayi(y[1], -2500, 2500) / 10, z = sayi(y[2], -2500, 2500) / 10, sag = !!y[6]; if (!k || (sag && !k.sag)) { if (!sag) continue; delete O.durum.kayip[id]; k = O.koy(id, x, z, 0, 'bos', { silah: 'tufek' }); k.takim = 'biz'; k.kukla = () => { }; k.beyin = dt => { surukle(k, dt, 6.5); k.eylem = EY[k.ag.ey]; }; k.atisG = sayi(y[7], 0, 1e7); DS.set(id, k); } if (!sag && k.sag) { k.kukla = null; O.oldur(k, {}); }
      k.ag = { x, z, yon: sayi(y[3], -700, 700) / 100, ey: sayi(y[4], 0, EY.length - 1), eg: sayi(y[11], -200, 200) / 100 }; const n = sayi(y[7], 0, 1e7); if (n > k.atisG) { atisCiz(k, n - k.atisG, sayi(y[8], -4000, 4000) / 10, sayi(y[9], -900, 900) / 10, sayi(y[10], -4000, 4000) / 10, 'tufek'); k.atisG = n; } }
    for (const [id, k] of DS) if (!V.has(id)) { k.sahnede(false); k.kukla = null; k.beyin = null; DS.delete(id); }
  };
  const P = new V3();
  C.guncelle = dt => {
    if (!oda || !hazir) return; const L = kisiler(), ben = L.find(p => p.ben); if (ben) benId = ben.id;
    /* öteki oyuncular */
    const G = new Set(); for (const p of L) {
      if (p.ben || !p.veri.b || !Array.isArray(p.veri.p)) continue; if (A.size >= MAKS - 1 && !A.has(p.id)) continue; G.add(p.id); const a = A.get(p.id) || avatarYap(p.id, yazi(p.veri.b[0]) || 'Er'), y = p.veri.p; if (a.veri !== y) { const ilk = !a.veri; a.veri = y; const x = sayi(y[0], -2500, 2500) / 10, z = sayi(y[2], -2500, 2500) / 10, yon = sayi(y[3], -700, 700) / 100, f = sayi(y[7], 0, 7); a.k.ag = { x, z, yon, eg: sayi(y[4], -160, 160) / 100 }; a.dur = sayi(y[5], 0, 2); a.can = sayi(y[6], 0, 100, 100); const yk = !!(f & 1); if (yk && !a.yikik) U.bildir(`${a.ad} yere düştü, kaldır!`, 'kotu'); a.yikik = yk; a.cikti = !!(f & 2); a.nis = !!(f & 4); if (ilk) { a.k.koy(x, z, yon); a.k.sahnede(true); U.bildir(`${a.ad} nöbete katıldı`, 'iyi'); if (ev) dostKur(); } } a.uzak = !!p.veri.g; a.k.takim = a.yikik || a.uzak ? 'sivil' : 'biz'; if (a.olay !== p.veri.o) { a.olay = p.veri.o; olayAl(a, p.veri.o); if (a.son < 0) a.son = 0; } }
    for (const [id, a] of A) if (!G.has(id)) { avatarSil(a); A.delete(id); U.bildir(`${a.ad} ayrıldı`); if (ev) dostKur(); }
    /* sahip */
    const s = sahip(); if (ev && s && !s.ben && s.id < benId) { birakEv(); } if (!ev) { if (s && !s.ben) { evYok = 0; if (C._h !== s.veri.h) { C._h = s.veri.h; C.sonH = s.veri.h; dunyaAl(s.veri.h); } } else if ((evYok += dt) > 1.6 && sakin()[0] === benId) devral(); for (const k of D.values()) if (k.beyin && k.beyin !== k.kb) k.beyin = k.kb; else if (!k.beyin && !k.sabitY && k.sag) k.beyin = k.kb; }
    else { D.forEach((k, i) => { if (!k.sag || k.silindi) D.delete(i); }); for (const k of O.dusmanlar()) if (!k.agId) { k.agId = kid++; D.set(k.agId, k); } kurtarma(dt); if (H.s === 1 && H.d > 0) { const hepsi = oy.yikik && [...A.values()].every(a => a.yikik || a.uzak), dost = [...DS.values()].some(k => k.sag), cik = C.disarida && [...A.values()].every(a => a.cikti || a.uzak); if (hepsi && (!dost || cik)) H.s = 3; } }
    /* evre değişimi */
    const h = ev ? H : C.sonH; if (h && (h.s !== son.s || h.d !== son.d) && h.d > 0) { son = { s: h.s, d: h.d }; O.sonsuzDalga = h.d; evreT = 0; evreYaz(); if (h.s === 1) O.muzik = 'savas'; if (h.s === 2) { O.muzik = 'gerilim'; oy.can = min(100, oy.can + 30); kalk(60, 'Ayağa kalktın, yeni dalga geliyor'); } if (h.s === 3) return bitir(sayi(h.d, 0, 999)); }
    if (h) U.sayac(oy.yikik ? '' : h.s === 1 && D.size ? `${D.size} düşman` : h.s === 2 ? `Sonraki dalga: ${sayi(h.g, 0, 20)}` : ''); evreT += dt;
    if (oy.yikik) { O.fx.solgun = .75; if (!C.disarida) { kalT -= dt; if (O.kare % 20 === 0) U.gorev('Yaralısın, kıpırdama', ''); $('gorevAlt').textContent = `Bir arkadaşın ${Math.ceil(kalT)} saniye içinde seni kaldırabilir`; if (kalT < 0) { C.disarida = true; $('gorevAlt').textContent = 'Bu dalga bitince geri döneceksin'; } } }
    /* işaret: önce yaralı arkadaş, sonra sona kalan düşman */
    if (O.kare % 15 === 0) { const ya = [...A.values()].find(a => a.yikik && !a.cikti && !a.uzak); O.isaretYer = oy.yikik ? null : ya ? () => [ya.k.x, ya.k.y + 1.3, ya.k.z] : h && h.s === 1 && evreT > 16 && D.size && D.size < 3 ? (k => () => [k.x, k.y + 2.1, k.z])([...D.values()][0]) : h && h.s === 2 && (oy.mermi.tufek[1] < 90) ? [-8, 1.2, 1.6] : null; }
    for (let i = 0; i < 4; i++) if (O.basildi('s' + (i + 1))) C.soz(i);
    /* etiketler ve takım listesi */
    for (const a of A.values()) { P.set(a.k.x, a.k.y + (a.yikik ? 1.25 : a.dur ? 1.45 : 2.02), a.k.z).project(O.kamera); const g = P.z < 1 && Math.abs(P.x) < 1.05 && !a.uzak; a.et.style.opacity = g ? 1 : 0; if (g) a.et.style.transform = `translate(calc(${((P.x * .5 + .5) * innerWidth).toFixed(1)}px - 50%),calc(${((-P.y * .5 + .5) * innerHeight).toFixed(1)}px - 100%))`; a.et.classList.toggle('yerde', a.yikik); }
    if ((tT -= dt) < 0) { tT = .25; const t = $('takim'); while (t.children.length > A.size) t.lastChild.remove(); while (t.children.length < A.size) { const d = ek('div'); d.append(ek('span'), ek('i')); t.append(d); } let i = 0; for (const a of A.values()) { const e = t.children[i++]; e.className = a.yikik ? 'yerde' : ''; const y = a.ad + (a.uzak ? ' (uzakta)' : a.yikik ? ' yaralı' : ''); if (e.firstChild.textContent !== O.cev(y)) e.firstChild.textContent = y; e.lastChild.style.transform = `scaleX(${a.can / 100})`; } }
    if ((gT -= dt) < 0) { gT = 1 / 12; gonder(); } if ((araT -= dt) < 0) { araT = 2; odaCiz(); }
  };
  C.durum = () => ({ ev, kod, benId, hazir, A: [...A.values()].map(a => ({ id: a.id, ad: a.ad, x: a.k.x, z: a.k.z, yikik: a.yikik, can: a.can, eylem: a.k.eylem })), D: [...D.values()].map(k => [k.agId, k.tip, round(k.x), round(k.z), round(k.can)]), DS: [...DS.keys()], H: ev ? H && { ...H } : C.sonH && { n: C.sonH.n, s: C.sonH.s, d: C.sonH.d, g: C.sonH.g }, boyut: oda ? JSON.stringify((kisiler().find(p => p.ben) || {}).veri || {}).length : 0 });
}
