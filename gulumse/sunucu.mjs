// HOLLOWGRIN'i kendi bilgisayarindan ac: node sunucu.mjs [kapi]. Dosyalari sunar ve ayni odadaki oyunculari birbirine baglar. Ek paket gerekmez.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import { createHash } from 'node:crypto'; import { fileURLToPath } from 'node:url';
const KOK = path.dirname(fileURLToPath(import.meta.url)), KAPI = +(process.argv[2] || 8080), EN = 6144, KISI = 8;
const TUR = { html: 'text/html; charset=utf-8', js: 'text/javascript', mjs: 'text/javascript', css: 'text/css', json: 'application/json', webp: 'image/webp', glb: 'model/gltf-binary', mp3: 'audio/mpeg', mp4: 'video/mp4', webm: 'video/webm', woff2: 'font/woff2', txt: 'text/plain; charset=utf-8' };
const s = http.createServer((q, r) => {
  let p; try { p = decodeURIComponent(new URL(q.url, 'http://x').pathname); } catch { r.writeHead(400).end(); return; } if (p === '/oda-var') { r.writeHead(200, { 'content-type': 'text/plain' }).end('hollowgrin'); return; } if (p === '/') p = '/index.html';
  const f = path.normalize(path.join(KOK, p)), t = TUR[f.split('.').pop()]; if (!f.startsWith(KOK + path.sep) || !t || f.split(path.sep).some(x => x[0] === '.')) { r.writeHead(404).end(); return; } fs.stat(f, (e, i) => { if (e || !i.isFile()) { r.writeHead(404).end(); return; } r.writeHead(200, { 'content-type': t, 'content-length': i.size, 'cache-control': 'no-cache' }); fs.createReadStream(f).pipe(r); });
});
const odalar = new Map();
const kare = (veri, op = 1) => { const n = veri.length, b = n < 126 ? Buffer.from([0x80 | op, n]) : Buffer.from([0x80 | op, 126, n >> 8, n & 255]); return Buffer.concat([b, veri]); };
s.on('upgrade', (q, k) => {
  const m = /\/oda\/([a-z0-9]{1,12})$/.exec(q.url || ''), a = q.headers['sec-websocket-key'], o = m && (odalar.get(m[1]) || new Set()); let ayni = true; try { if (q.headers.origin) ayni = new URL(q.headers.origin).host === q.headers.host; } catch { ayni = false; } if (!m || !a || !ayni || o.size >= KISI) { k.destroy(); return; }
  odalar.set(m[1], o); o.add(k); k.setNoDelay(true); k.write(`HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: ${createHash('sha1').update(a + '258EAFA5-E914-47DA-95CA-C5AB0DC85B11').digest('base64')}\r\n\r\n`);
  let d = Buffer.alloc(0); const git = () => { o.delete(k); if (!o.size) odalar.delete(m[1]); k.destroy(); };
  k.on('data', c => {
    d = Buffer.concat([d, c]); for (; ;) {
      if (d.length < 2) return; const op = d[0] & 15; let n = d[1] & 127, i = 2; if (n === 126) { if (d.length < 4) return; n = d.readUInt16BE(2); i = 4; } if (n === 127 || n > EN || !(d[1] & 128) || !(d[0] & 128)) { git(); return; } if (d.length < i + 4 + n) return;
      const g = d.subarray(i, i + 4), v = Buffer.from(d.subarray(i + 4, i + 4 + n)); for (let j = 0; j < n; j++) v[j] ^= g[j & 3]; d = d.subarray(i + 4 + n); if (op === 8) { git(); return; } if (op === 9) k.write(kare(v, 10)); if (op === 1) { const f = kare(v); for (const x of o) if (x !== k && x.writableLength < 262144) x.write(f); }
    }
  }); k.on('close', git); k.on('error', git);
});
s.listen(KAPI, () => { console.log(`HOLLOWGRIN: http://localhost:${KAPI}`); for (const L of Object.values(os.networkInterfaces())) for (const i of L) if (i.family === 'IPv4' && !i.internal) console.log(`Ayni agdakiler icin: http://${i.address}:${KAPI}`); });
