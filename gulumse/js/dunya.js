// Harita, pismis isik, malzemeler, oda gorunurlugu, isik sondalari
import * as THREE from 'three';
import { GLTFLoader } from './vendor/GLTFLoader.js';
import { V3, kis, kar, yak, ayar, kalite, zaman, rast } from './cekirdek.js';
import { atlasDoku } from './dil.js';
// Fener yakindaki duvari patlatmasin: ters kare dususu yakinda yumusatilir
THREE.ShaderChunk.lights_pars_begin = THREE.ShaderChunk.lights_pars_begin.replace('1.0 / max( pow( lightDistance, decayExponent ), 0.01 )', '1.0 / ( pow( lightDistance, decayExponent ) + 8.0 )');
export const sahne = new THREE.Scene();
export const D = { odalar: {}, engel: [], yer: {}, kart: [], lamba: [], atlas: {}, nesne: {}, suan: 'guven', gor: new Set() };
const gl = new GLTFLoader(), tl = new THREE.TextureLoader(), dk = {};
let R;
export const kur = r => { R = r; };
export function doku(yol, { srgb = true, tekrar = true, ani = 4 } = {}) {
  if (dk[yol]) return dk[yol];
  const t = tl.load(yol); t.flipY = false; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; if (tekrar) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = kalite().k ? Math.min(ani, 2) : ani * 2; return dk[yol] = t;
}
const dy = (ad, ek) => `doku/${kalite().k ? 'k/' : ''}${ad}${ek}.webp`;
export const ortak = { uT: { value: 0 }, uMaske: { value: 0 }, uKostik: { value: 1 }, uFlas: { value: new THREE.Color(0, 0, 0) } };
// odalar arasi gecitler: [a, b, x0, x1, y1, z0, z1]; cam: arasi cam, hep gorunur
const GEC = [['guven', 'servis', -.7, .7, 2.2, 42, 42.4], ['servis', 'pano', -2.4, -2, 2.2, 35.6, 37.2], ['servis', 'avlu', -1.6, 1.6, 2.6, 32, 32.4], ['avlu', 'fabrika', -28.4, -28, 3.6, 15, 21], ['avlu', 'atolye', -28.4, -28, 2.8, -.8, 2.2], ['avlu', 'poised', -28.4, -28, 3.6, -19, -14], ['avlu', 'parti', 28, 28.4, 3.6, 14, 20], ['avlu', 'atari', 28, 28.4, 3.2, -1, 3], ['avlu', 'tiyatro', 28, 28.4, 3.8, -19, -14], ['avlu', 'akvaryum', -3.9, 3.9, 4.6, -32.6, -32], ['akvaryum', 'tunel', -2.4, 2.4, 3.2, -58.2, -58], ['tunel', 'izleme', -2.4, 2.4, 3.2, -98.8, -98.4], ['izleme', 'bakim', 20, 20.4, 3, -114, -111], ['depo', 'arsiv', 132, 132.4, 3, -1.6, 1.6], ['arsiv', 'besik', 152, 154.4, 3, -1.6, 1.6]];
const CAM = [['akvaryum', 'tank'], ['tunel', 'tank'], ['izleme', 'tank'], ['izleme', 'derin']], KOM = {};
for (const [a, b, ...k] of GEC) { (KOM[a] ??= []).push([b, k]); (KOM[b] ??= []).push([a, k]); } for (const [a, b] of CAM) (KOM[a] ??= []).push([b, null]);
export const kapali = new Set();     // 'servis-atrium' gibi kapali gecitler; arkasi cizilmez
const OZ = {
  guven: { sis: [.012, .015, .017, .010] }, servis: { sis: [.012, .014, .013, .012] }, pano: { sis: [.010, .013, .013, .012] }, avlu: { sis: [.017, .021, .034, .0095], islak: .5 }, atolye: { sis: [.016, .015, .010, .010] }, fabrika: { sis: [.024, .015, .013, .011] }, poised: { sis: [.022, .011, .018, .012] }, parti: { sis: [.025, .015, .015, .012] }, atari: { sis: [.014, .010, .030, .013] }, tiyatro: { sis: [.022, .009, .010, .011] },
  akvaryum: { sis: [.006, .022, .032, .016], islak: .9, su: .5 }, tunel: { sis: [.004, .030, .040, .016], islak: .7, su: 1 }, tank: { sis: [.004, .050, .064, .036], su: 1.6 }, izleme: { sis: [.005, .022, .032, .012], islak: .9, su: .7 }, derin: { sis: [.003, .034, .050, .032], su: 1.3 }, bakim: { sis: [.016, .013, .011, .018], islak: .8 }, depo: { sis: [.013, .010, .016, .020] }, arsiv: { sis: [.018, .014, .010, .012] }, besik: { sis: [.018, .006, .010, .012], islak: .4 },
};
// ---- golgelendirici yamasi
const SUS = /* glsl */`
float kostik(vec2 p,float t){vec2 i=p;float c=1.;for(int n=0;n<3;n++){float a=t*(1.-(3.5/float(n+1)));i=p+vec2(cos(a-i.x)+sin(a+i.y),sin(a-i.y)+cos(a+i.x));c+=1./length(vec2(p.x/(sin(i.x+a)*200.),p.y/(cos(i.y+a)*200.)));}c/=3.;c=1.17-pow(c,1.4);return pow(abs(c),8.);}`;
export function yama(m, tip, U, { islak = false, ek = '', on = false, tuy = false, dt = false } = {}) {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, ortak, U);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
varying vec3 vWp;
${tip === 'd' ? 'attribute vec2 uv1;varying vec2 vLm;' : tip === 'k' ? 'attribute vec4 _isika;attribute vec4 _isikb;varying vec3 vIA;varying vec3 vIB;' : ''}`)
      .replace('#include <worldpos_vertex>', `#include <worldpos_vertex>
