/* ===================== 3a. İNSAN: gerçek vücut, yüz, el ve kıyafetle iskeletli model =====================
   Modeller MakeHuman'ın CC0 verisinden çevrildi (m/h_*.js). Palto, şapka, bot ve atkı bu oyun için üretildi. */
var HD = window.HD || (window.HD = {}), HTX = window.HTX || (window.HTX = {});
const HB = ['pelvis', 'abdomen', 'chest', 'neck', 'head', 'jaw', 'clavL', 'uaL', 'faL', 'haL', 'clavR', 'uaR', 'faR', 'haR', 'thL', 'shL', 'ftL', 'thR', 'shR', 'ftR', 'eyeL', 'eyeR', 'lidL', 'lidR', 'fgL', 'fhL', 'fgR', 'fhR'];
const HI = Object.fromEntries(HB.map((n, i) => [n, i])), HPAR = [-1, 0, 1, 2, 3, 4, 2, 6, 7, 8, 2, 10, 11, 12, 0, 14, 15, 0, 17, 18, 4, 4, 4, 4, 9, 24, 13, 26], NB = HB.length;
/* --- doku yükleme (data: adreslerinden, ihtiyaç oldukça) --- */
const _htx = new Map();
function hTex(k, o = {}) {
  let t = _htx.get(k); if (t) return t;
  t = new T.Texture(); t.colorSpace = o.lin ? T.NoColorSpace : T.SRGBColorSpace; t.anisotropy = settings.quality > 1 ? 8 : 4; t.wrapS = t.wrapT = o.rep ? T.RepeatWrapping : T.ClampToEdgeWrapping; _htx.set(k, t);
  if (HTX[k]) { const im = new Image(); im.onload = () => {
    const mx = settings.quality > 1 ? 4096 : settings.quality ? 1024 : 512; if (im.width > mx) { const c = document.createElement('canvas'); c.width = mx; c.height = Math.round(im.height * mx / im.width); c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); t.image = c; } else t.image = im;
    t.needsUpdate = true; t.userData.ok = true; }; im.src = HTX[k]; }
  return t;
}
const HVS = `
attribute vec4 si,sw,aN; varying vec3 vW,vN,vP,vBN; varying vec2 vUv; varying float vAO; uniform vec4 uB[${NB * 3}]; uniform vec4 uUV;
void main(){
  vec4 a0=vec4(0.),a1=a0,a2=a0; 
  for(int k=0;k<4;k++){ float w=k==0?sw.x:k==1?sw.y:k==2?sw.z:sw.w; if(w<.002) continue; int i=int((k==0?si.x:k==1?si.y:k==2?si.z:si.w)+.5)*3; a0+=uB[i]*w; a1+=uB[i+1]*w; a2+=uB[i+2]*w; }
  vec4 p=vec4(position,1.); vP=position; vBN=aN.xyz; vAO=aN.w; vUv=uUV.xy+uv*uUV.zw;
  vec4 q=vec4(dot(a0,p),dot(a1,p),dot(a2,p),1.); vec3 n=vec3(dot(a0.xyz,aN.xyz),dot(a1.xyz,aN.xyz),dot(a2.xyz,aN.xyz));
  vec4 w=modelMatrix*q; vW=w.xyz; vN=mat3(modelMatrix)*n; gl_Position=projectionMatrix*viewMatrix*w;
}`;
const HFS = GLSL_COMMON + `
varying vec3 vW,vN,vP,vBN; varying vec2 vUv; varying float vAO;
uniform sampler2D uMap,uNrm; uniform vec3 uCol,uCol2,uEm; uniform float uAlpha,uSpec,uBlood,uFrost,uCold,uK,uWet; uniform vec3 uBlC;
` + GLSL_LIGHT + `
float vn3(vec3 p){ return (vn(p.xy)+vn(p.yz+17.3)+vn(p.zx+41.7))*.333; }
void main(){
  vec3 N=normalize(vN),V=cameraPosition-vW; float dist=length(V); V/=dist; vec3 alb=uCol; float al=uAlpha,spec=uSpec,gl=24.,wr=.12,rim=0.;
  if(!gl_FrontFacing) N=-N;
  float nr=clamp(1.-dist/9.,0.,1.);
  #if KIND==0
  vec4 t=texture2D(uMap,vUv); alb*=t.rgb; wr=.38; gl=26.;
  #ifdef HQ
  if(nr>0.){ float h=lum(t.rgb),k=.55; N=bump(N,h*k*.02,lum(texture2D(uMap,vUv+dFdx(vUv)).rgb)*k*.02,lum(texture2D(uMap,vUv+dFdy(vUv)).rgb)*k*.02,nr); float po=vn3(vP*900.); spec*=.55+.9*po; }
  #endif
  alb=mix(alb,alb*vec3(1.12,.86,.84),uCold*smoothstep(.45,.75,vn3(vP*22.)));
  #elif KIND==1
  vec4 t=texture2D(uMap,vUv); alb*=t.rgb;
  #ifdef CUT
  if(t.a<.5) discard;
  #endif
  #ifdef NRM
  if(nr>0.){ vec3 m=texture2D(uNrm,vUv).xyz*2.-1.; vec3 q0=dFdx(vW),q1=dFdy(vW); vec2 s0=dFdx(vUv),s1=dFdy(vUv); vec3 S1=q0*s1.y-q1*s0.y,T1=q1*s0.x-q0*s1.x; float dt=max(dot(S1,S1),dot(T1,T1)); float sc=dt==0.?0.:inversesqrt(dt)*sign(s0.x*s1.y-s0.y*s1.x)*(gl_FrontFacing?1.:-1.); N=normalize(S1*(m.x*sc*nr*uK)+T1*(m.y*sc*nr*uK)+N*m.z); }
  #endif
  #elif KIND==2
  /* üretilmiş kumaşlar: 0 yün, 1 kürk, 2 deri, 3 örgü, 4 düz */
  vec3 q=vP; float h=0.,hx=0.,hy=0.; vec3 px=dFdx(vP),py=dFdy(vP); float k=uK;
  #define HF(P) (FAB==0? vn3((P)*420.)*.6+vn3((P)*90.)*.5+.35*vn3((P)*vec3(14.,5.,14.)) : FAB==1? vn3((P)*vec3(330.,110.,330.))*1.1+vn3((P)*60.)*.9 : FAB==2? .35*vn3((P)*500.)+.9*vn3((P)*vec3(16.,9.,16.)) : FAB==3? .5+.5*sin((P).y*620.+3.*sin(atan((P).x,(P).z)*60.)) : .3*vn3((P)*300.))
  h=HF(q); 
  if(nr>0.){ hx=HF(q+px); hy=HF(q+py); float am=FAB==1?.012:FAB==3?.0025:FAB==2?.0035:.004; N=bump(N,h*am,hx*am,hy*am,nr); }
  alb*=FAB==1?.35+.95*h:FAB==0?.72+.4*h:FAB==3?.7+.5*h:.85+.3*h; wr=FAB==1?.45:.15; gl=FAB==2?38.:14.; rim=FAB==1?.55:FAB==0?.16:FAB==3?.2:0.;
  #elif KIND==3
  vec4 t=texture2D(uMap,vUv); float ca=smoothstep(.28,.62,t.a+.12*nr); if(ca<.5) discard; alb*=t.rgb*1.15; wr=.3; gl=18.; rim=.12; spec*=t.r;
  #elif KIND==4
  vec4 t=texture2D(uMap,vUv); if(t.a<.3) discard; alb*=t.rgb; gl=220.; wr=.2;
  #elif KIND==5
  vec4 t=texture2D(uMap,vUv); if(t.a<.35) discard; alb*=t.rgb;
  #endif
  if(uFrost>0.){ float f=smoothstep(.35,.8,N.y*.6+vn3(vP*18.)*.7)*uFrost; alb=mix(alb,vec3(.82,.88,.95),f); spec=max(spec,f*.3); }
  if(uBlood>0.){ float b=vn3(vP*9.+3.)*.7+vn3(vP*37.)*.3; b=smoothstep(1.02-uBlood*.75,1.08-uBlood*.75,b+.18*uBlood*smoothstep(1.2,1.4,vP.y)); alb=mix(alb,uBlC*(.6+.5*vn3(vP*60.)),b*.93); spec=mix(spec,.5,b); gl=mix(gl,60.,b); }
  float ao=mix(1.,vAO*vAO*.35+vAO*.75,.92); vec3 L,S; lights(N,V,wr,gl,spec,L,S); L+=uEm*(.45+.55*max(N.z,0.)); L*=min(ao,1.);
  #if KIND==0
  float fr=pow(1.-max(dot(N,V),0.),4.); vec3 sc=vec3(1.,.96,.95); L=pow(max(L,vec3(0.)),vec3(.92,1.02,1.05))*sc; S*=.5+.5*ao; S+=L*fr*.05;
  #endif
  if(rim>0.){ float fr=pow(1.-max(dot(N,V),0.),2.5); L+=L*fr*rim*1.6; }
  vec3 col=alb*L+S*min(ao*1.2,1.);
  #if KIND==4
  vec3 rf=reflect(-V,N); col+=mix(uAmb,mix(uGnd,uSky,rf.y*.5+.5),1.-uIn)*(.05+.35*pow(1.-max(dot(N,V),0.),3.));
  #endif
  float fg=1.-exp(-pow(dist*uFogD,1.6)); col=mix(col,uFog,fg); gl_FragColor=vec4(finish(col),al);
}`;
const FABS = { coat: 0, fur: 1, hat: 0, glove: 2, boot: 2, scarf: 3, apron: 4, trim: 2 };
/* giysi renkleri için varsayılanlar */
const HCOL = { coat: 0x3a4148, fur: 0x4a3a2a, hat: 0x3f3226, glove: 0x1b1a1a, boot: 0x1d1612, scarf: 0x7a2a24, apron: 0xd8d4c4, trim: 0x120f0c, shoe: 0xffffff, out: 0xffffff, skin: 0xffffff, hair: 0x4a3322, brow: 0x3a2818, lash: 0x201612, eye: 0xffffff, teeth: 0xd8d0bc };
const _hg = new Map();
function hGeo(m, key) {
  let g = _hg.get(key); if (g) return g;
  const s = atob(m.d), L = s.length, a = new Uint8Array(L); for (let i = 0; i < L; i++) a[i] = s.charCodeAt(i); const B = a.buffer, n = m.n; let o = 0;
  const q = new Uint16Array(B, 0, n * 3), p = new Float32Array(n * 3); for (let i = 0; i < n * 3; i++) p[i] = m.lo[i % 3] + q[i] / 65535 * m.s[i % 3]; o = n * 6; o += o % 4;
  g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('aN', new T.BufferAttribute(new Int8Array(B, o, n * 4), 4, true)); o += n * 4; g.setAttribute('uv', new T.BufferAttribute(new Uint16Array(B, o, n * 2), 2, true)); o += n * 4;
  g.setAttribute('si', new T.BufferAttribute(new Uint8Array(B, o, n * 4), 4, false)); o += n * 4; g.setAttribute('sw', new T.BufferAttribute(new Uint8Array(B, o, n * 4), 4, true)); o += n * 4; g.setIndex(new T.BufferAttribute(new Uint16Array(B, o, m.i), 1));
  g.boundingSphere = new T.Sphere(V3(0, 1, 0), 2.6); _hg.set(key, g); return g;
}
const _hq = Array.from({ length: 12 }, () => new T.Quaternion()), _hv = Array.from({ length: 12 }, () => V3()), _he = new T.Euler(), _hm = new T.Matrix4(), YDN = V3(0, -1, 0);
class Human {
  /* o: { col:{coat,hair..}, scale, hide:[..] } */
  constructor(id, o = {}) {
    const D = HD[id]; this.id = id; this.o = o; this.D = D; this.g = new T.Group(); this.g.scale.setScalar(o.scale || 1);
    this.J = D.j.map(p => V3(...p)); this.uB = Array.from({ length: NB * 3 }, () => new T.Vector4()); this.WQ = Array.from({ length: NB }, () => new T.Quaternion()); this.WP = Array.from({ length: NB }, () => V3()); this.ex = Array.from({ length: NB }, () => null);
    this.rot = Array.from({ length: 11 }, () => V3()); this.off = V3(); this.hr = [V3(), V3()]; this.curl = [.15, .15]; this.ph = 0; this.ground = true; this.jaw = 0; this.lid = 0; this.gaze = V3(); this._bl = MR(1, 4); this.mats = []; this.U = { uIn: { value: 1 }, uBlood: { value: 0 }, uFrost: { value: o.frost || 0 }, uCold: { value: o.cold ?? .3 }, uEm: { value: new T.Color(0, 0, 0) } };
    this.rest(); this.parts = []; const C = Object.assign({}, HCOL, o.col || {});
    D.m.forEach((m, i) => { if (o.hide && o.hide.includes(m.k)) return; this.add(m, id + ':' + i, C); });
    if (D.lo) { this.low = this.add(Object.assign({ low: 1 }, D.lo), id + ':lo', C); this.low.visible = false; }
    this.zero(); this.update();
  }
  add(m, key, C) {
    const k = m.k, tx = m.t; let kind, map = null, nrm = null, defs = {}, spec = 0, side = T.FrontSide, uK = 1;
    if (k === 'skin') { kind = 0; map = hTex('skin_' + tx); spec = .15; } else if (k === 'out') { kind = 1; map = hTex('out_' + tx, { rep: 1 }); if (HTX['nrm_' + tx]) nrm = hTex('nrm_' + tx, { lin: 1, rep: 1 }); spec = .03; side = T.DoubleSide; } else if (k === 'shoe') { kind = 1; map = hTex('shoe_' + tx); spec = .25; if (tx === 'shoes04') nrm = hTex('nrm_shoes04', { lin: 1 }); }
    else if (k === 'hair') { kind = 3; map = hTex('hair_' + tx); side = T.DoubleSide; spec = .35; } else if (k === 'eye') { kind = 4; map = hTex('eye_' + tx); spec = 1.1; } else if (k === 'brow' || k === 'lash') { kind = 5; map = hTex(k + '_' + tx); side = T.DoubleSide; } else if (k === 'teeth') { kind = 1; map = hTex('teeth_base'); defs.CUT = 1; spec = .3; }
    else { kind = 2; defs.FAB = this.o.fab?.[k] ?? FABS[k] ?? 0; spec = defs.FAB === 2 ? .22 : 0; side = T.DoubleSide; }
    defs.KIND = kind; if (nrm && settings.quality > 0) defs.NRM = 1; if (settings.quality > 0) defs.HQ = 1;
    const u = Object.assign({}, G, this.U, { uB: { value: this.uB }, uMap: { value: map || white }, uNrm: { value: nrm || white }, uCol: { value: new T.Color(C[k] ?? 0xffffff) }, uCol2: { value: new T.Color(0) }, uAlpha: { value: 1 }, uSpec: { value: spec }, uK: { value: uK }, uWet: { value: 0 }, uBlC: { value: HBLOOD }, uUV: { value: new T.Vector4(m.ul[0], m.ul[1], m.us[0], m.us[1]) } });
    const mat = new T.ShaderMaterial({ uniforms: u, vertexShader: HVS, fragmentShader: HFS, defines: defs, side }); const me = new T.Mesh(hGeo(m, key), mat); me.userData = { k, hum: this }; me.frustumCulled = false; me.onBeforeRender = humDepthHook; this.g.add(me); this.mats.push(mat); this.parts.push(me); return me;
  }
  part(k) { return this.parts.filter(p => p.userData.k === k); }
  tint(k, c) { for (const p of this.part(k)) p.material.uniforms.uCol.value.set(c); }
  /* dinlenme duruşu: kollar aşağı, bacaklar dik */
  rest() {
    const J = this.J, Q = this.Q0 = Array.from({ length: NB }, () => new T.Quaternion()), aim = (i, c, x, y, z, p) => { const d = _hv[0].copy(J[c]).sub(J[i]).normalize().applyQuaternion(Q[p]); Q[i].setFromUnitVectors(d, _hv[1].set(x, y, z).normalize()).multiply(Q[p]); };
    for (const [s, k] of [['L', 1], ['R', -1]]) { const a = HI['ua' + s], f = HI['fa' + s], h = HI['ha' + s], g = HI['fg' + s], t = HI['th' + s], sh = HI['sh' + s], ft = HI['ft' + s]; aim(a, f, k * .10, -1, .0, 0); aim(f, h, k * .02, -1, .16, a); aim(h, g, -k * .02, -1, .14, f); Q[g].copy(Q[h]); Q[HI['fh' + s]].copy(Q[h]); aim(t, sh, k * .035, -1, .0, 0); aim(sh, ft, -k * .005, -1, -.05, t); const y = _hq[0].setFromEuler(_he.set(0, k * .16, 0)); Q[ft].copy(y); }
    this.R0 = J.map(v => v.clone()); for (let i = 1; i < NB; i++) { const p = HPAR[i]; this.R0[i].copy(J[i]).sub(J[p]).applyQuaternion(Q[p]).add(this.R0[p]); }
    this.ax = this.D.ax.map((a, i) => V3(...a).applyQuaternion(Q[HI[i ? 'haR' : 'haL']])); this.ank = (this.R0[16].y + this.R0[19].y) / 2; this.dy = Math.max(0, this.J[16].y - this.ank); this.eyeH = this.R0[20].y;
  }
  setIn(v) { this.U.uIn.value = v; }
  blood(v) { this._blood = v; this.U.uBlood.value = settings.blood ? v : 0; }
  zero() { for (const r of this.rot) r.set(0, 0, 0); this.off.set(0, 0, 0); this.hr[0].set(0, 0, 0); this.hr[1].set(0, 0, 0); this.rot[3].z = .05; this.rot[5].z = -.05; this.curl[0] = this.curl[1] = .15; this.ground = true; this.jaw = 0; this.lie_ = false; for (let i = 0; i < NB; i++) this.ex[i] = null; }
  update(dt = .016) {
    const r = this.rot, WQ = this.WQ, WP = this.WP, R0 = this.R0, q = _hq[1], a = _hv[2]; if (this.onPose) this.onPose(this);
    this._bl -= dt; if (this._bl < -.14) this._bl = MR(1.6, 5.5); const lid = this.noBlink ? 0 : this._bl < 0 ? 1 - Math.abs(this._bl + .07) / .07 : 0;
    const loc = (i, x, y, z) => { q.setFromEuler(_he.set(x, y, z, 'YXZ')); const p = HPAR[i]; if (p < 0) { WQ[i].copy(q); WP[i].copy(R0[i]).add(this.off); } else { WQ[i].copy(WQ[p]).multiply(q); WP[i].copy(R0[i]).sub(R0[p]).applyQuaternion(WQ[p]).add(WP[p]); } };
    const up = (R, s) => Math.max(0, Math.min(1, (Math.hypot(R.x, R.z) - .9) / 1.6)) * s;
    for (let i = 0; i < NB; i++) {
      const e = this.ex[i]; let x = 0, y = 0, z = 0;
      switch (i) {
        case 0: ({ x, y, z } = r[0]); break; case 1: x = r[1].x * .4; y = r[1].y * .4; z = r[1].z * .4; break; case 2: x = r[1].x * .6; y = r[1].y * .6; z = r[1].z * .6; break; case 3: x = r[2].x * .4; y = r[2].y * .4; z = r[2].z * .4; break; case 4: x = r[2].x * .6; y = r[2].y * .6; z = r[2].z * .6; break;
        case 5: x = this.jaw * .32; break; case 6: z = up(r[3], .32); break; case 10: z = -up(r[5], .32); break; case 7: ({ x, y, z } = r[3]); break; case 8: ({ x, y, z } = r[4]); break; case 9: ({ x, y, z } = this.hr[0]); break; case 11: ({ x, y, z } = r[5]); break; case 12: ({ x, y, z } = r[6]); break; case 13: ({ x, y, z } = this.hr[1]); break;
        case 14: ({ x, y, z } = r[7]); break; case 15: ({ x, y, z } = r[8]); break; case 17: ({ x, y, z } = r[9]); break; case 18: ({ x, y, z } = r[10]); break;
        case 16: x = this.foot0 ?? clamp(-(r[7].x + r[8].x + r[0].x), -.7, .75); break; case 19: x = this.foot1 ?? clamp(-(r[9].x + r[10].x + r[0].x), -.7, .75); break;
        case 20: case 21: x = this.gaze.x; y = this.gaze.y; break; case 22: case 23: x = lid * .42 + this.lid * .42 + Math.max(0, this.gaze.x) * .5; break;
      }
      if (e) { x += e.x; y += e.y; z += e.z; } loc(i, x, y, z);
      if (i >= 24) { const s = i < 26 ? 0 : 1; q.setFromAxisAngle(this.ax[s], this.curl[s] * (i % 2 ? 1.05 : .8)); WQ[i].copy(WQ[HPAR[i]]).multiply(q); }
    }
    let dy = 0; if (this.ground) { const l = Math.min(WP[16].y, WP[19].y); dy = this.ank - l - this.dy * 0; }
    const uB = this.uB; for (let i = 0; i < NB; i++) { q.copy(WQ[i]).multiply(this.Q0[i]); _hm.makeRotationFromQuaternion(q); const e = _hm.elements, j = this.J[i], w = WP[i]; const X = w.x - (e[0] * j.x + e[4] * j.y + e[8] * j.z), Y = w.y + dy - (e[1] * j.x + e[5] * j.y + e[9] * j.z), Z = w.z - (e[2] * j.x + e[6] * j.y + e[10] * j.z); uB[i * 3].set(e[0], e[4], e[8], X); uB[i * 3 + 1].set(e[1], e[5], e[9], Y); uB[i * 3 + 2].set(e[2], e[6], e[10], Z); }
    this.ldy = dy;
  }
  /* bir kemiğin dünya konumu */
  bonePos(n, out = V3()) { const i = typeof n === 'number' ? n : HI[n]; out.copy(this.WP[i]); out.y += this.ldy; return this.g.localToWorld(out); }
  boneMatrix(n, m) { const i = HI[n]; m.makeRotationFromQuaternion(this.WQ[i]); m.setPosition(this.WP[i].x, this.WP[i].y + this.ldy, this.WP[i].z); return m; }
  attach(obj, n) { (this.att = this.att || []).push([obj, n]); obj.matrixAutoUpdate = false; this.g.add(obj); }
  detach(obj) { if (this.att) this.att = this.att.filter(a => a[0] !== obj); this.g.remove(obj); }
  syncAtt() { if (this.att) for (const [o, n] of this.att) { this.boneMatrix(n, o.matrix); if (o.userData.off) o.matrix.multiply(o.userData.off); o.matrixWorldNeedsUpdate = true; } }
  lod(d) { const lo = d > (settings.quality > 1 ? 15 : settings.quality ? 8 : 5) && this.low; if (lo === this._lod) return; this._lod = lo; for (const p of this.parts) { const k = p.userData.k; if (p === this.low) p.visible = !!lo; else if (k === 'skin') p.visible = !lo; else if (['eye', 'lash', 'teeth', 'brow'].includes(k)) p.visible = !lo; else if (k === 'trim') p.visible = !lo; } }
  /* bakış: dünya noktasına göz ve baş çevir */
  lookAt(p, k = 1, dt = .016) { const e = this.bonePos('head', _hv[5]); const dx = p.x - e.x, dy = p.y - e.y - .06, dz = p.z - e.z; const ry = this.g.rotation.y; let y = angDiff(ry + this.rot[0].y + this.rot[1].y, Math.atan2(dx, dz)), x = -Math.atan2(dy, Math.hypot(dx, dz)); const vis = Math.abs(y) < 1.9; if (!vis) { y = 0; x = 0; } const hy = clamp(y, -1.05, 1.05) * k, hx = clamp(x, -.6, .6) * k; this._hy = damp(this._hy || 0, hy, 4, dt); this._hx = damp(this._hx || 0, hx, 4, dt); this.rot[2].y += this._hy; this.rot[2].x += this._hx; this.gaze.y = clamp(y - this._hy, -.5, .5) * k; this.gaze.x = clamp(x - this._hx, -.35, .35) * k; }
}
const HBLOOD = new T.Color(.16, .008, .006);
let _depthPass = false;
function humDepthHook(rd, sc, cam, geo, mat) { if (_depthPass && mat.uniforms.uB) { mat.uniforms.uB.value = this.userData.hum.uB; mat.uniformsNeedUpdate = true; } }
/* --- birinci şahıs elleri: 15 parmak eklemi, kol ve örgü manşet --- */
const HPOSE = { // [başparmak, işaret, orta, yüzük, serçe] × [1.,2.,3. eklem]; son: başparmağın avuca dönüşü
  bos: [[.1, .15, .15], [.22, .3, .2], [.3, .38, .25], [.36, .42, .28], [.42, .46, .3], .1], yumruk: [[.35, .5, .6], [1.35, 1.6, .9], [1.4, 1.65, .9], [1.4, 1.65, .9], [1.4, 1.6, .9], .5],
  kavra: [[.4, .45, .4], [1.0, 1.15, .6], [1.05, 1.2, .65], [1.1, 1.25, .7], [1.15, 1.3, .7], .55], it: [[-.25, 0, 0], [-.08, .06, .04], [-.06, .06, .04], [-.04, .08, .05], [0, .1, .06], -.2], isaret: [[.4, .5, .4], [.05, .06, .04], [1.2, 1.4, .8], [1.3, 1.5, .8], [1.3, 1.5, .8], .45],
  telefon: [[-.05, .25, .35], [.5, .55, .4], [.62, .6, .4], [.7, .62, .4], [.8, .6, .4], .2], tut: [[.3, .35, .3], [.62, .7, .4], [.68, .74, .42], [.74, .78, .44], [.8, .8, .45], .45], tikla: [[.35, .5, .45], [1.15, 1.45, .7], [1.2, 1.5, .8], [1.25, 1.5, .8], [1.3, 1.5, .8], .5]
};
class FPHand {
  constructor(s) {
    const D = HD.el[s]; this.s = s; this.k = s === 'L' ? 1 : -1; this.g = new T.Group(); this.J = D.j.map(p => V3(...p)); this.uB = Array.from({ length: NB * 3 }, () => new T.Vector4()); this.U = { uIn: { value: 1 }, uBlood: { value: 0 }, uFrost: { value: 0 }, uCold: { value: .5 }, uEm: { value: new T.Color(0, 0, 0) } }; this.parts = []; this.mats = [];
    const fw = V3(...D.fw), pl = V3(...D.palm), up = pl.clone().negate(), x = V3().crossVectors(up, fw.clone().negate()).normalize(); // hedef: ileri -Z, el sırtı +Y
    this.B = new T.Matrix4().makeBasis(x, up, fw.clone().negate()).transpose(); this.BQ = new T.Quaternion().setFromRotationMatrix(this.B); this.ax = V3(...D.ax).applyQuaternion(this.BQ); this.tx = V3(...D.tx).applyQuaternion(this.BQ); this.R = this.J.map(j => j.clone().sub(this.J[1]).applyQuaternion(this.BQ));
    this.cur = HPOSE.bos.flat(); this.tgt = this.cur.slice(); this.wrist = V3(); this.o = {}; D.m.forEach((m, i) => { const me = Human.prototype.add.call(this, m, 'el' + s + i, { skin: 0xffffff, coat: 0x2c3238, scarf: 0x1d1f22 }); me.renderOrder = 1; }); this.set(1);
  }
  pose(n) { this.tgt = (HPOSE[n] || HPOSE.bos).flat(); }
  setIn(v) { this.U.uIn.value = v; }
  set(k = 1) {
    for (let i = 0; i < 16; i++) this.cur[i] += (this.tgt[i] - this.cur[i]) * k; const c = this.cur, WQ = this._q = this._q || Array.from({ length: 17 }, () => new T.Quaternion()), WP = this._p = this._p || Array.from({ length: 17 }, () => V3()), R = this.R, q = _hq[2];
    WQ[1].set(0, 0, 0, 1); WP[1].set(0, 0, 0); _he.set(-this.wrist.x, -this.wrist.y, -this.wrist.z, 'YXZ'); WQ[0].setFromEuler(_he); WP[0].copy(R[0]).applyQuaternion(WQ[0]);
    for (let f = 0; f < 5; f++) for (let j = 0; j < 3; j++) { const i = 2 + f * 3 + j, p = j ? i - 1 : 1; const a = c[f * 3 + j]; if (f === 0) { q.setFromAxisAngle(this.tx, a); if (!j) { _hq[3].setFromAxisAngle(_hv[3].set(0, 0, -1), this.k * c[15] * -.9); q.premultiply(_hq[3]); } } else q.setFromAxisAngle(this.ax, a); WQ[i].copy(WQ[p]).multiply(q); WP[i].copy(R[i]).sub(R[p]).applyQuaternion(WQ[p]).add(WP[p]); }
    for (let i = 0; i < 17; i++) { q.copy(WQ[i]).multiply(this.BQ); _hm.makeRotationFromQuaternion(q); const e = _hm.elements, j = this.J[i], w = WP[i]; const X = w.x - (e[0] * j.x + e[4] * j.y + e[8] * j.z), Y = w.y - (e[1] * j.x + e[5] * j.y + e[9] * j.z), Z = w.z - (e[2] * j.x + e[6] * j.y + e[10] * j.z); this.uB[i * 3].set(e[0], e[4], e[8], X); this.uB[i * 3 + 1].set(e[1], e[5], e[9], Y); this.uB[i * 3 + 2].set(e[2], e[6], e[10], Z); }
  }
}
