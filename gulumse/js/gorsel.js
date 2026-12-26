// Goruntu isleme: HDR, isilti, renk, maske gorunumu, hasar; toz ve isik huzmeleri
import * as THREE from 'three';
import { ayar, kalite, zaman, kis, yak, V3 } from './cekirdek.js';
import { sahne, D } from './dunya.js';
export let cizer; export const kam = new THREE.PerspectiveCamera(75, 1, .05, 160); kam.rotation.order = 'YXZ';
export const E = { maske: 0, tehlike: 0, hasar: 0, kararti: 1, parazit: 0, su: 0, sars: 0, poz: 1, buz: 0, izle: 0 };
let hdr, par = [], bw, bh, olcek = 1, ko, ks, tamK;
const tq = new THREE.Mesh(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3))); tq.frustumCulled = false; const tk = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), ts = new THREE.Scene(); ts.add(tq);
const vs = 'varying vec2 u;void main(){u=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}';
const mt = (fs, U) => new THREE.ShaderMaterial({ vertexShader: vs, fragmentShader: fs, uniforms: U, depthTest: false, depthWrite: false });
const mAsagi = mt(`varying vec2 u;uniform sampler2D t;uniform vec2 p;uniform float e;void main(){vec3 a=texture2D(t,u+p*vec2(-1,-1)).rgb,b=texture2D(t,u+p*vec2(1,-1)).rgb,c=texture2D(t,u+p*vec2(-1,1)).rgb,d=texture2D(t,u+p*vec2(1,1)).rgb,m=texture2D(t,u).rgb;
  if(e>0.){vec4 w=1./(1.+vec4(max(a.r,max(a.g,a.b)),max(b.r,max(b.g,b.b)),max(c.r,max(c.g,c.b)),max(d.r,max(d.g,d.b))));vec3 k=(a*w.x+b*w.y+c*w.z+d*w.w)/dot(w,vec4(1.));k=min(k,vec3(24.));float l=max(k.r,max(k.g,k.b));gl_FragColor=vec4(k*smoothstep(e*.55,e*1.6,l),1.);}else gl_FragColor=vec4((a+b+c+d)*.2+m*.2,1.);}`, { t: { value: null }, p: { value: new THREE.Vector2() }, e: { value: 0 } });