#ifdef USE_INSTANCING
vWp=(modelMatrix*instanceMatrix*vec4(transformed,1.)).xyz;
#else
vWp=(modelMatrix*vec4(transformed,1.)).xyz;
#endif
${tip === 'd' ? 'vLm=uv1;' : tip === 'k' ? 'vIA=pow(_isika.rgb,vec3(2.2));vIB=pow(_isikb.rgb,vec3(2.2));' : ''}`);
    if (tuy) s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
uniform sampler2D uTk;uniform float uTn;uniform float uTb;uniform float uT;varying float vH;`).replace('#include <begin_vertex>', `vH=(float(gl_InstanceID)+1.)/uTn;float bo_=texture2D(uTk,uv).r*uTb;vec3 transformed=position+normal*bo_*vH+vec3(sin(uT*1.7+position.y*9.)*.05,-.42*vH,.06)*bo_*vH;`);
    let f = s.fragmentShader; if (tuy) f = f.replace('#include <map_fragment>', `#include <map_fragment>
{float bo_=texture2D(uTk,vMapUv).r;if(bo_<.05)discard;vec2 g_=vMapUv*uTs,i_=floor(g_),f_=fract(g_)-.5;float r_=hs2(i_),d_=length(f_-(vec2(hs2(i_+3.1),hs2(i_+7.7))-.5)*.55)*2.,k_=(1.-vH*vH)*1.12+.10;float a_=smoothstep(k_+.12,k_-.12,d_)*step(vH*.88,r_*.75+.25);
if(a_<uTe)discard;diffuseColor.a=a_;diffuseColor.rgb*=mix(.42,1.28,vH)*(.86+.28*hs2(i_+1.3));}`).replace('#include <common>', '#include <common>\nuniform sampler2D uTk;uniform float uTs;uniform float uTe;varying float vH;'); if (dt) f = f.replace('#include <map_fragment>', '{vec3 a_=texture2D(map,vMapUv).rgb,b_=texture2D(map,mat2(.6,.8,-.8,.6)*vMapUv*.41+.37).rgb;float w_=smoothstep(.25,.75,gr2(vWp.xz*.55+vWp.y*.8+3.));vec3 c_=mix(a_,b_,w_);diffuseColor.rgb*=pow(c_,vec3(.70))*.80;}'); if (on) f = f.replace('#include <map_fragment>', '{vec4 a_=texture2D(map,vMapUv);a_.rgb/=pow(max(a_.a,.02),2.2);diffuseColor*=a_;}');
    f = f.replace('#include <common>', `#include <common>
varying vec3 vWp;uniform float uT;uniform vec4 uSis;uniform vec3 uOrt;uniform vec3 uKMin;uniform vec3 uKMax;uniform float uSu;uniform float uIslak;uniform vec3 uFlas;
${tip === 'd' ? 'varying vec2 vLm;uniform sampler2D uLA;uniform sampler2D uLB;' : tip === 'k' ? 'varying vec3 vIA;varying vec3 vIB;' : 'uniform vec3 uKup[6];'}
${tip === 'd' || tip === 'k' ? 'uniform vec3 uGA;uniform vec3 uGB;' : ''}
${tip === 's' ? 'uniform sampler2D uX;uniform float uKan;uniform float uEm;uniform vec3 uEmR;uniform float uFlasK;' : ''}
float hs2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float gr2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs2(i),hs2(i+vec2(1,0)),f.x),mix(hs2(i+vec2(0,1)),hs2(i+vec2(1,1)),f.x),f.y);}
#ifdef SU
${SUS}
#endif`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor=roughness;float su_=0.;
#ifdef USE_NORMALMAP
vec4 nPz=texture2D(normalMap,vNormalMapUv);roughnessFactor*=nPz.b;
#endif
${tip === 's' ? 'vec3 x_=texture2D(uX,vMapUv).rgb;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.15,.003,.005),x_.r*uKan);roughnessFactor=mix(roughnessFactor,.16,x_.r*uKan);' : ''}
#ifdef ISLAK
{float g=gr2(vWp.xz*.55)*.62+gr2(vWp.xz*1.7+7.)*.28+gr2(vWp.xz*5.)*.10;su_=smoothstep(1.02-uIslak*.62,1.10-uIslak*.62,g+.18)*step(.5,abs(normalize(cross(dFdx(vWp),dFdy(vWp))).y));roughnessFactor=mix(roughnessFactor,.045,su_);diffuseColor.rgb*=1.-.45*su_;}
#endif`)
      .replace('#include <normal_fragment_maps>', `
#ifdef USE_NORMALMAP
vec3 mapN;mapN.xy=(nPz.xy*2.-1.)*normalScale*(1.-su_*.93);mapN.z=sqrt(max(.02,1.-dot(mapN.xy,mapN.xy)));normal=normalize(tbn*mapN);
#endif`)
      .replace('#include <lights_fragment_maps>', `
vec3 wn=normalize((vec4(normal,0.)*viewMatrix).xyz);
${tip === 'd' ? 'vec3 pA=pow(texture2D(uLA,vLm).rgb,vec3(2.2))*uGA,pB=pow(texture2D(uLB,vLm).rgb,vec3(2.2))*uGB;' : tip === 'k' ? 'vec3 pA=vIA*uGA,pB=vIB*uGB;' : 'vec3 n2=wn*wn;vec3 pA=n2.x*(wn.x>0.?uKup[0]:uKup[1])+n2.y*(wn.y>0.?uKup[2]:uKup[3])+n2.z*(wn.z>0.?uKup[4]:uKup[5]),pB=vec3(0.);'}
#ifdef SU
pA*=1.+uSu*(kostik(mod(vWp.xz*1.1+wn.xz*2.+vWp.y*.35,6.28318)-250.,uT*.55)*1.5-.35);
#endif
vec3 pisik=pA+pB+uFlas;
irradiance+=pisik*PI;
#if defined(USE_ENVMAP)&&defined(ENVMAP_TYPE_PMREM)
{vec3 r_=reflect(-geometryViewDir,normal);r_=normalize(mix(r_,normal,pow4(material.roughness)));r_=normalize((vec4(r_,0.)*viewMatrix).xyz);
vec3 a_=(uKMax-vWp)/r_,b_=(uKMin-vWp)/r_;vec3 m_=max(a_,b_);float t_=max(0.,min(m_.x,min(m_.y,m_.z)));vec3 yon=normalize(vWp+r_*t_-(uKMin+uKMax)*vec3(.5,.0,.5)-vec3(0.,1.6,0.));
float ort=dot(uOrt,vec3(.333))+1e-4,ay=dot(pisik,vec3(.333));
radiance+=textureLod(envMap,envMapRotation*yon,roughnessToMip(material.roughness)).rgb*envMapIntensity*clamp(ay/ort,0.,1.7);}
#endif`)
      .replace('#include <aomap_fragment>', tip === 's' ? 'reflectedLight.indirectDiffuse*=x_.b;reflectedLight.indirectSpecular*=x_.b*x_.b;totalEmissiveRadiance+=diffuseColor.rgb*uEmR*x_.g*uEm;{float k_=1.-saturate(dot(normal,geometryViewDir));reflectedLight.indirectDiffuse+=diffuseColor.rgb*pisik*k_*k_*k_*1.2;}' : '')
      .replace('#include <tonemapping_fragment>', `${ek}
{float u_=length(vViewPosition);gl_FragColor.rgb=mix(uSis.rgb,gl_FragColor.rgb,exp(-u_*uSis.w));}
#include <tonemapping_fragment>`).replace('#include <fog_fragment>', '');
    s.fragmentShader = f;
  };
  const df = m.defines ??= {}; if (dt) df.DT = 1; if (islak) df.ISLAK = 1; if (U.uSu?.value > 0 && !(ayar.kalite === 0)) df.SU = 1;
  m.customProgramCacheKey = () => tip + (df.SU || 0) + (df.ISLAK || 0) + ek + (on ? 'o' : '') + (tuy ? 't' : '') + (dt ? 'D' : '');
  return m;
}
const dtS = new Set(['siva', 'beton', 'metal', 'kaya']), puan = new Set(['karo', 'beton', 'metal']);
const ozel = {};    // vana, dugme gibi nesnelerin rengi
function malzeme(ad, tip, o) {
  const U = o.U, dos = (c, x = {}) => yama(new THREE.MeshStandardMaterial({ vertexColors: true, map: doku(dy(c, '_c')), normalMap: doku(dy(c, '_n'), { srgb: false }), metalness: 0, roughness: 1, ...x }), tip, U, { dt: tip === 'd' && dtS.has(c), islak: tip === 'd' && puan.has(c) && (o.oz.islak || 0) > 0 });
  const atl = (c, { e = {}, ...x } = {}) => yama(new THREE.MeshStandardMaterial({ vertexColors: true, map: atlasDoku[c], transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, roughness: .85, ...x }), tip, U, { ...e, on: c !== 'afis' });
  const isik = (kat, x = {}) => new THREE.ShaderMaterial({ uniforms: { ...ortak, uG: kat === 'A' ? U.uHA : U.uHB, uSis: U.uSis, uDoku: { value: null }, uK: { value: 2.2 } }, vertexColors: true, vertexShader: `varying vec2 vU;varying vec3 vC;varying float vZ;void main(){vU=uv;vC=color.rgb;vec4 p=modelViewMatrix*vec4(position,1.);vZ=-p.z;gl_Position=projectionMatrix*p;}`, fragmentShader: `uniform vec3 uG;uniform vec4 uSis;uniform float uK;varying vec3 vC;varying float vZ;void main(){gl_FragColor=vec4(mix(uSis.rgb,vC*uG*uK+vC*.03,exp(-vZ*uSis.w)),1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}`, ...x });
  const lev = (kat, tx, k = 1.6) => { const m = isik(kat, { toneMapped: true, fragmentShader: `uniform vec3 uG;uniform sampler2D uDoku;uniform float uK;uniform vec4 uSis;varying vec2 vU;varying float vZ;void main(){vec3 c=texture2D(uDoku,vU).rgb;gl_FragColor=vec4(mix(uSis.rgb,c*(uG*uK+.05),exp(-vZ*uSis.w)),1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` }); m.uniforms.uDoku.value = tx; m.uniforms.uK.value = k; return m; };
  switch (ad) {
    case 'cizim': return atl('cizim'); case 'kan': { const m = atl('kan', { roughness: .22 }); m.userData.kan = true; return m; } case 'afis': return atl('afis', { transparent: false, depthWrite: true, roughness: .5 });
    case 'gizli': return atl('cizim', { blending: THREE.NormalBlending, e: { ek: 'gl_FragColor.rgb=diffuseColor.rgb*1.5+vec3(.0,.05,.05);gl_FragColor.a*=uMaskeG;' } });
    case 'tabelaA': return lev('A', atlasDoku.afis, 2.4); case 'tabelaB': return lev('B', atlasDoku.afis, 2.4);
    case 'isikA': return isik('A'); case 'isikB': return isik('B'); case 'isik0': return isik('A', { uniforms: { ...ortak, uG: { value: new THREE.Color(.1, .1, .1) }, uSis: U.uSis, uK: { value: 1 } } });
    case 'ekran': return lev('A', D.ekran || (D.ekran = bosDoku()), 1.7); case 'ekran_yuz': return lev('A', D.ekranYuz || (D.ekranYuz = bosDoku()), 2);
    case 'cam': case 'cam_tunel': return yama(new THREE.MeshStandardMaterial({ color: 0x9fd8e0, transparent: true, opacity: ad === 'cam' ? .10 : .07, roughness: .04, depthWrite: false, side: ad === 'cam' ? 2 : 0, envMapIntensity: 1.6 }), tip, U, { ek: `{float k_=1.-abs(dot(normalize(vViewPosition),normal));gl_FragColor.a=min(.55,opacity+.35*k_*k_*k_+dot(outgoingLight,vec3(.25)));}` });
    case 'su_kan': return yama(new THREE.MeshStandardMaterial({ color: 0x2c0206, roughness: .06, normalMap: doku(dy('kum', '_n'), { srgb: false }), normalScale: new THREE.Vector2(.12, .12) }), tip, U);
    case 'su_yuz': return new THREE.ShaderMaterial({ side: 2, uniforms: { ...ortak, uSis: U.uSis, uG: U.uHA, uZs: { value: 1e3 } }, vertexShader: 'varying vec3 vW;varying float vZ;void main(){vW=(modelMatrix*vec4(position,1.)).xyz;vec4 p=modelViewMatrix*vec4(position,1.);vZ=length(p.xyz);gl_Position=projectionMatrix*p;}', fragmentShader: `varying vec3 vW;varying float vZ;uniform float uT;uniform vec4 uSis;uniform vec3 uG;uniform float uZs;${SUS}\nvoid main(){if(vW.z>uZs)discard;float k=kostik(mod(vW.xz*.42,6.28318)-250.,uT*.5);gl_FragColor=vec4(mix(uSis.rgb,(vec3(.02,.20,.26)+vec3(.35,.8,.85)*k)*uG,exp(-vZ*uSis.w*.8)),1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` });
    case 'ayna': return dos('metal', { metalness: .8, roughness: .16, color: 0xdfe8f0, emissive: 0x1c242c }); case 'metal': case 'panel': case 'kepenk': return dos(ad, { metalness: .28 });
    default: return dos(ad);
  }
}
function bosDoku() { const c = document.createElement('canvas'); c.width = c.height = 512; const t = new THREE.CanvasTexture(c); t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; return t; }
export const ekUni = { uMaskeG: ortak.uMaske };
export async function veriYukle() {
  const [h, a] = await Promise.all(['harita/harita.json', 'doku/atlas.json'].map(u => fetch(u).then(r => r.json()))); D.engel = h.engel; D.yer = h.yer; D.kart = h.kart; D.atlas = a; D.lamba = h.lamba;
  for (const [ad, o] of Object.entries(h.odalar)) {
    const [x0, x1, z0, z1, y1] = o.k, oz = OZ[ad], n = o.p.n[0] * o.p.n[1] * 6, P = [new Float32Array(n * 3), new Float32Array(n * 3)], mA = new THREE.Color(), mB = new THREE.Color();
    for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { P[0][i * 3 + k] = (o.p.v[i * 6 + k] / 1000) ** 2; P[1][i * 3 + k] = (o.p.v[i * 6 + 3 + k] / 1000) ** 2; }
    let sA = 0, sB = 0; for (let i = 0; i < n * 3; i++) { sA += P[0][i]; sB += P[1][i]; } mA.setScalar(sA / n / 3); mB.setScalar(sB / n / 3);
    const od = D.odalar[ad] = { ad, k: o.k, m: o.m, s: o.s, pn: o.p.n, P, oz, mA, mB, gA: new THREE.Color(1, 1, 1), gB: new THREE.Color(0, 0, 0), hA: new THREE.Color(1, 1, 1), hB: new THREE.Color(0, 0, 0), titre: 0, titreB: 0, kok: null, mal: [] };
    const yc = Math.min(y1, 12); od.U = { uGA: { value: new THREE.Color() }, uGB: { value: new THREE.Color() }, uHA: { value: od.gA }, uHB: { value: od.gB }, uSis: { value: new THREE.Vector4(...oz.sis) }, uOrt: { value: new THREE.Color(1, 1, 1) }, uKMin: { value: V3(x0, 0, z0) }, uKMax: { value: V3(x1, yc, z1) }, uSu: { value: oz.su || 0 }, uIslak: { value: oz.islak || 0 }, uLA: { value: null }, uLB: { value: null } };
  }
}
export async function odaYukle(ad) {
  const o = D.odalar[ad]; if (o.soz) return o.soz;
  return o.soz = (async () => {
    const g = await gl.loadAsync(`harita/${ad}.glb`), y = kalite().k ? 'isik/k/' : 'isik/';
    if (o.s) for (const [k, u] of [['a', 'uLA'], ['b', 'uLB']]) { const t = doku(`${y}${ad}_${k}.webp`, { srgb: false, tekrar: false, ani: 1 }); t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; o.U[u].value = t; }
    const kok = o.kok = new THREE.Group(); kok.name = ad; const mm = {};
    g.scene.traverse(q => { if (!q.isMesh) return; const [m, t] = q.material.name.split('|'); const ms = new THREE.Mesh(q.geometry, mm[q.material.name] ??= malzeme(m, t, o)); ms.name = m; ms.matrixAutoUpdate = false; if (m === 'su_yuz') { q.geometry.computeBoundingBox(); const c = q.geometry.boundingBox.getCenter(V3()), k = 2.6; ms.material.uniforms.uZs.value = q.geometry.boundingBox.max.z + .05; ms.matrix.makeScale(k, 1, k).setPosition(c.x * (1 - k), 0, c.z * (1 - k)); } if (['cizim', 'kan', 'gizli'].includes(m)) ms.renderOrder = m === 'kan' ? 2 : 1; if (m.startsWith('cam')) ms.renderOrder = 6; ms.receiveShadow = t !== 'n' && !m.startsWith('isik'); ms.castShadow = t === 'k' && !['cizim', 'kan', 'gizli', 'afis', 'cam', 'cam_tunel', 'su_kan', 'isikA', 'isikB', 'isik0', 'ekran', 'ekran_yuz', 'tabelaA', 'tabelaB'].includes(m); kok.add(ms); if (m === 'gizli') { ms.material.transparent = true; const e = ms.material.onBeforeCompile; ms.material.onBeforeCompile = s => { e(s); s.uniforms.uMaskeG = ortak.uMaske; s.fragmentShader = 'uniform float uMaskeG;\n' + s.fragmentShader; }; o.gizli = ms; } });
    o.mal = Object.values(mm); kok.visible = false; sahne.add(kok); kanGuncelle(); return o;
  })();
}
export function odaBirak(ad) { const o = D.odalar[ad]; if (!o.kok) return; o.kok.traverse(m => { if (m.isMesh) m.geometry.dispose(); }); o.mal.forEach(m => m.dispose()); o.kok.removeFromParent(); for (const u of ['uLA', 'uLB']) o.U[u].value?.dispose(); o.kok = null; o.soz = null; o.mal = []; o.env?.dispose(); o.env = null; }
export function kanGuncelle() { for (const o of Object.values(D.odalar)) for (const m of o.kok?.children || []) if (m.name === 'kan' || m.name === 'su_kan') m.material.color?.set(m.name === 'kan' ? (ayar.kan ? 0xffffff : 0x000000) : ayar.kan ? 0x2c0206 : 0x061012), m.name === 'kan' && ayar.kan && m.material.color.setRGB(2.6, 1.1, 1.1), m.material.opacity = ayar.kan || m.name !== 'kan' ? 1 : .35; }
export async function nesneYukle() { const g = await gl.loadAsync('harita/nesneler.glb'); g.scene.traverse(q => { if (q.isMesh) { let k = q; while (k.parent !== g.scene) k = k.parent; (D.nesne[k.name] ??= []).push(q); } }); }
// ---- sonda isikli hareketli nesneler
export const isikli = new Set();
export const sondaUni = () => ({ uKup: { value: Array.from({ length: 6 }, () => V3()) }, uSis: { value: new THREE.Vector4() }, uOrt: { value: new THREE.Color(1, 1, 1) }, uKMin: { value: V3() }, uKMax: { value: V3() }, uSu: { value: 0 }, uIslak: { value: 0 } });
export function nesne(ad, { renk = null, pos = null, ry = 0, golge = true } = {}) {
  const g = new THREE.Group(), U = sondaUni(); g.name = ad; g.userData.U = U; g.userData.mal = [];
  for (const q of D.nesne[ad]) {
    const [m] = q.material.name.split('|'); const oz = { U: { ...U, uHA: { value: new THREE.Color(1, 1, 1) }, uHB: { value: new THREE.Color(1, 1, 1) } }, oz: {} }, mt = malzeme(m, 'n', oz); if (renk && mt.color) mt.color.set(renk); mt.userData.G = oz.U.uHA; const ms = new THREE.Mesh(q.geometry, mt); ms.castShadow = golge && !m.startsWith('isik'); ms.receiveShadow = true; ms.name = m; g.add(ms); g.userData.mal.push(mt);
  }
  if (pos) g.position.set(...pos); g.rotation.y = ry; sahne.add(g); isikli.add(g); return g;
}
export function nesneSil(g) { g.removeFromParent(); isikli.delete(g); }
export function odaBul(p, on = D.suan) {
  const ic = (o, pay) => { const [x0, x1, z0, z1] = D.odalar[o].k; return p.x > x0 - pay && p.x < x1 + pay && p.z > z0 - pay && p.z < z1 + pay; };
  if (p.x > 62 && p.x < 72) return p.z < -60 ? 'bakim' : 'tiyatro'; if (p.x > 98 && p.x < 104) return 'depo';
  if (on && ic(on, .25)) return on; for (const k of Object.keys(D.odalar)) if (k !== 'tank' && k !== 'derin' && ic(k, .25)) return k; if (ic('derin', 0)) return 'derin'; if (ic('tank', 0)) return 'tank'; return on;
}
export function enYakinOda(p) { let e = 1e9, b = 'avlu'; for (const [k, o] of Object.entries(D.odalar)) { if (k === 'tank' || k === 'derin') continue; const [x0, x1, z0, z1] = o.k, d = Math.hypot(Math.max(x0 - p.x, 0, p.x - x1), Math.max(z0 - p.z, 0, p.z - z1)); if (d < e) { e = d; b = k; } } return b; }
const c6 = Array.from({ length: 6 }, () => V3());
export function sonda(p, U, od = null) {
  const o = D.odalar[od || odaBul(p, null) || enYakinOda(p)]; if (!o) return; const [x0, x1, z0, z1] = o.k, [nx, nz] = o.pn, fx = kis((p.x - x0) / (x1 - x0) * nx - .5, 0, nx - 1), fz = kis((p.z - z0) / (z1 - z0) * nz - .5, 0, nz - 1), i = Math.min(nx - 2, Math.floor(fx)), j = Math.min(nz - 2, Math.floor(fz)), I = Math.max(0, i), J = Math.max(0, j), u = nx > 1 ? fx - I : 0, v = nz > 1 ? fz - J : 0, A = o.gA, B = o.gB;
  for (let k = 0; k < 6; k++) { const c = c6[k].set(0, 0, 0); for (const [a, b, w] of [[0, 0, (1 - u) * (1 - v)], [1, 0, u * (1 - v)], [0, 1, (1 - u) * v], [1, 1, u * v]]) { if (w <= 0) continue; const q = ((J + b) * nx + I + a) * 18 + k * 3; c.x += w * (o.P[0][q] * A.r + o.P[1][q] * B.r); c.y += w * (o.P[0][q + 1] * A.g + o.P[1][q + 1] * B.g); c.z += w * (o.P[0][q + 2] * A.b + o.P[1][q + 2] * B.b); } U.uKup.value[k].lerp(c, .35); }
  U.uSis.value.copy(o.U.uSis.value); U.uOrt.value.copy(o.U.uOrt.value); U.uKMin.value.copy(o.U.uKMin.value); U.uKMax.value.copy(o.U.uKMax.value); U.uSu.value = o.oz.su || 0; return o;
}
// ---- cevre yansimalari
let pm = null;
export function cevreCek(ad) {
  const o = D.odalar[ad]; if (o.env || !kalite().env || !o.kok) return; pm ??= new THREE.PMREMGenerator(R); const [x0, x1, z0, z1, h] = o.k, rt = new THREE.WebGLCubeRenderTarget(kalite().k ? 64 : 128, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }), c = new THREE.CubeCamera(.1, 80, rt); c.position.set((x0 + x1) / 2 - (ad === 'besik' ? 8 : 0), 1.6, (z0 + z1) / 2);
  const eski = new Map(); sahne.children.forEach(q => { if (!q.isLight) { eski.set(q, q.visible); q.visible = q === o.kok || (ad === 'izleme' && q === D.odalar.derin.kok) || (ad === 'tunel' && q === D.odalar.tank.kok); } }); const gB = o.gB.clone(), gA = o.gA.clone(); o.gB.setScalar(1); o.gA.setScalar(1); birimler(o); const tm = R.toneMapping; R.toneMapping = THREE.NoToneMapping; c.update(R, sahne); R.toneMapping = tm; o.gB.copy(gB); o.gA.copy(gA); eski.forEach((v, q) => { q.visible = v; });
  o.env = pm.fromCubemap(rt.texture).texture; rt.dispose(); for (const m of o.mal) if (m.isMeshStandardMaterial) { m.envMap = o.env; m.needsUpdate = true; }
}
function birimler(o) { o.U.uGA.value.copy(o.gA).multiplyScalar(o.m[0]); o.U.uGB.value.copy(o.gB).multiplyScalar(o.m[1]); o.U.uOrt.value.set(o.mA.r + o.mB.r, 0, 0).setScalar((o.mA.r + o.mB.r)); }
// ---- kare guncelleme
let halo, haloR;
export function haloKur() {
  const L = D.lamba.filter(l => l.r < .5 && l.p[1] > 0); D.L = L; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(L.flatMap(l => l.p), 3)); haloR = new THREE.Float32BufferAttribute(new Float32Array(L.length * 3), 3); g.setAttribute('renk', haloR);
  halo = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uY: { value: 700 } }, vertexShader: `attribute vec3 renk;varying vec3 vR;uniform float uY;void main(){vec4 p=modelViewMatrix*vec4(position,1.);float d=-p.z;p.z+=.35;vR=renk*smoothstep(.4,2.2,d)*smoothstep(46.,24.,d);gl_Position=projectionMatrix*p;gl_PointSize=dot(renk,vec3(1.))>.004?min(uY*.9,uY*1.25/max(d,.5)):0.;}`, fragmentShader: `varying vec3 vR;void main(){float r=length(gl_PointCoord-.5)*2.;float a=pow(max(0.,1.-r),3.2);gl_FragColor=vec4(vR*a,a);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` })); halo.frustumCulled = false; halo.renderOrder = 8; sahne.add(halo); L.forEach(l => { const q = { x: l.p[0], z: l.p[2] }; l.o = odaBul(q, null) || enYakinOda(q); }); D.halo = halo;
}
const gc = new THREE.Color();
// gecit gorunurlugu: kapinin ekrandaki dikdortgeni bos degilse arkasi cizilir
const kv = new THREE.Vector4(), pv = new THREE.Matrix4();
function kapiD([x0, x1, y1, z0, z1], r, p) { if (p.x > x0 - 1.2 && p.x < x1 + 1.2 && p.z > z0 - 1.2 && p.z < z1 + 1.2) return r; let a = 9, b = -9, c = 9, d = -9, arka = 0; for (let i = 0; i < 8; i++) { kv.set(i & 1 ? x1 : x0, i & 2 ? y1 : 0, i & 4 ? z1 : z0, 1).applyMatrix4(pv); if (kv.w < .05) { arka++; continue; } const x = kv.x / kv.w, y = kv.y / kv.w; a = Math.min(a, x); b = Math.max(b, x); c = Math.min(c, y); d = Math.max(d, y); } if (arka === 8) return null; if (arka) return r; const q = [Math.max(a, r[0]), Math.min(b, r[1]), Math.max(c, r[2]), Math.min(d, r[3])]; return q[0] < q[1] && q[2] < q[3] ? q : null; }
function gez(od, r, p, n) { D.gor.add(od); if (n > 3) return; for (const [k, g] of KOM[od] || []) { if (kapali.has(od + '-' + k) || kapali.has(k + '-' + od)) continue; const q = g ? kapiD(g, r, p) : r; if (q && !(D.gor.has(k) && n > 0)) gez(k, q, p, n + 1); } }
let kare = 0;
export function dunyaGuncelle(kam, dt) {
  ortak.uT.value = zaman.t; const od = D.suan = odaBul(kam.position, D.suan); D.gor.clear(); kare++; pv.multiplyMatrices(kam.projectionMatrix, kam.matrixWorldInverse.copy(kam.matrixWorld).invert()); gez(od, [-1, 1, -1, 1], kam.position, 0); if (D.zorla) D.zorla.forEach(k => D.gor.add(k));
  for (const o of Object.values(D.odalar)) {
    if (o.kok) o.kok.visible = D.gor.has(o.ad); const n = Math.sin(zaman.t * 61 + o.k[0]) * Math.sin(zaman.t * 23.7) + Math.sin(zaman.t * 7.3 + o.k[2]); const f = (q, s) => !ayar.isikYanip ? 1 - q * .25 : q > 0 && (n + s) * .5 > 1 - q * 1.35 ? .12 + .5 * Math.random() : 1;
    gc.copy(o.hA).multiplyScalar(f(o.titre, 0)); o.gA.lerp(gc, 1 - Math.exp(-22 * dt)); gc.copy(o.hB).multiplyScalar(f(o.titreB, .3)); o.gB.lerp(gc, 1 - Math.exp(-26 * dt)); birimler(o);
  }
  if (halo) { const a = haloR.array; D.L.forEach((l, i) => { const o = D.odalar[l.o], g = l.k ? o.gB : o.gA, v = D.gor.has(l.o) ? .012 * (ayar.isilti ? 1 : .4) : 0, q = 1 / Math.max(1, Math.sqrt(Math.max(l.c[0], l.c[1], l.c[2]))); for (let k = 0; k < 3; k++) a[i * 3 + k] = l.c[k] * q * v * 1.6 * (k === 0 ? g.r : k === 1 ? g.g : g.b); }); haloR.needsUpdate = true; }
  for (const g of isikli) { if (!g.visible) continue; g.userData.gp ??= V3(); g.getWorldPosition(g.userData.gp); if (g.userData.sP) { const a = g.userData.sP, b = g.userData.sP2; g.userData.gp.copy(b && D.gor.has(odaBul(b, null)) && !(D.gor.has(odaBul(a, null)) && a.distanceToSquared(kam.position) < b.distanceToSquared(kam.position)) ? b : a); } const oa = odaBul(g.userData.gp, null) || enYakinOda(g.userData.gp); g.userData.oda = oa; if (!g.userData.hepGor) { const u = g.userData.gp.distanceTo(kam.position), v = D.gor.has(oa) && u < (g.userData.menzil || 90); for (const c of g.children) c.visible = v; if (!v) continue; } g.userData.no ??= Math.floor(rast(6)); if (g.userData.dur && g.userData.ilk && (kare + g.userData.no) % 6) continue; g.userData.ilk = 1; const o = sonda(g.userData.gp, g.userData.U, oa); if (o?.env) for (const m of g.userData.mal) if (m.isMeshStandardMaterial && m.envMap !== o.env) { const ilk = !m.envMap; m.envMap = o.env; if (ilk) m.needsUpdate = true; } }
}
export const guc = (ad, b, { a = null, hemen = false, renk = null } = {}) => { for (const k of [].concat(ad)) { const o = D.odalar[k]; if (b !== null) { o.hB.setScalar(b); if (renk) o.hB.multiply(gc.set(renk)); if (hemen) o.gB.copy(o.hB); } if (a !== null) { typeof a === 'number' ? o.hA.setScalar(a) : o.hA.set(a); if (hemen) o.gA.copy(o.hA); } } };
export const titret = (ad, b, a = null) => { for (const k of [].concat(ad)) { D.odalar[k].titreB = b; if (a !== null) D.odalar[k].titre = a; } };
