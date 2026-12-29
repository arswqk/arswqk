/* ===================== 5a. STÜDYO: televizyon ve Akış için ayrı 3B sahneler =====================
   Her program kendi dekorunda, kendi oyuncularıyla oynanır. Ses kaydındaki işaretler (KAYIT[..].k) çekimi,
   zarf (KAYIT[..].m) ağız hareketini belirler; böylece ses ile görüntü hiç kaymaz. */
const DEKOR = {}, PRG = {}, STD = { sets: {}, sc: null, cam: null };
const _sR = ['uSky', 'uGnd', 'uSun', 'uFog', 'uAmb', 'uFC'], _sN = ['uFogD', 'uExp', 'uVig', 'uGrain', 'uDes', 'uShOn', 'uAur'], _sv = { c: {}, n: {}, a: [], r: new T.Vector2() };
function sakla() { for (const k of _sR) (_sv.c[k] = _sv.c[k] || G[k].value.clone()).copy(G[k].value); for (const k of _sN) _sv.n[k] = G[k].value; _sv.r.copy(G.uRes.value); ['uLP', 'uLC', 'uL0', 'uL1'].forEach((k, j) => { const s = _sv.a[j] = _sv.a[j] || G[k].value.map(v => v.clone()); G[k].value.forEach((v, i) => s[i].copy(v)); }); }
function geriAl() { for (const k of _sR) G[k].value.copy(_sv.c[k]); for (const k of _sN) G[k].value = _sv.n[k]; G.uRes.value.copy(_sv.r); ['uLP', 'uLC', 'uL0', 'uL1'].forEach((k, j) => G[k].value.forEach((v, i) => v.copy(_sv.a[j][i]))); }
const _sc = new T.Color();
/* L: [x, y, z, erim, renk, güç] */
function lambalar(L) { for (let i = 0; i < NL; i++) { const l = L[i]; G.uL0.value[i].set(-1e4, -1e4, -1e4); G.uL1.value[i].set(1e4, 1e4, 1e4); if (!l || !(l[5] > 0)) { G.uLP.value[i].set(0, -999, 0, 1); G.uLC.value[i].set(0, 0, 0); continue; } _sc.set(l[4]); G.uLP.value[i].set(l[0], l[1], l[2], l[3]); G.uLC.value[i].set(_sc.r * l[5], _sc.g * l[5], _sc.b * l[5]); } }
function dekor(ad) {
  if (!STD.sc) { STD.sc = new T.Scene(); STD.cam = new T.PerspectiveCamera(38, 16 / 9, .04, 160); STD.cam.layers.enable(1); STD.cam.layers.enable(2); }
  let S = STD.sets[ad]; if (S) return S; S = STD.sets[ad] = { ad, g: new T.Group(), L: [], amb: [.09, .09, .1], sky: [.05, .07, .12], gnd: [.03, .04, .06], sun: [0, 0, 0], fog: [.02, .03, .05], fogd: 0, h: {}, exp: 1, des: .02 }; const g = new GB(); DEKOR[ad](S, g); g.build(S.g); S.g.visible = false; S.g.traverse(o => { o.userData.dyn = 1; }); (S.dunya ? scene : STD.sc).add(S.g); return S;
}
/* ses kaydının t anındaki durumu */
function durum(id, t, dt) {
  const K = KAYIT[id] || {}, p = { id, t, dt, d: K.d || 10, shot: '', st: t, i: 0, cue: null, a: 0 }; if (K.k) for (let i = 0; i < K.k.length; i++) if (K.k[i][0] <= t) { p.shot = K.k[i][1]; p.st = t - K.k[i][0]; p.i = i; p.sd = (K.k[i + 1] ? K.k[i + 1][0] : p.d) - K.k[i][0]; }
  if (K.c) for (const c of K.c) if (t >= c[0] - .05 && t <= c[1] + .12) p.cue = c; if (K.m) { const x = t * 20, i = x | 0, f = x - i; p.a = lerp(+(K.m[i] || 0), +(K.m[i + 1] || 0), f) / 9; } p.kim = p.cue ? p.cue[2] : ''; return p;
}
const agiz = (h, p, kim) => { const k = p.kim === kim ? p.a : 0; h._ag = damp(h._ag || 0, k, 26, p.dt || .05); h.jaw = h._ag * .62; h.rot[2].x += h._ag * .035; h.rot[2].z += Math.sin(p.t * 2.1 + h.ph) * .012; return h._ag; };
const kam = (x, y, z, tx, ty, tz, fov = 38, roll = 0) => { const c = STD.cam; c.fov = fov; c.position.set(x, y, z); c.up.set(Math.sin(roll), Math.cos(roll), 0); c.lookAt(tx, ty, tz); };
const elde = (t, k = 1) => [Math.sin(t * 1.3) * .014 * k + Math.sin(t * 3.1) * .006 * k, Math.sin(t * 1.7 + 1) * .012 * k + Math.sin(t * 4.3) * .004 * k, Math.sin(t * .9) * .009 * k];
function adam(S, ad, m, x, y, z, ry = 0, o = {}) { const h = new Human(m, o); h.g.position.set(x, y, z); h.g.rotation.y = ry; h.setIn(S.dis ? 0 : 1); h.ph = (Object.keys(S.h).length * 2.7) % 6; S.g.add(h.g); S.h[ad] = h; if (h.low) h.low.visible = false; return h; }
/* çekim: rt yoksa ana tuvalin sol alt köşesine (telefon için hemen kopyalanır) */
function cek(P0, p, o) {
  P0.sh = p.shot; const S = dekor(P0.s), c = STD.cam; sakla(); for (const k in STD.sets) STD.sets[k].g.visible = STD.sets[k] === S; c.aspect = o.w / o.h; S.lk = null; S.grain = P0.grain ?? .03; S.vig = P0.vig ?? .5; let ek = null; if (S.dunya) ek = S.ac && S.ac(p); P0.f(p, S, c, o); for (const k in S.h) { const h = S.h[k]; if (h.g.visible && !h._dur) { h.update(p.dt || .05); h.syncAtt(); } } c.updateProjectionMatrix(); c.updateMatrixWorld(); S.g.updateMatrixWorld(true);
  if (!S.dunya) { G.uSky.value.setRGB(...S.sky); G.uGnd.value.setRGB(...S.gnd); G.uSun.value.setRGB(...S.sun); G.uFog.value.setRGB(...S.fog); G.uAmb.value.setRGB(...S.amb); G.uFogD.value = S.fogd; G.uExp.value = S.exp; G.uAur.value = 0; } if (S.L.length || !S.dunya) lambalar(S.L); G.uFC.value.set(0, 0, 0); G.uShOn.value = 0; G.uGrain.value = S.grain; G.uVig.value = S.vig; G.uDes.value = S.des; G.uRes.value.set(o.w, o.h);
  const sc = S.dunya ? scene : STD.sc, ob = renderer.autoClear; renderer.autoClear = false; if (o.rt) { renderer.setRenderTarget(o.rt); renderer.setClearColor(_sc.setRGB(...(S.bg || S.fog)), 1); renderer.clear(); renderer.render(sc, c); renderer.setRenderTarget(null); } else { const pr = renderer.getPixelRatio(); renderer.setRenderTarget(null); renderer.setViewport(0, 0, o.w / pr, o.h / pr); renderer.setScissor(0, 0, o.w / pr, o.h / pr); renderer.setScissorTest(true); renderer.setClearColor(_sc.setRGB(...(S.bg || S.fog)), 1); renderer.clear(); renderer.render(sc, c); renderer.setScissorTest(false); const v = renderer.getSize(_v2s); renderer.setViewport(0, 0, v.x, v.y); }
  renderer.setClearColor(0, 1); renderer.autoClear = ob; if (ek) ek(); S.g.visible = false; geriAl(); return S;
}
const _v2s = new T.Vector2();
/* --- yardımcı malzemeler ve biçimler --- */
const isikR = (c, k = 1) => { const m = M({ emap: white, in: 1, color: 0, spec: 0 }); m.uniforms.uEm.value.set(c).multiplyScalar(k); return m; }, kunye = (g, a, b, c = '#a2261d') => { g.font = '700 34px ' + RUS; const w = Math.max(g.measureText(a).width, 260) + 60; fillR(g, 'rgba(8,14,22,.8)', 34, 64, w, 84); fillR(g, c, 34, 64, 9, 84); yz(g, a, 62, 94, 34, '#fff', 'left', RUS); yz(g, b, 62, 128, 25, '#d8dde4', 'left'); };
const _ism = {}; const isikM = (c, k = 1.5) => _ism[c + ':' + k] || (_ism[c + ':' + k] = isikR(c, k));
const pano = (w, h, fn, k = .9) => { const t = tex(w, h, fn, { clamp: 1 }), m = M({ emap: t, in: 1, color: 0x020202, spec: 0 }); m.uniforms.uEm.value.setScalar(k); m.userData.tx = t; return m; };
const kagit = (w, h, fn, o = {}) => M({ map: tex(w, h, fn, { clamp: 1 }), in: o.dis ? 0 : 1, side: T.DoubleSide, bump: 0, ...o });
const yz = (g, s, x, y, sz, c, a = 'center', f = '"PT Sans",Arial,sans-serif', w = 700) => { g.font = `${w} ${sz}px ${f}`; g.fillStyle = c; g.textAlign = a; g.textBaseline = 'middle'; g.fillText(s, x, y); };
const RUS = '"Russo One",Arial,sans-serif';
const duvarQ = (g, m, x0, y0, x1, y1, z, o = {}) => g.quad(m, [x0, y0, z], [x1, y0, z], [x1, y1, z], [x0, y1, z], o);
/* elipsoit */
const kure = (g, m, x, y, z, rx, ry, rz, col, n = 18) => { const p = []; for (let i = 0; i <= 10; i++) { const a = -Math.PI / 2 + i / 10 * Math.PI; p.push([Math.max(.0005, Math.cos(a)), Math.sin(a) * ry / rx * 1]); } g.lathe(m, x, y, z, p.map(q => [q[0] * rx, q[1] * rx]), n, { col, sz: rz / rx }); };
const parca = (par, fn, x = 0, y = 0, z = 0) => { const q = new T.Group(), g = new GB(); fn(g, q); g.build(q); q.position.set(x, y, z); par.add(q); return q; };
/* buhar ve nefes: kameraya dönük yumuşak lekeler */
const _pufG = new T.PlaneGeometry(1, 1); class Puf {
  constructor(S, n = 16, col = [.75, .8, .88]) { this.L = []; for (let i = 0; i < n; i++) { const m = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { a: { value: 0 }, s: { value: .1 }, c: { value: new T.Color(...col) } }, vertexShader: 'uniform float s; varying vec2 u; void main(){u=uv-.5; gl_Position=projectionMatrix*(modelViewMatrix*vec4(0.,0.,0.,1.)+vec4(position.xy*s,0.,0.));}', fragmentShader: 'uniform float a; uniform vec3 c; varying vec2 u; void main(){ float d=1.-smoothstep(0.,.5,length(u)); gl_FragColor=vec4(c,d*d*a);}' }); const q = new T.Mesh(_pufG, m); q.visible = false; q.frustumCulled = false; S.g.add(q); this.L.push({ q, m, l: 0 }); } this.i = 0; }
  at(x, y, z, vx, vy, vz, l = 1.2, s0 = .05, s1 = .35, a = .3) { const e = this.L[this.i = (this.i + 1) % this.L.length]; Object.assign(e, { x, y, z, vx, vy, vz, l, T: l, s0, s1, a }); e.q.visible = true; }
  tik(dt) { for (const e of this.L) { if (e.l <= 0) { e.q.visible = false; continue; } e.l -= dt; e.x += e.vx * dt; e.y += e.vy * dt; e.z += e.vz * dt; const k = 1 - e.l / e.T; e.q.position.set(e.x, e.y, e.z); e.m.uniforms.s.value = lerp(e.s0, e.s1, Math.sqrt(k)); e.m.uniforms.a.value = e.a * Math.min(1, k * 6) * (1 - k); } }
  sil() { for (const e of this.L) { e.l = 0; e.q.visible = false; } }
}
/* insanın nefesi (buğu) */
const nefesle = (S, h, p, k = 1) => { h._nf = (h._nf ?? 1) - (p.dt || .05); if (h._nf < 0) { h._nf = p.kim && h._ag > .1 ? .45 : 2.6; const b = h.bonePos('jaw', _hv[4]); S.g.worldToLocal(b); const a = h.g.rotation.y + h.rot[0].y + h.rot[1].y + h.rot[2].y; for (let i = 0; i < 3; i++) S.puf.at(b.x + Math.sin(a) * .1, b.y - .02, b.z + Math.cos(a) * .1, Math.sin(a) * (.25 + i * .08), .09, Math.cos(a) * (.25 + i * .08), 1.3 + i * .2, .05, .36, .22 * k); } };
/* kar */
function karYag(S, x0, x1, z0, z1, h = 5, n = 500, s = 1) { const p = new Float32Array(n * 3), q = new T.BufferGeometry(); for (let i = 0; i < n; i++) { p[i * 3] = MR(x0, x1); p[i * 3 + 1] = MR(0, h); p[i * 3 + 2] = MR(z0, z1); } q.setAttribute('position', new T.BufferAttribute(p, 3)); const m = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: { value: 0 }, h: { value: h }, s: { value: s }, rh: { value: 400 }, c: { value: new T.Color(.8, .85, .92) }, w: { value: .4 } }, vertexShader: 'uniform float t,h,s,rh,w; void main(){ vec3 p=position; float f=fract(p.x*7.3+p.z*3.1); p.y=mod(p.y-t*(.5+f*.5)*s,h); p.x+=sin(t*.8+f*20.)*.15+w*(h-p.y)*.2; vec4 v=modelViewMatrix*vec4(p,1.); gl_Position=projectionMatrix*v; gl_PointSize=clamp(rh*.022*(.5+f)/-v.z,1.,9.);}', fragmentShader: 'uniform vec3 c; void main(){ float d=length(gl_PointCoord-.5); if(d>.5) discard; gl_FragColor=vec4(c,.85*(1.-d*1.6)); }' }); const o = new T.Points(q, m); o.frustumCulled = false; S.g.add(o); S.kar = o; return o; }
const cam_ = (g, x, z, h, col = 0x24382c, kar = 1) => { /* basit çam */ g.cyl(MT.woodO, x, 0, z, h * .25, .06 * h / 3, .05 * h / 3, 7, { col: 0x5a4030 }); for (let i = 0; i < 6; i++) { const y = h * (.12 + i * .145), r = h * (.24 - i * .036); g.lathe(MT.dalO || (MT.dalO = M({ map: TX.needle, scale: .7, snow: .6 })), x, y, z, [[r, 0], [r * .55, h * .1], [.02, h * .23]], 10, { col, fl: a => 1 + .13 * Math.sin(a * 9 + i) }); } };
const zeminK = (g, x0, x1, z0, z1, y = 0) => g.quad(MT.snow, [x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0], { uv: [x0 / 4, -z1 / 4, x1 / 4, -z0 / 4], sub: 2 });
/* mikrofon */
const mikrofon = (h, el = 'haR') => { const q = parca(new T.Group(), g => { g.cyl(MT.rubber, 0, -.02, 0, .13, .012, .014, 10); kure(g, MT.rubber, 0, .16, 0, .028, .034, .028, 0x222222, 12); g.cb(MT.plas, 0, .09, 0, .05, .05, .05, { col: 0x1d5a9a }); }); q.userData.off = new T.Matrix4().makeRotationX(2.7).setPosition(0, -.09, .035); h.attach(q, el); return q; };
