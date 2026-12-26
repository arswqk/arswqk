// node film.js OYUN CIKTI onizle|cek kaset[,kaset] [sureler.json]   -> onizle: her cekimden kareler; cek: CIKTI/<kaset>/<no>.mjpeg + plan.json
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'); const [, , KOK, CIK, is, kas, sj] = process.argv, T = { html: 'text/html', js: 'text/javascript', json: 'application/json', webp: 'image/webp', glb: 'model/gltf-binary', css: 'text/css', mp3: 'audio/mpeg', woff2: 'font/woff2' };
const s = http.createServer((q, r) => { let p = decodeURIComponent(q.url.split('?')[0]); if (p === '/') p = '/index.html'; fs.readFile(path.join(KOK, p), (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': T[p.split('.').pop()] || 'x/x' }); r.end(d); }); }).listen(0, async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await (await b.newContext({ viewport: { width: 640, height: 480 } })).newPage(); p.on('pageerror', e => console.log('HATA', e.stack.slice(0, 400)));
  await p.addInitScript(() => { localStorage.setItem('gulumse_ayar', JSON.stringify({ kalite: 2, otoOlcek: false, kum: false, sapma: false, golge: 0 })); localStorage.setItem('gulumse_dil', '"tr"'); });
  await p.goto(`http://localhost:${s.address().port}/index.html`); await p.waitForFunction('window.__oyun', { timeout: 180000 }); await p.evaluate(async () => { const o = window.__oyun; o.elle(true); await o.basla(0, {}); o.O.kolVar = false; o.O.fener = false; o.elle(true); o.Ci = await import('./js/cizer.js'); await (await import('./js/canavar.js')).modelYukle(['inky']).catch(e => console.log(e)); o.H.M.harrow?.sil?.(); });
  await p.addScriptTag({ content: fs.readFileSync(path.join(__dirname, 'film_sahne.js'), 'utf8') }); await p.waitForFunction('window.__film'); const sure = sj ? JSON.parse(fs.readFileSync(sj)) : null;
  for (const k of kas.split(',')) {
    const P = await p.evaluate(k => __film.plan(k), k); fs.mkdirSync(`${CIK}/${k}`, { recursive: true }); let T0 = Date.now(), n = 0;
    for (let i = 0; i < P.length; i++) { if (process.env.YALNIZ && !process.env.YALNIZ.split(',').includes(k + i)) continue;
      const c = P[i]; c.t = .7; c.lz = []; for (const l of c.l) { c.lz.push(+c.t.toFixed(2)); c.t += (sure ? sure[l] : 4) + .55; } c.t += c.ek; await p.evaluate(([k, i]) => __film.kur(k, i), [k, i]); const d = 1 / c.fps, N = Math.round(c.t * c.fps);
      const yaz = (f, u) => fs.writeSync(f, Buffer.from(u.slice(u.indexOf(',') + 1), 'base64'));
      if (is === 'onizle') { for (const q of [.12, .85]) { let u; const m = 4; for (let j = 0; j < m; j++) u = await p.evaluate(([t, q, d]) => __film.kare(t, q, d), [q * c.t + j * .12, q, .12]); const f = fs.openSync(`${CIK}/${k}/${i}_${q}.jpg`, 'w'); yaz(f, u); fs.closeSync(f); } n += 8; }
      else { const f = fs.openSync(`${CIK}/${k}/${i}.mjpeg`, 'w'); for (let j = 0; j < N; j++) { yaz(f, await p.evaluate(([t, q, d]) => __film.kare(t, q, d), [j * d, j / N, d])); n++; } fs.closeSync(f); c.n = N; }
    }
    if (is !== 'onizle') fs.writeFileSync(`${CIK}/${k}/plan.json`, JSON.stringify(P)); console.log(k, n, 'kare', ((Date.now() - T0) / 1000 / n).toFixed(2), 's/kare', P.reduce((a, c) => a + c.t, 0).toFixed(1), 'sn film');
  } await b.close(); s.close();
});