const mYukari = mt(`varying vec2 u;uniform sampler2D t;uniform vec2 p;void main(){vec3 c=vec3(0.);c+=texture2D(t,u+p*vec2(-1,-1)).rgb+texture2D(t,u+p*vec2(1,-1)).rgb+texture2D(t,u+p*vec2(-1,1)).rgb+texture2D(t,u+p*vec2(1,1)).rgb;c+=2.*(texture2D(t,u+p*vec2(-1,0)).rgb+texture2D(t,u+p*vec2(1,0)).rgb+texture2D(t,u+p*vec2(0,1)).rgb+texture2D(t,u+p*vec2(0,-1)).rgb);c+=4.*texture2D(t,u).rgb;gl_FragColor=vec4(c/16.,1.);}`, { t: { value: null }, p: { value: new THREE.Vector2() } }); mYukari.blending = THREE.AdditiveBlending; mYukari.transparent = true;
const mSon = mt(`varying vec2 u;uniform sampler2D t;uniform sampler2D b;uniform float zm,isi,kum,sap,mas,teh,has,kar,prz,su,poz,en,izl;
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec2 q=u,c=q-.5;float r2=dot(c,c);
 if(su>0.)q+=vec2(sin(q.y*22.+zm*2.6),cos(q.x*19.+zm*2.2))*.0045*su;
 if(prz>0.){float s=h(vec2(floor(q.y*70.),floor(zm*24.)));q.x+=(s-.5)*.09*prz*step(.72,h(vec2(floor(q.y*14.),floor(zm*13.))));}
 vec2 k=c*r2*(.010*sap+.05*has+.03*prz);vec3 o=vec3(texture2D(t,q+k).r,texture2D(t,q).g,texture2D(t,q-k).b);
 o+=texture2D(b,q).rgb*isi;o*=poz;
 float g=dot(o,vec3(.3,.6,.1));o=mix(vec3(g),o,1.08);o=aces(o*1.12);
 o=pow(o,vec3(1./2.2));o=mix(o,o*o*(3.-2.*o),.22);o=mix(o,vec3(dot(o,vec3(.33)))*vec3(1.,.93,.9),teh*.30);
 float v=1.-smoothstep(.16,.95,r2*(1.55+teh*.9));o*=mix(1.,v,.82);
 o=mix(o,vec3(.42,.0,.01)*(1.-.4*g),has*smoothstep(.05,.5,r2)*.95);
 o+=vec3(.9,.03,.02)*izl*smoothstep(.13,.55,r2)*(.32+.1*sin(zm*9.));
 if(mas>0.){vec2 m=c*vec2(en,1.);vec2 l=(m-vec2(-.33,.02))*vec2(1.,1.28),r=(m-vec2(.33,.02))*vec2(1.,1.28);float d=min(length(l),length(r))-.36;d=min(d,max(abs(m.x)-.2,abs(m.y+.0)-.10));d+=(1.-mas)*-.9;float e=smoothstep(-.02,.05,d);vec3 kg=vec3(.030,.026,.022)*(1.+.5*h(floor(gl_FragCoord.xy*.5)));o=mix(o,kg,e);o=mix(o,o*vec3(.86,1.06,1.04)+vec3(0.,.012,.014),mas*(1.-e));}
 float n=h(gl_FragCoord.xy+fract(zm*7.13)*511.)-.5;o+=n*(kum*.055*(1.-.6*g)+.006+prz*.16);
 o*=1.-kar;gl_FragColor=vec4(o,1.);}`, { t: { value: null }, b: { value: null }, zm: { value: 0 }, isi: { value: .8 }, kum: { value: 1 }, sap: { value: 1 }, mas: { value: 0 }, teh: { value: 0 }, has: { value: 0 }, kar: { value: 0 }, prz: { value: 0 }, su: { value: 0 }, poz: { value: 1 }, en: { value: 1.7 }, izl: { value: 0 } });
