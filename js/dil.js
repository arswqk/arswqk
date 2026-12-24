'use strict';
/* Dil, bayrak ve bölge. Oyunun metni kodda Türkçedir; başka bir dil seçilince ekrana, tuvale ve sese giden her yazı sözlükten geçer.
   Sözlük js/dil/<kod>.js içindedir. {0}, {1} yer tutucudur. "~" ile başlayan ad haritadaki gerçek yerdir, ayrı tablodan çevrilir.
   Yeni dil: buraya bir BOLGE satırı, js/dil içine bir sözlük ve bir harita dosyası eklemek yeter. */
{
  const DILLER = O.DILLER = { tr: 'Türkçe', en: 'English', de: 'Deutsch' };
  const sor = new URLSearchParams(location.search).get('dil'), kayitli = O.oku('dil', null), tar = (navigator.language || 'tr').slice(0, 2).toLowerCase();
  const dil = O.dil = [sor, kayitli].find(d => d && DILLER[d]) || (O.oku('kayit', null) || O.testte ? 'tr' : DILLER[tar] ? tar : 'en'); document.documentElement.lang = dil;
  O.dilSec = d => { O.yaz('dil', d); const u = new URL(location.href); if (u.searchParams.has('dil')) { u.searchParams.delete('dil'); location.replace(u); } else location.reload(); };

  /* Kışlanın yeri: ub = taburun boylam, enlemi. cephe = kuzeyden güneye hat; dördüncü güne kadar her noktanın üçüncü sayısı kadar batıya kayar. */
  O.BOLGE = {
    tr: {
      ub: [36.25, 36.46], sirt: 'Hatay, Belen sırtı', kutu: [35.5, 35.85, 37, 37.05], ulkeKutu: [25.6, 35.6, 45, 42.3], sekme: ['Hatay', 'Türkiye'], yakin: ['İskenderun', 'Antakya'], kim: 'il', ev: 'tr',
      cephe: [[36.78, 36.98, 0], [36.62, 36.75, .1], [36.52, 36.6, .134], [36.47, 36.42, .134], [36.42, 36.25, .1], [36.3, 36.12, .05], [36.1, 36.03, .02], [35.9, 35.95, 0]], dolgu: [[35.9, 35.6], [37.3, 35.6], [37.3, 36.98]],
      sehir: [['İskenderun', 36.173, 36.587, 150], ['Antakya', 36.16, 36.2, 150], ['Belen', 36.193, 36.489, 330], ['Arsuz', 35.885, 36.413, 230], ['Samandağ', 35.97, 36.085, 230], ['Dörtyol', 36.223, 36.84, 200], ['Kırıkhan', 36.357, 36.5, 230], ['Reyhanlı', 36.567, 36.268, 230], ['Erzin', 36.2, 36.955, 330], ['Adana', 35.321, 37, 200]],
      yer: [['İskenderun Körfezi', 35.86, 36.67, 150, 'su'], ['Akdeniz', 35.45, 36.1, 220, 'su'], ['Amik Ovası', 36.42, 36.33, 300, 'yer'], ['Amanos Dağları', 36.33, 36.72, 300, 'yer'], ['Asi Nehri', 36.03, 36.13, 480, 'su']], ulkeSehir: [],
      il: { Adana: [35.32, 37], Trabzon: [39.72, 41], 'Eskişehir': [30.52, 39.78], 'İzmir': [27.14, 38.42], Kars: [43.1, 40.6], Hatay: [36.193, 36.489], Ankara: [32.86, 39.93], Antalya: [30.7, 36.89], Yozgat: [34.81, 39.82], Afyon: [30.54, 38.76], 'Çanakkale': [26.41, 40.15] },
    },
    en: {
      ub: [1.16, 51.18], sirt: 'Kent, Elham ridge', kutu: [.75, 50.95, 1.6, 51.5], ulkeKutu: [-7.5, 49.8, 2.6, 58.8], sekme: ['Kent', 'Britain'], yakin: ['Folkestone', 'Canterbury'], kim: 'pk', ev: 'biz',
      cephe: [[1.2, 51.5, 0], [1.24, 51.4, .02], [1.33, 51.3, .06], [1.36, 51.18, .07], [1.42, 51.15, .02], [1.6, 51.08, 0]], dolgu: [[1.9, 51.08], [1.9, 51.5]],
      sehir: [['Folkestone', 1.18, 51.08, 150], ['Canterbury', 1.08, 51.28, 150], ['Elham', 1.11, 51.15, 330], ['Hythe', 1.08, 51.07, 330], ['Dover', 1.31, 51.13, 200], ['Sandwich', 1.34, 51.275, 230], ['Ramsgate', 1.416, 51.335, 200], ['Margate', 1.386, 51.385, 230], ['Deal', 1.4, 51.223, 230], ['Ashford', .873, 51.146, 200], ['Whitstable', 1.025, 51.36, 230]],
      yer: [['Strait of Dover', 1.45, 51.0, 150, 'su'], ['Stour Valley', 1.2, 51.33, 300, 'yer'], ['North Downs', .98, 51.21, 300, 'yer']], ulkeSehir: [['London', -.12, 51.5], ['Manchester', -2.24, 53.48], ['Belfast', -5.93, 54.6]],
      il: { Adana: [-3.18, 51.48], Trabzon: [-2.1, 57.15], 'Eskişehir': [-1.9, 52.48], 'İzmir': [-.14, 50.82], Kars: [-4.22, 57.48], Hatay: [1.11, 51.15], Ankara: [-.12, 51.5], Antalya: [-5.54, 50.12], Yozgat: [-1.47, 53.38], Afyon: [-1.08, 53.96], 'Çanakkale': [-1.09, 50.8] },
      tabela: ['Cardiff 370 km', 'Aberdeen 970 km', 'Birmingham 310 km', 'Brighton 130 km', 'Inverness 1010 km', 'Leeds 430 km', 'London 115 km', 'Penzance 590 km', 'Sheffield 380 km', 'York 440 km'],
    },
    de: {
      ub: [13.5, 53.97], sirt: 'Vorpommern, Höhe bei Züssow', kutu: [12.9, 53.55, 14.4, 54.4], ulkeKutu: [5.6, 47.2, 15.2, 55.1], sekme: ['Region', 'Deutschland'], yakin: ['Greifswald', 'Anklam'], kim: 'pk', ev: 'biz',
      cephe: [[14.05, 54.35, .05], [13.98, 54.08, .15], [13.95, 53.95, .22], [13.95, 53.78, .2], [13.98, 53.6, .1], [14.1, 53.4, 0], [14.2, 53.1, 0]], dolgu: [[14.8, 53.1], [14.8, 54.35]],
      sehir: [['Greifswald', 13.38, 54.09, 150], ['Anklam', 13.69, 53.86, 150], ['Züssow', 13.55, 53.975, 330], ['Stralsund', 13.08, 54.31, 200], ['Wolgast', 13.77, 54.05, 230], ['Ueckermünde', 14.05, 53.74, 200], ['Pasewalk', 13.99, 53.505, 200], ['Demmin', 13.03, 53.91, 230]],
      yer: [['Greifswalder Bodden', 13.55, 54.22, 150, 'su'], ['Peenetal', 13.4, 53.87, 300, 'yer'], ['Stettiner Haff', 14.15, 53.81, 300, 'su']], ulkeSehir: [['Berlin', 13.4, 52.52], ['Frankfurt', 8.68, 50.11], ['Stuttgart', 9.18, 48.78]],
      il: { Adana: [6.96, 50.94], Trabzon: [8.58, 53.54], 'Eskişehir': [12.37, 51.34], 'İzmir': [9.99, 53.55], Kars: [11.1, 47.49], Hatay: [13.55, 53.975], Ankara: [13.4, 52.52], Antalya: [10.87, 53.96], Yozgat: [7.47, 51.51], Afyon: [11.03, 50.98], 'Çanakkale': [10.14, 54.32] },
      tabela: ['Köln 700 km', 'Bremerhaven 420 km', 'Leipzig 360 km', 'Hamburg 290 km', 'Garmisch 880 km', 'Rostock 110 km', 'Berlin 190 km', 'Travemünde 210 km', 'Dortmund 600 km', 'Erfurt 460 km'],
    },
  };
  const B = O.bolge = O.BOLGE[dil];
  O.yonler = { tr: 'K KB B GB G GD D KD', en: 'N NW W SW S SE E NE', de: 'N NW W SW S SO O NO' }[dil].split(' '); O.konusDil = { tr: 'tr-TR', en: 'en-GB', de: 'de-DE' }[dil]; O.sesDili = v => v.lang.toLowerCase().startsWith(dil);

  /* ---------- çeviri ---------- */
  const harf = /\p{L}/u, bellek = new Map(), cikan = new Set(); let kalip = null; O.SOZLUK = null; O.eksik = new Set();
  const kalipKur = () => { kalip = []; for (const k in O.SOZLUK) if (/\{\d\}/.test(k)) { const p = k.split(/\{(\d)\}/); let r = ''; const n = []; p.forEach((x, i) => { if (i % 2) { n.push(+x); r += '([\\s\\S]*?)'; } else r += x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }); kalip.push([new RegExp(`^${r}$`), n, O.SOZLUK[k], p.filter((_, i) => i % 2 === 0).join('').length]); } kalip.sort((a, b) => b[3] - a[3]); };
  const ara = s => { const S = O.SOZLUK; if (Object.hasOwn(S, s)) return S[s]; for (const [r, n, c, u] of kalip) { if (u < 2) continue; const m = r.exec(s); if (m) return c.replace(/\{(\d)\}/g, (_, i) => cev(m[n.indexOf(+i) + 1])); } const kk = s.toLocaleLowerCase('tr'); if (s.length > 2 && s === s.toLocaleUpperCase('tr')) for (const a of [kk[0].toLocaleUpperCase('tr') + kk.slice(1), kk]) if (Object.hasOwn(S, a)) return S[a].toLocaleUpperCase(dil); const kc = s[0].toLocaleLowerCase('tr') + s.slice(1); if (Object.hasOwn(S, kc)) { const c = S[kc]; return c[0].toLocaleUpperCase(dil) + c.slice(1); } const nk = /^(.*[^.!?…:])([.!?…:]+)$/s.exec(s); if (nk) { const c = ara(nk[1]); if (c != null) return c + nk[2]; } for (const a of ['\n', ': ', '. ', ', ', ' ']) if (s.includes(a)) { const p = s.split(a), c = p.map(x => x ? ara(x.trim()) : x); if (a === ' ' ? c.every((x, i) => x != null || !harf.test(p[i])) : c.some(x => x != null)) return c.map((x, i) => x ?? p[i]).join(a); } return null; };
  const cev = O.cev = s => {
    if (typeof s !== 'string' || !s) return s; if (dil === 'tr' || !O.SOZLUK) return s[0] === '~' ? s.slice(1) : s; if (!harf.test(s) || cikan.has(s)) return s; if (s[0] === '~') { const a = s.slice(1); return O.GERCEK[a] || a; }
    let c = bellek.get(s); if (c !== undefined) return c; const [, a, o, z] = /^(\s*)([\s\S]*?)(\s*)$/.exec(s), q = ara(o); if (q == null && o.length > 1) O.eksik.add(o); c = q == null ? s : a + q + z; if (bellek.size > 5000) { bellek.clear(); cikan.clear(); } bellek.set(s, c); if (q != null) cikan.add(c); return c;
  };
  O.dilKur = (sozluk, gercek) => {
    O.SOZLUK = sozluk; O.GERCEK = gercek; kalipKur(); const P = CanvasRenderingContext2D.prototype; for (const f of ['fillText', 'strokeText', 'measureText']) { const e = P[f]; P[f] = function (y, ...a) { return e.call(this, O.duz ? y : cev(y), ...a); }; }
    const OZ = ['aria-label', 'placeholder'], isle = n => { if (n.nodeType === 3) { const y = n.data, c = cev(y); if (c !== y) n.data = c; } else if (n.nodeType === 1 && !/^(SCRIPT|STYLE)$/.test(n.nodeName)) { for (const o of OZ) if (n.hasAttribute(o)) { const y = n.getAttribute(o), c = cev(y); if (c !== y) n.setAttribute(o, c); } for (const k of n.childNodes) isle(k); } };
    isle(document.documentElement); new MutationObserver(l => { for (const m of l) if (m.type === 'childList') m.addedNodes.forEach(isle); else isle(m.target); }).observe(document.documentElement, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: OZ });
  };

  /* ---------- bayraklar ---------- */
  const turk = (g, x, y, w, h) => { /* resmî oranlar: G=h, hilal dış çap 1/2G, iç çap 0.4G, yıldız çapı 1/4G */
    g.fillStyle = '#e30a17'; g.fillRect(x, y, w, h); const G = h, cy = y + h / 2, PI = Math.PI; g.fillStyle = '#fff'; g.beginPath(); g.arc(x + G * .5, cy, G * .25, 0, 7); g.fill(); g.fillStyle = '#e30a17'; g.beginPath(); g.arc(x + G * .5625, cy, G * .2, 0, 7); g.fill();
    const r = G * .125, cx = x + G * .5625 - G * .2 + G / 3 + r; g.fillStyle = '#fff'; g.beginPath(); for (let i = 0; i < 10; i++) { const a = PI + i * PI / 5, q = i % 2 ? r * .382 : r; g[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } g.fill();
  };
  const ingiliz = (g, x, y, w, h) => { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.fillStyle = '#012169'; g.fillRect(x, y, w, h); const cz = (a, b, c, d, k, r) => { g.strokeStyle = r; g.lineWidth = k; g.beginPath(); g.moveTo(a, b); g.lineTo(c, d); g.stroke(); }, X = x + w, Y = y + h, mx = x + w / 2, my = y + h / 2; cz(x, y, X, Y, h * .2, '#fff'); cz(X, y, x, Y, h * .2, '#fff');
    /* kırmızı çaprazlar kaydırılmıştır */ const n = h / 30, l = Math.hypot(w, h), ox = h / l * n, oy = w / l * n; for (const [a, b, sx, sy] of [[x, y, -ox, oy], [X, Y, ox, -oy], [X, y, -ox, -oy], [x, Y, ox, oy]]) cz(a + sx, b + sy, mx + sx, my + sy, h / 15, '#c8102e');
    g.fillStyle = '#fff'; g.fillRect(mx - h / 6, y, h / 3, h); g.fillRect(x, my - h / 6, w, h / 3); g.fillStyle = '#c8102e'; g.fillRect(mx - h / 10, y, h / 5, h); g.fillRect(x, my - h / 10, w, h / 5); g.restore(); };
  const alman = (g, x, y, w, h) => ['#000', '#dd0000', '#ffce00'].forEach((r, i) => { g.fillStyle = r; g.fillRect(x, y + h * i / 3, w, h / 3 + .5); });
  const BAYRAK = { tr: turk, en: ingiliz, de: alman }; O.bayrakCiz = (...a) => BAYRAK[dil](...a);
  O.dilMenu = () => { const u = document.getElementById('diller'); for (const d in DILLER) { const b = document.createElement('button'), c = document.createElement('canvas'); c.width = 60; c.height = 40; c.setAttribute('aria-hidden', 'true'); BAYRAK[d](c.getContext('2d'), 0, 0, 60, 40); b.type = 'button'; b.lang = d; b.append(c, '~' + DILLER[d]); if (dil === 'tr') b.lastChild.data = DILLER[d]; b.setAttribute('aria-pressed', d === dil); b.onclick = () => { if (d !== dil) O.dilSec(d); }; u.append(b); } };
  if (dil !== 'tr') document.write(`<script src="js/dil/${dil}.js"><\/script>`);
}