export function kur(tuval) {
  cizer = new THREE.WebGLRenderer({ canvas: tuval, antialias: !kalite().post, powerPreference: 'high-performance', stencil: false, depth: true }); cizer.outputColorSpace = THREE.SRGBColorSpace; cizer.toneMapping = kalite().post ? THREE.NoToneMapping : THREE.ACESFilmicToneMapping; cizer.info.autoReset = false; cizer.shadowMap.enabled = ayar.golge > 0; cizer.shadowMap.type = THREE.PCFShadowMap; ko = document.getElementById('perdeCss'); ks = document.getElementById('maskeCss'); boyut(); addEventListener('resize', boyut); return cizer;
}
export function boyut() {
  const k = kalite(), w = innerWidth, h = innerHeight, d = Math.min(devicePixelRatio || 1, k.dpr) * ayar.olcek / 100 * olcek; cizer.setPixelRatio(d); cizer.setSize(w, h, false); kam.aspect = w / h; bw = Math.max(2, Math.floor(w * d)); bh = Math.max(2, Math.floor(h * d)); mSon.uniforms.en.value = w / h; if (D.halo) D.halo.material.uniforms.uY.value = bh;
  hdr?.dispose(); par.forEach(p => p.dispose()); par = []; hdr = null; if (!k.post) return;
  hdr = new THREE.WebGLRenderTarget(bw, bh, { type: THREE.HalfFloatType, samples: k.msaa, depthBuffer: true }); let a = bw, b = bh; for (let i = 0; i < (k.k ? 5 : 6); i++) { a = Math.max(2, a >> 1); b = Math.max(2, b >> 1); par.push(new THREE.WebGLRenderTarget(a, b, { type: THREE.HalfFloatType, depthBuffer: false })); }
}
const gecir = (m, h) => { tq.material = m; cizer.setRenderTarget(h); cizer.render(ts, tk); };
let kt = 0, ks_ = 0; const sr = V3(), so = new THREE.Euler();
export function ciz(dt, gercek) {
  // cozunurlugu kare hizina gore ayarla
  if (ayar.otoOlcek && gercek > 0 && gercek < .2) { kt += gercek; ks_++; if (kt > 2.2) { const f = ks_ / kt; let y = olcek; if (f < 27) y = Math.max(.55, olcek - .12); else if (f < 40 && ayar.kalite < 2) y = Math.max(.6, olcek - .06); else if (f > 56 && olcek < 1) y = Math.min(1, olcek + .05); if (Math.abs(y - olcek) > .01) { olcek = y; boyut(); } kt = ks_ = 0; } }
  const sg = E.sars * ayar.sarsinti / 100, p0 = sr.copy(kam.position), r0 = so.copy(kam.rotation); if (sg > .001) { const z = zaman.t * 31; kam.position.x += Math.sin(z * 1.3) * sg * .05; kam.position.y += Math.sin(z * 1.7 + 2) * sg * .05; kam.rotation.z += Math.sin(z * 1.1 + 1) * sg * .02; kam.rotation.x += Math.sin(z * 1.9) * sg * .012; } E.sars = yak(E.sars, 0, 2.6, dt);
  if (Math.abs(kam.fov - E.fov) > .01) { kam.fov = E.fov; } kam.updateProjectionMatrix(); cizer.info.reset(); const U = mSon.uniforms;
  if (hdr) {
    cizer.setRenderTarget(hdr); cizer.render(sahne, kam);
    if (ayar.isilti) { let k = hdr; par.forEach((p, i) => { mAsagi.uniforms.t.value = k.texture; mAsagi.uniforms.p.value.set(.75 / k.width, .75 / k.height); mAsagi.uniforms.e.value = i ? 0 : .75; gecir(mAsagi, p); k = p; }); cizer.autoClear = false; for (let i = par.length - 1; i > 0; i--) { mYukari.uniforms.t.value = par[i].texture; mYukari.uniforms.p.value.set(1 / par[i].width, 1 / par[i].height); gecir(mYukari, par[i - 1]); } cizer.autoClear = true; }
    U.t.value = hdr.texture; U.b.value = par[0].texture; U.zm.value = zaman.t % 100; U.isi.value = ayar.isilti ? .20 : 0; U.kum.value = ayar.kum ? 1 : 0; U.sap.value = ayar.sapma ? 1 : 0; U.mas.value = E.maske; U.teh.value = E.tehlike; U.has.value = E.hasar; U.kar.value = E.kararti; U.prz.value = E.parazit * (ayar.isikYanip ? 1 : .3); U.su.value = E.su; U.poz.value = E.poz * ayar.parlak / 100 * 1.55; U.izl.value = E.izle; gecir(mSon, null);
  } else { cizer.toneMappingExposure = E.poz * ayar.parlak / 100 * 1.9; cizer.setRenderTarget(null); cizer.render(sahne, kam); ko.style.opacity = E.kararti; ks.style.opacity = E.maske; ks.dataset.h = E.hasar > .2 || E.izle > .3 ? 1 : 0; }
  kam.position.copy(p0); kam.rotation.copy(r0); E.hasar = yak(E.hasar, 0, 1.1, dt); E.parazit = yak(E.parazit, 0, 3.5, dt);
}
// ---- toz
let toz, huz;
export function tozKur() {
  const n = kalite().k ? 260 : 700, p = new Float32Array(n * 3).map(() => Math.random() * 14 - 7), g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); toz = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uT: { value: 0 }, uO: { value: V3() }, uR: { value: new THREE.Color() }, uF: { value: V3() }, uFG: { value: 0 }, uY: { value: 700 } }, vertexShader: `uniform float uT,uFG,uY;uniform vec3 uO,uF;varying float vA;void main(){vec3 p=position+vec3(sin(uT*.13+position.y*3.),-uT*.05+sin(uT*.2+position.x),cos(uT*.11+position.x*2.))*.6;p=mod(p-uO+7.,14.)-7.;float d=length(p);vec3 w=p+uO;vec4 m=viewMatrix*vec4(w,1.);float k=smoothstep(.86,.97,dot(normalize(p),uF))*uFG/(1.+d*d*.12);vA=(.10+k*1.6)*smoothstep(7.,3.,d)*smoothstep(.5,1.8,d)*step(w.y,20.);gl_Position=projectionMatrix*m;gl_PointSize=uY*.0042*(1.+fract(position.x*7.)*1.4)/max(.6,-m.z)*1.6;}`, fragmentShader: `uniform vec3 uR;varying float vA;void main(){float r=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(uR*vA*smoothstep(1.,.2,r),1.);}` })); toz.frustumCulled = false; toz.renderOrder = 7; sahne.add(toz);
  // atrium ay huzmesi ve sahne isigi
  const hm = (r, i) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: 2, blending: THREE.AdditiveBlending, uniforms: { uR: { value: new THREE.Color(r) }, uI: { value: i }, uT: { value: 0 } }, vertexShader: 'varying vec2 vU;varying vec3 vN;varying vec3 vP;void main(){vU=uv;vN=normalMatrix*normal;vec4 p=modelViewMatrix*vec4(position,1.);vP=p.xyz;gl_Position=projectionMatrix*p;}', fragmentShader: 'uniform vec3 uR;uniform float uI,uT;varying vec2 vU;varying vec3 vN;varying vec3 vP;void main(){float k=abs(dot(normalize(vN),normalize(vP)));float a=pow(k,2.2)*smoothstep(0.,.35,vU.y)*smoothstep(1.02,.75,vU.y)*(.85+.15*sin(vU.x*40.+uT*.4))*smoothstep(1.,5.,length(vP));gl_FragColor=vec4(uR*a*uI,1.);}' });
  huz = []; const hz = (oda, renk, i, k, r0, r1, h, x, y, z, rx = 0, rz = 0) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, 28, 1, true), hm(renk, i)); m.position.set(x, y, z); m.rotation.set(rx, 0, rz); huz.push([oda, m, k]); };
  hz('avlu', 0x6f98e0, .075, 'A', 4.4, 5.2, 16, -2.4, 7, -2, .215, -.29); hz('avlu', 0x6f98e0, .05, 'A', 2.6, 3.2, 16, 6.5, 7, 6, .215, -.29); hz('avlu', 0xffd8a0, .15, 'B', .12, 2.1, 5.2, -15.5, 2.7, -22.4, .72); hz('tiyatro', 0xffe0b0, .11, 'B', .3, 2.4, 9.5, 53, 5.2, -17, 0, -.35); hz('fabrika', 0xffb860, .07, 'B', .3, 2.6, 6, -47.5, 3.2, 20.4); hz('guven', 0xbfe4ff, .06, 'B', .25, 1.3, 3, 1.6, 1.7, 48.9);
  for (const [x, z] of [[-10, -66], [11, -64], [0, -61], [0, -78], [20, -72], [-20, -74], [12, -90], [-13, -92]]) hz('tank', 0x2fb4d8, .09, 'A', .8, 3.8, 18, x, 5, z); for (const [x, z] of [[-16, -138], [17, -140], [0, -134], [0, -152], [-28, -150]]) hz('derin', 0x2890c0, .10, 'A', 1.2, 5.6, 24, x, 6, z);
  huz.forEach(h => { h[1].renderOrder = 5; h[1].userData.i = h[1].material.uniforms.uI.value; sahne.add(h[1]); });
}
export function tozGuncelle(fener, yon) {
  if (!toz) return; toz.visible = ayar.toz; const U = toz.material.uniforms, o = D.odalar[D.suan]; U.uT.value = zaman.t; U.uO.value.copy(kam.position); U.uF.value.copy(yon); U.uFG.value = fener; U.uY.value = bh; U.uR.value.setRGB(.05 + o.mA.r * o.gA.r + o.mB.r * o.gB.r, .05 + o.mA.g * o.gA.g + o.mB.g * o.gB.g, .05 + o.mA.b * o.gA.b + o.mB.b * o.gB.b).multiplyScalar(.5); if (fener > .1) U.uR.value.addScalar(.10);
  for (const [od, m, k] of huz) { m.visible = D.gor.has(od) && kalite().post; const q = D.odalar[od], g = k === 'A' ? q.gA : q.gB; m.material.uniforms.uI.value = m.userData.i * g.r; m.material.uniforms.uT.value = zaman.t; }
}
