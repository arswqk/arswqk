/* ===================== 1. ÇEKİRDEK: yardımcılar, gölgelendirici, dokular, geometri ===================== */
const T = THREE;
const V3 = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const smooth = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
const damp = (a, b, k, dt) => lerp(a, b, 1 - Math.exp(-k * dt));
const angDiff = (a, b) => { let d = (b - a) % (Math.PI * 2); if (d > Math.PI) d -= Math.PI * 2; if (d < -Math.PI) d += Math.PI * 2; return d; };
let _seed = 11;
const rnd = () => { _seed = (_seed * 16807) % 2147483647; return (_seed - 1) / 2147483646; };
const R = (a, b) => a + (b - a) * rnd();            // tohumlu (dünya hep aynı kurulur)
const MR = (a, b) => a + (b - a) * Math.random();   // serbest rastgele
const pick = a => a[Math.floor(Math.random() * a.length)];
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const isTouch = matchMedia('(pointer:coarse)').matches || ('ontouchstart' in window && !matchMedia('(any-pointer:fine)').matches);
const rmG = g => { if (!g) return; g.parent && g.parent.remove(g); g.traverse(o => o.geometry && o.geometry.dispose()); };
const store = {
  get(k, d) { try { const v = localStorage.getItem('karsiblok_' + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem('karsiblok_' + k, JSON.stringify(v)); } catch (e) { } }
};
const settings = Object.assign({ quality: isTouch ? 1 : 2, sens: 1, vol: .8, bright: 1, shake: true, ai: false, blood: true }, store.get('settings', {}));

/* --- çizici --- */
const canvas = $('c');
const renderer = new T.WebGLRenderer({ canvas, antialias: devicePixelRatio < 2, powerPreference: 'high-performance', preserveDrawingBuffer: false });
renderer.outputColorSpace = T.LinearSRGBColorSpace;   // gama düzeltmesini kendi gölgelendiricimiz yapıyor
renderer.autoClear = false;
renderer.info.autoReset = false;
const scene = new T.Scene();
const vmScene = new T.Scene();                         // eldeki eşyalar ayrı çizilir, duvara girmez
const camera = new T.PerspectiveCamera(70, 1, .06, 620);
camera.rotation.order = 'YXZ';

/* --- tüm malzemelerin paylaştığı değerler --- */
const NL = 6;
const G = {
  uTime: { value: 0 }, uRes: { value: new T.Vector2(1, 1) },
  uSky: { value: new T.Color(1, 1, 1) }, uGnd: { value: new T.Color(1, 1, 1) },
  uSun: { value: new T.Color(.2, .2, .2) }, uSunDir: { value: V3(.35, .75, .55).normalize() },
  uFog: { value: new T.Color(.6, .6, .65) }, uFogD: { value: .006 },
  uAmb: { value: new T.Color(.1, .1, .12) },
  uLP: { value: Array.from({ length: NL }, () => new T.Vector4(0, -999, 0, 1)) },
  uLC: { value: Array.from({ length: NL }, () => V3()) },
  uL0: { value: Array.from({ length: NL }, () => V3(-1e3, -1e3, -1e3)) },
  uL1: { value: Array.from({ length: NL }, () => V3(1e3, 1e3, 1e3)) },
  uFP: { value: V3() }, uFD: { value: V3(0, 0, -1) }, uFC: { value: V3() },
  uExp: { value: 1 }, uGam: { value: 1 / 2.2 }, uVig: { value: .75 }, uGrain: { value: .035 },
  uSh: { value: null }, uShM: { value: new T.Matrix4() }, uShOn: { value: 0 },
  uDes: { value: 0 }, uAur: { value: 0 }, uAurC: { value: new T.Color(.1, .8, .45) }, uHeat: { value: 0 }
};
const GLSL_COMMON = `
precision highp float;
uniform float uTime,uExp,uGam,uVig,uGrain,uDes,uFogD; uniform vec2 uRes; uniform vec3 uFog;
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float ast(float e,float x){float w=max(fwidth(x),.0001);return smoothstep(e-w,e+w,x);}
vec3 finish(vec3 c){
  c*=uExp; c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);
  c=pow(clamp(c,0.,1.),vec3(uGam));
  float g=dot(c,vec3(.3,.59,.11)); c=mix(c,vec3(g)*vec3(1.05,.97,.95),uDes);
  vec2 q=gl_FragCoord.xy/uRes-.5; c*=1.-dot(q,q)*uVig;
  c+=(h21(gl_FragCoord.xy*.71+fract(uTime)*61.)-.5)*uGrain;
  return c;
}`;
const GLSL_LIGHT = `
uniform vec3 uSky,uGnd,uSun,uSunDir,uAmb,uFP,uFD,uFC; uniform float uIn;
uniform vec4 uLP[${NL}]; uniform vec3 uLC[${NL}],uL0[${NL}],uL1[${NL}];
uniform sampler2D uSh; uniform mat4 uShM; uniform float uShOn;
float flashShadow(vec3 p,vec3 n){
  if(uShOn<.5) return 1.;
  vec4 q=uShM*vec4(p+n*.03,1.); vec3 c=q.xyz/q.w*.5+.5; if(q.w<=0.||c.x<0.||c.x>1.||c.y<0.||c.y>1.||c.z>1.) return 1.;
  float s=0.,r=h21(gl_FragCoord.xy)*6.283; mat2 m=mat2(cos(r),sin(r),-sin(r),cos(r))/1024.; float z=c.z-.0006;
  s+=step(z,texture2D(uSh,c.xy+m*vec2(1.6,.3)).r)+step(z,texture2D(uSh,c.xy+m*vec2(-.9,1.5)).r)+step(z,texture2D(uSh,c.xy+m*vec2(-1.2,-1.1)).r)+step(z,texture2D(uSh,c.xy+m*vec2(.8,-1.7)).r)+step(z,texture2D(uSh,c.xy).r);
  return s*.2;
}
/* wr: ışığın gölgeye sarkması (deri), gl: parlaklık üssü */
void lights(vec3 N,vec3 V,float wr,float gl,float spec,out vec3 L,out vec3 S){
  L=mix(mix(uGnd,uSky,N.y*.5+.5),uAmb*(.85+.15*N.y),uIn)+uSun*max((dot(N,uSunDir)+wr)/(1.+wr),0.)*(1.-uIn); S=vec3(0.);
  for(int i=0;i<${NL};i++){
    vec3 d=uLP[i].xyz-vW; float d2=dot(d,d),r=uLP[i].w; float a=max(0.,1.-d2/(r*r)); a=a*a/(1.+d2*.3);
    vec3 o=max(uL0[i]-vW,vW-uL1[i]); a*=clamp(1.-max(max(o.x,o.y),o.z)*2.4,0.,1.);
    vec3 dn=d*inversesqrt(d2+.0001); float nl=(dot(N,dn)+wr)/(1.+wr);
    L+=uLC[i]*a*(max(nl,0.)*.8+.2);
    if(spec>0.) S+=uLC[i]*a*pow(max(dot(N,normalize(dn+V)),0.),gl)*spec*(gl*.05+1.);
  }
  vec3 f=vW-uFP; float fl=length(f); f/=max(fl,.001); float c=dot(f,uFD);
  float s=(smoothstep(.80,.985,c)*.75+smoothstep(.955,.99,c)*.6)*smoothstep(.25,1.5,fl)/(1.+fl*fl*.018);
  if(s>.001){ s*=flashShadow(vW,N);
  L+=uFC*s*(max((dot(N,-f)+wr)/(1.+wr),0.)*.85+.15);
  if(spec>0.) S+=uFC*s*pow(max(dot(N,normalize(V-f)),0.),gl*.7)*spec; }
}
vec3 bump(vec3 N,float h,float hx,float hy,float k){
  vec3 sx=dFdx(vW),sy=dFdy(vW),r1=cross(sy,N),r2=cross(N,sx); float det=dot(sx,r1)*(gl_FrontFacing?1.:-1.);
  vec3 g=sign(det)*((hx-h)*r1+(hy-h)*r2); return normalize(abs(det)*N-g*k);
}
float lum(vec3 c){return dot(c,vec3(.3,.59,.11));}`;
const VS = `
attribute vec3 aCol; varying vec3 vW,vN,vC; varying vec2 vUv;
#ifdef BONES
attribute float aBone; uniform mat4 uBones[11]; varying vec3 vP;
#endif
#ifdef WIN
attribute vec4 iW; varying vec4 vWi;
#endif
#ifdef SWAY
uniform float uTime;
#endif
void main(){
  vec4 p=vec4(position,1.); vec3 n=normal; vUv=uv; vC=aCol;
  #ifdef BONES
  vP=position; mat4 b=uBones[int(aBone+.5)]; p=b*p; n=mat3(b)*n;
  #endif
  #ifdef USE_INSTANCING
  p=instanceMatrix*p; n=mat3(instanceMatrix)*n;
  #endif
  #ifdef USE_INSTANCING_COLOR
  vC*=instanceColor;
  #endif
  #ifdef WIN
  vWi=iW;
  #endif
  vec4 w=modelMatrix*p;
  #ifdef SWAY
  float sw=max(0.,position.y-1.)*.012; w.x+=sin(uTime*1.3+w.z*.4+w.x*.2)*sw; w.z+=cos(uTime*1.1+w.x*.3)*sw*.6;
  #endif
  vW=w.xyz; vN=mat3(modelMatrix)*n; gl_Position=projectionMatrix*viewMatrix*w;
}`;
const FS = GLSL_COMMON + `
varying vec3 vW,vN,vC; varying vec2 vUv;
uniform vec3 uCol,uEm; uniform float uSpec,uAlpha,uSnow,uHeat,uBump,uGloss;
uniform sampler2D uMap;
#ifdef EMAP
uniform sampler2D uEmap;
#endif
#ifdef GROUND
uniform sampler2D uMask;
#endif
#ifdef WIN
varying vec4 vWi;
#endif
#ifdef BONES
varying vec3 vP;
#endif
` + GLSL_LIGHT + `
void main(){
  vec4 t=texture2D(uMap,vUv);
  vec3 alb=t.rgb*uCol*vC; float al=t.a*uAlpha;
  #ifdef CUT
  if(t.a<.45) discard;
  #endif
  vec3 N=normalize(vN);
  #ifdef DBL
  if(!gl_FrontFacing) N=-N;
  #endif
  vec3 V=cameraPosition-vW; float dist=length(V); V/=dist;
  float spec=uSpec;
  #ifdef HQ
  if(uBump>0.&&dist<14.){ float h0=lum(t.rgb); N=bump(N,h0,lum(texture2D(uMap,vUv+dFdx(vUv)).rgb),lum(texture2D(uMap,vUv+dFdy(vUv)).rgb),uBump*(1.-dist/14.)); if(spec>0.) spec*=.35+1.3*h0; }
  #endif
  #ifdef FLESH
  float k1=vn(vec2(vP.x*34.+vP.z*21.,vP.y*7.)),k2=vn(vec2(vP.x*90.-vP.z*60.,vP.y*46.)); alb*=.28+1.05*k1*k1+.35*k2; alb=mix(alb,alb*vec3(1.5,.55,.5),smoothstep(.68,.82,vn(vec2(vP.x*19.+vP.z*14.,vP.y*11.)))*.7); spec*=k2*1.6;
  #elif defined(BONES)
  alb*=.86+.28*vn(vP.xy*vec2(70.,60.)+vP.z*50.);
  #endif
  #ifdef GROUND
  vec4 mk=texture2D(uMask,vec2((vW.x+130.)/260.,(vW.z+150.)/260.));
  float n1=vn(vW.xz*.35),n2=vn(vW.xz*2.7);
  vec3 sn=mix(vec3(.74,.80,.88),vec3(.93,.95,.98),n1*.6+n2*.4);
  vec3 rd=t.rgb*mix(vec3(.95,.98,1.05),vec3(.62,.65,.71),n2);
  float rm=smoothstep(.3,.7,mk.r+(n2-.5)*.22+(n1-.5)*.2); vec3 pt=sn*vec3(.80,.81,.84)*(.82+.18*t.r*1.6);
  alb=mix(sn*(.88+.12*t.r*1.8),pt,smoothstep(.2,.8,mk.g+(n2-.5)*.4)); alb=mix(alb,rd,rm*.85); alb*=1.-mk.b*.55;
  spec=rm*.35+.05; float sp=step(.985,h21(floor(vW.xz*26.)))*max(0.,1.-dist/16.); alb+=sp*.7*(uSky+uFC*.5);
  #endif
  if(uSnow>0.){ float s=smoothstep(.35,.75,N.y*uSnow+(vn(vW.xz*3.+vW.y)-.5)*.5); alb=mix(alb,vec3(.86,.9,.96),s); }
  vec3 em=uEm*alb;
  #ifdef EMAP
  em=texture2D(uEmap,vUv).rgb*uEm;
  #endif
  #ifdef WIN
  vec2 q=vUv; float fr=clamp(1.-ast(.07,q.x)+ast(.93,q.x)+1.-ast(.07,q.y)+ast(.93,q.y)+1.-ast(.028,abs(q.x-.62))+(1.-ast(.02,abs(q.y-.74)))*ast(.62,q.x),0.,1.);
  float cu=.55+.45*sin(q.x*(34.+vWi.z*9.)+vWi.z*5.); float cl=smoothstep(.3,.36,abs(q.x-.5)+.08*vWi.z)*step(.5,vWi.z);
  vec3 wc=mix(vec3(1.,.62,.26),mix(vec3(.75,.85,1.),vec3(1.,.42,.25),step(.66,vWi.y)),smoothstep(.45,.5,vWi.y));
  vec3 gl=mix(vec3(1.),vec3(cu*.55+.25)*vec3(1.,.85,.7),cl)*(.55+.45*q.y);
  alb=mix(vec3(.018,.024,.03),vec3(.82),fr); 
  float fre=pow(1.-max(dot(N,V),0.),2.)*.5+.12;
  em=(1.-fr)*(wc*gl*vWi.x*1.7+uSky*fre*(.4+.6*vn(vW.xy*.3)));
  em=mix(em,vec3(.16,.003,.002)*(.3+vWi.x+uSky.r),(1.-fr)*vWi.w*smoothstep(.42,.62,vn(vW.xy*4.+vWi.z*20.)*.7+.3*vn(vW.xy*13.)));
  #endif
  vec3 L,S; lights(N,V,0.,uGloss,spec,L,S);
  vec3 col=alb*L+S+em;
  #ifdef ENV
  vec3 rv=reflect(-V,N); float fe=mix(ENV,1.,pow(1.-max(dot(N,V),0.),4.)*.6); col=mix(col,(L*.6+.015)*mix(uCol*vC,vec3(1.),.4)*(.25+.75*smoothstep(-.4,.7,rv.y))*(.6+.8*vn(rv.xz*3.+rv.y*2.)),fe);
  #endif
  #ifdef GLASS
  float fr2=pow(1.-abs(dot(N,V)),3.); 
  float fz=smoothstep(.72,1.08,max(abs(vUv.x-.5),abs(vUv.y-.5)*.92+.04)*2.+(vn(vUv*9.)-.5)*.42);
  float fz2=vn(vUv*vec2(38.,46.)+vn(vUv*14.)*6.);
  col=mix(vec3(0.),(min(L,vec3(1.))*.5+.015)*vec3(.8,.9,1.)*(.6+.6*fz2),fz)+S*.35+uSky*fr2*.2; al=clamp(fz*.7+fr2*.2+.03,0.,1.)*uAlpha;
  #endif
  #ifdef NOFOG
  col=em; al*=exp(-dist*.008);
  #endif
  #ifndef NOFOG
  float fg=1.-exp(-pow(dist*uFogD,1.6)); col=mix(col,uFog,fg);
  #endif
  gl_FragColor=vec4(finish(col),al);
}`;

const white = (() => { const t = new T.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); t.needsUpdate = true; return t; })();
function M(o = {}) {
  const u = Object.assign({}, G, {
    uMap: { value: o.map || white }, uCol: { value: new T.Color(o.color ?? 0xffffff) }, uIn: { value: o.in ? 1 : 0 },
    uSpec: { value: o.spec || 0 }, uAlpha: { value: o.alpha ?? 1 }, uSnow: { value: o.snow || 0 }, uBump: { value: o.bump ?? (o.map ? .012 : 0) }, uGloss: { value: o.gloss || 42 }, uEm: { value: new T.Color(o.em ?? 0).multiplyScalar(o.emI ?? 1) }
  }, o.u || {});
  const defines = Object.assign({}, o.defs || {}); if (settings.quality > 0) defines.HQ = 1;
  if (o.emap) { defines.EMAP = 1; u.uEmap = { value: o.emap }; }
  if (o.side === T.DoubleSide) defines.DBL = 1;
  const m = new T.ShaderMaterial({ uniforms: u, vertexShader: VS, fragmentShader: FS, defines, transparent: !!o.transparent, side: o.side || T.FrontSide, depthWrite: o.depthWrite ?? !o.transparent, polygonOffset: !!o.decal, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
  m.userData.scale = o.scale || 1;
  return m;
}
const cloneMat = (m, over = {}) => {
  const n = m.clone(); n.uniforms = Object.assign({}, m.uniforms);
  for (const k of ['uCol', 'uEm', 'uIn', 'uAlpha', 'uSpec', 'uSnow']) { const v = m.uniforms[k].value; n.uniforms[k] = { value: v && v.clone ? v.clone() : v }; }
  for (const k in over) n.uniforms[k] = { value: over[k] };
  n.userData.scale = m.userData.scale; return n;
};

/* --- prosedürel dokular --- */
function tex(w, h, draw, o = {}) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h);
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace;
  if (!o.clamp) t.wrapS = t.wrapT = T.RepeatWrapping;
  t.anisotropy = o.aniso ?? 4; if (o.pixel) { t.magFilter = T.NearestFilter; t.minFilter = T.NearestFilter; t.generateMipmaps = false; }
  return t;
}
function noise(g, w, h, amt, cell = 1, tint) {
  const d = g.getImageData(0, 0, w, h), a = d.data;
  for (let y = 0; y < h; y += cell) for (let x = 0; x < w; x += cell) {
    const n = (rnd() - .5) * amt;
    for (let j = 0; j < cell; j++) for (let i = 0; i < cell; i++) { const k = ((y + j) * w + x + i) * 4; if (k < a.length) { a[k] += n; a[k + 1] += n * (tint ? tint : 1); a[k + 2] += n; } }
  }
  g.putImageData(d, 0, 0);
}
const fillR = (g, c, x, y, w, h) => { g.fillStyle = c; g.fillRect(x, y, w, h); };
function stains(g, w, h, n, col, rmin, rmax, a = .08) {
  for (let i = 0; i < n; i++) { const x = R(0, w), y = R(0, h), r = R(rmin, rmax); const q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, col + a + ')'); q.addColorStop(1, col + '0)'); g.fillStyle = q; g.fillRect(x - r, y - r, r * 2, r * 2); }
}
const TX = {};
function makeTextures() {
  TX.panel = tex(512, 480, (g, w, h) => { // 3m x 2.8m beton panel
    fillR(g, '#d9d2c4', 0, 0, w, h); stains(g, w, h, 26, 'rgba(90,75,55,', 40, 160, .07); noise(g, w, h, 20, 2);
    g.strokeStyle = 'rgba(70,62,52,.75)'; g.lineWidth = 5; g.strokeRect(0, 0, w, h); g.strokeStyle = 'rgba(255,250,240,.4)'; g.lineWidth = 2; g.strokeRect(5, 5, w - 10, h - 10);
    for (let i = 0; i < 9; i++) { g.strokeStyle = 'rgba(60,50,40,.16)'; g.lineWidth = R(1, 5); const x = R(0, w); g.beginPath(); g.moveTo(x, 0); g.lineTo(x + R(-6, 6), R(80, 300)); g.stroke(); }
  });
  TX.brick = tex(256, 256, (g, w, h) => {
    fillR(g, '#a9a39a', 0, 0, w, h);
    for (let y = 0; y < 16; y++) for (let x = -1; x < 8; x++) { const v = R(-14, 14); g.fillStyle = `rgb(${128 + v},${62 + v * .6},${50 + v * .5})`; g.fillRect(x * 32 + (y % 2) * 16 + 1, y * 16 + 1, 30, 14); }
    noise(g, w, h, 26);
  });
  TX.roof = tex(256, 256, (g, w, h) => {
    fillR(g, '#8a3a26', 0, 0, w, h);
    for (let y = 0; y < 8; y++) for (let x = 0; x < 16; x++) { const v = R(-16, 16); g.fillStyle = `rgb(${158 + v},${66 + v * .6},${42 + v * .5})`; g.beginPath(); g.ellipse(x * 16 + 8 + (y % 2) * 0, y * 32 + 14, 7.5, 17, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(40,10,5,.35)'; g.fillRect(x * 16, y * 32 + 29, 16, 3); }
    noise(g, w, h, 18);
  });
  TX.snow = tex(256, 256, (g, w, h) => { fillR(g, '#8c8c8c', 0, 0, w, h); stains(g, w, h, 40, 'rgba(255,255,255,', 10, 46, .22); stains(g, w, h, 40, 'rgba(40,40,40,', 8, 36, .16); noise(g, w, h, 42); });
  // iç mekân
  TX.wallA = tex(256, 256, (g, w, h) => { // oturma odası: hardal desenli duvar kâğıdı
    fillR(g, '#b89a62', 0, 0, w, h); for (let x = 0; x < w; x += 32) { fillR(g, 'rgba(120,88,40,.25)', x, 0, 14, h); fillR(g, 'rgba(255,235,190,.25)', x + 14, 0, 2, h); }
    for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { const cx = x * 64 + (y % 2) * 32 + 16, cy = y * 64 + 32; g.save(); g.translate(cx, cy); g.fillStyle = 'rgba(112,52,30,.62)'; for (let k = 0; k < 6; k++) { g.rotate(Math.PI / 3); g.beginPath(); g.ellipse(0, -9, 3.6, 8, 0, 0, 7); g.fill(); } g.fillStyle = '#e4cf95'; g.beginPath(); g.arc(0, 0, 3.5, 0, 7); g.fill(); g.restore(); }
    stains(g, w, h, 8, 'rgba(70,50,20,', 30, 80, .1); noise(g, w, h, 12);
  });
  TX.wallB = tex(256, 256, (g, w, h) => { // yatak odası: soluk yeşil
    fillR(g, '#8d9b86', 0, 0, w, h); for (let x = 0; x < w; x += 16) fillR(g, x % 32 ? 'rgba(255,255,255,.07)' : 'rgba(30,50,30,.10)', x, 0, 8, h);
    g.strokeStyle = 'rgba(235,230,200,.4)'; g.lineWidth = 1.5; for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.beginPath(); g.moveTo(x * 64 + 32, y * 64 + 12); g.lineTo(x * 64 + 46, y * 64 + 32); g.lineTo(x * 64 + 32, y * 64 + 52); g.lineTo(x * 64 + 18, y * 64 + 32); g.closePath(); g.stroke(); }
    noise(g, w, h, 12);
  });
  TX.wallC = tex(256, 256, (g, w, h) => { fillR(g, '#a5876a', 0, 0, w, h); for (let y = 0; y < h; y += 32) for (let x = 0; x < w; x += 32) { g.fillStyle = (x + y) % 64 ? 'rgba(80,50,30,.18)' : 'rgba(255,230,200,.14)'; g.fillRect(x + 3, y + 3, 26, 26); g.strokeStyle = 'rgba(60,36,20,.22)'; g.strokeRect(x + 8, y + 8, 16, 16); } noise(g, w, h, 14); });
  TX.stairw = tex(256, 512, (g, w, h) => { // alt yarı yeşil yağlı boya, üst yarı badana
    fillR(g, '#cfcabb', 0, 0, w, h); fillR(g, '#3f6b5a', 0, h * .46, w, h * .54); fillR(g, '#24453a', 0, h * .455, w, 6);
    stains(g, w, h, 18, 'rgba(40,30,15,', 20, 90, .12); for (let i = 0; i < 26; i++) { const x = R(0, w), y = R(h * .5, h), r = R(3, 14); g.fillStyle = 'rgba(196,188,168,.8)'; g.beginPath(); for (let k = 0; k < 7; k++) g.lineTo(x + Math.cos(k * .9) * r * R(.5, 1.2), y + Math.sin(k * .9) * r * R(.5, 1.2)); g.fill(); }
    noise(g, w, h, 16);
  });
  TX.plaster = tex(256, 256, (g, w, h) => { fillR(g, '#cbc7bd', 0, 0, w, h); stains(g, w, h, 16, 'rgba(110,95,60,', 20, 90, .1); g.strokeStyle = 'rgba(60,55,45,.3)'; for (let i = 0; i < 5; i++) { let x = R(0, w), y = R(0, h); g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 7; k++) g.lineTo(x += R(-18, 18), y += R(0, 20)); g.stroke(); } noise(g, w, h, 14); });
  TX.tile = tex(256, 256, (g, w, h) => { fillR(g, '#8e8f88', 0, 0, w, h); for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { const v = R(-9, 9); g.fillStyle = `rgb(${196 + v},${212 + v},${206 + v})`; g.fillRect(x * 32 + 1, y * 32 + 1, 30, 30); g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(x * 32 + 3, y * 32 + 3, 26, 3); } stains(g, w, h, 8, 'rgba(90,70,30,', 20, 60, .16); });
  TX.parquet = tex(512, 512, (g, w, h) => { // balıksırtı parke
    fillR(g, '#3a2211', 0, 0, w, h); const L = 128, B = 32;
    for (let k = -8; k < 24; k++) for (let j = -4; j < 12; j++) { for (const s of [0, 1]) { const v = R(-20, 20); g.fillStyle = `rgb(${142 + v},${90 + v * .8},${50 + v * .6})`; g.save(); const ox = j * 128 + (k % 4) * 32 - 64, oy = k * 32; if (s) g.fillRect(ox + 1, oy + 1, L - 2, B - 2); else g.fillRect(ox + L + 1, oy + 1 - 96, B - 2, L - 2); g.restore(); } }
    stains(g, w, h, 20, 'rgba(20,10,0,', 20, 90, .14); noise(g, w, h, 18);
  });
  TX.lino = tex(256, 256, (g, w, h) => { fillR(g, '#7d5a3c', 0, 0, w, h); for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.fillStyle = (x + y) % 2 ? '#8c6a48' : '#5f4530'; g.fillRect(x * 64, y * 64, 64, 64); g.strokeStyle = 'rgba(220,190,140,.35)'; g.strokeRect(x * 64 + 14, y * 64 + 14, 36, 36); } stains(g, w, h, 14, 'rgba(20,12,5,', 20, 70, .2); noise(g, w, h, 16); });
  TX.concrete = tex(256, 256, (g, w, h) => { fillR(g, '#77746e', 0, 0, w, h); stains(g, w, h, 24, 'rgba(25,24,20,', 14, 70, .16); stains(g, w, h, 10, 'rgba(200,200,190,', 14, 50, .1); noise(g, w, h, 26); });
  TX.wood = tex(256, 256, (g, w, h) => { fillR(g, '#6d4425', 0, 0, w, h); for (let i = 0; i < 120; i++) { const y = R(0, h); g.strokeStyle = `rgba(${rnd() > .5 ? '30,14,4' : '190,130,80'},${R(.05, .2)})`; g.lineWidth = R(1, 3); g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * .3, y + R(-8, 8), w * .6, y + R(-8, 8), w, y); g.stroke(); } noise(g, w, h, 10); });
  TX.plank = tex(256, 256, (g, w, h) => { for (let i = 0; i < 4; i++) { const v = R(-14, 14); fillR(g, `rgb(${176 + v},${138 + v},${94 + v})`, 0, i * 64, w, 64); fillR(g, 'rgba(30,16,6,.7)', 0, i * 64, w, 3); for (let k = 0; k < 26; k++) { g.strokeStyle = `rgba(80,48,20,${R(.08, .28)})`; g.lineWidth = R(.6, 2); const y = i * 64 + R(4, 62); g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(80, y + R(-5, 5), 170, y + R(-5, 5), w, y); g.stroke(); } g.fillStyle = 'rgba(70,36,12,.6)'; g.beginPath(); g.ellipse(R(30, 220), i * 64 + R(16, 48), 7, 4, 0, 0, 7); g.fill(); } noise(g, w, h, 12); });
  TX.bark = tex(128, 256, (g, w, h) => { fillR(g, '#4a3728', 0, 0, w, h); for (let i = 0; i < 120; i++) { g.strokeStyle = `rgba(${rnd() > .5 ? '18,11,6' : '130,104,80'},${R(.2, .5)})`; g.lineWidth = R(1, 4); const x = R(0, w), y = R(0, h); g.beginPath(); g.moveTo(x, y); g.lineTo(x + R(-6, 6), y + R(14, 60)); g.stroke(); } noise(g, w, h, 22); });
  TX.birch = tex(128, 256, (g, w, h) => { fillR(g, '#d8d5cc', 0, 0, w, h); for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(30,26,22,${R(.4, .9)})`; g.fillRect(R(0, w), R(0, h), R(8, 44), R(2, 6)); } noise(g, w, h, 16); });
  TX.needle = tex(128, 128, (g, w, h) => { fillR(g, '#9aa89a', 0, 0, w, h); for (let i = 0; i < 700; i++) { g.strokeStyle = rnd() > .5 ? 'rgba(20,34,22,.5)' : 'rgba(230,245,230,.4)'; const x = R(0, w), y = R(0, h); g.beginPath(); g.moveTo(x, y); g.lineTo(x + R(-5, 5), y + R(4, 14)); g.stroke(); } });
  TX.metal = tex(256, 256, (g, w, h) => { fillR(g, '#8b8d8c', 0, 0, w, h); stains(g, w, h, 18, 'rgba(120,58,22,', 10, 60, .26); stains(g, w, h, 10, 'rgba(20,20,20,', 20, 80, .2); for (let i = 0; i < 60; i++) { g.strokeStyle = 'rgba(255,255,255,.1)'; const x = R(0, w), y = R(0, h); g.beginPath(); g.moveTo(x, y); g.lineTo(x + R(-30, 30), y + R(-4, 4)); g.stroke(); } noise(g, w, h, 18); });
  TX.fabric = tex(128, 128, (g, w, h) => { fillR(g, '#c4c4c4', 0, 0, w, h); for (let y = 0; y < h; y += 4) for (let x = 0; x < w; x += 4) { fillR(g, (x + y) % 8 ? 'rgba(0,0,0,.14)' : 'rgba(255,255,255,.14)', x, y, 2, 4); } noise(g, w, h, 26); });
  const rugDraw = (g, w, h, a, b, c2, d) => {
    fillR(g, a, 0, 0, w, h); fillR(g, b, 14, 14, w - 28, h - 28); fillR(g, a, 22, 22, w - 44, h - 44);
    for (let i = 0; i < w; i += 22) { g.fillStyle = c2; for (const y of [34, h - 34]) { g.beginPath(); g.moveTo(i, y); g.lineTo(i + 11, y - 9); g.lineTo(i + 22, y); g.lineTo(i + 11, y + 9); g.fill(); } }
    for (let i = 0; i < h; i += 22) { g.fillStyle = d; for (const x of [34, w - 34]) { g.beginPath(); g.moveTo(x - 9, i + 11); g.lineTo(x, i); g.lineTo(x + 9, i + 11); g.lineTo(x, i + 22); g.fill(); } }
    fillR(g, b, 52, 52, w - 104, h - 104);
    const cx = w / 2, cy = h / 2; for (let k = 6; k > 0; k--) { g.fillStyle = [a, c2, b, d, a, c2][k - 1]; const rx = k * (w - 120) / 13, ry = k * (h - 120) / 13; g.beginPath(); g.moveTo(cx - rx, cy); g.lineTo(cx - rx * .6, cy - ry * .6); g.lineTo(cx, cy - ry); g.lineTo(cx + rx * .6, cy - ry * .6); g.lineTo(cx + rx, cy); g.lineTo(cx + rx * .6, cy + ry * .6); g.lineTo(cx, cy + ry); g.lineTo(cx - rx * .6, cy + ry * .6); g.fill(); }
    for (const [x, y] of [[80, 76], [w - 80, 76], [80, h - 76], [w - 80, h - 76]]) { g.fillStyle = c2; for (let k = 0; k < 8; k++) { g.save(); g.translate(x, y); g.rotate(k * Math.PI / 4); g.beginPath(); g.ellipse(0, -11, 4, 9, 0, 0, 7); g.fill(); g.restore(); } }
    noise(g, w, h, 34);
  };
  TX.rug = tex(512, 352, (g, w, h) => rugDraw(g, w, h, '#6b1f1c', '#22283d', '#c9a66b', '#a8452f'), { clamp: 1 });
  TX.rug2 = tex(512, 352, (g, w, h) => rugDraw(g, w, h, '#2d3b33', '#5b2620', '#b79a64', '#7a8a6b'), { clamp: 1 });
  TX.cloth = tex(128, 128, (g, w, h) => { fillR(g, '#e6e0d0', 0, 0, w, h); g.fillStyle = 'rgba(178,48,40,.55)'; for (let i = 0; i < 4; i++) { g.fillRect(i * 32, 0, 16, h); g.fillRect(0, i * 32, w, 16); } noise(g, w, h, 12); });
  TX.leather = tex(256, 512, (g, w, h) => { // kapitone daire kapısı
    fillR(g, '#43261b', 0, 0, w, h); for (let y = 0; y < 9; y++) for (let x = 0; x < 5; x++) { const cx = x * 56 + 16 + (y % 2) * 28 - 14, cy = y * 60 + 24; const q = g.createRadialGradient(cx, cy, 2, cx, cy, 40); q.addColorStop(0, 'rgba(10,4,2,.9)'); q.addColorStop(.15, 'rgba(20,8,4,.4)'); q.addColorStop(.6, 'rgba(150,96,70,.22)'); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(cx - 40, cy - 40, 80, 80); g.fillStyle = '#b08d55'; g.beginPath(); g.arc(cx, cy, 3, 0, 7); g.fill(); } noise(g, w, h, 14);
  });
  TX.doorw = tex(128, 256, (g, w, h) => { fillR(g, '#d5cdb9', 0, 0, w, h); g.strokeStyle = 'rgba(80,66,44,.6)'; g.lineWidth = 3; g.strokeRect(16, 16, 96, 92); g.strokeRect(16, 126, 96, 112); g.strokeStyle = 'rgba(255,255,255,.6)'; g.lineWidth = 1; g.strokeRect(19, 19, 90, 86); g.strokeRect(19, 129, 90, 106); stains(g, w, h, 8, 'rgba(70,50,20,', 10, 50, .16); noise(g, w, h, 10); });
  TX.doorm = tex(128, 256, (g, w, h) => { fillR(g, '#4b5a55', 0, 0, w, h); g.strokeStyle = 'rgba(0,0,0,.4)'; g.lineWidth = 3; g.strokeRect(10, 10, 108, 236); g.beginPath(); g.moveTo(10, 128); g.lineTo(118, 128); g.stroke(); stains(g, w, h, 16, 'rgba(120,60,20,', 6, 40, .3); noise(g, w, h, 18); });
  // ürün ve levha atlası 4x4
  TX.labels = tex(1024, 1024, (g) => {
    const cell = (i, fn) => { g.save(); g.translate((i % 4) * 256, Math.floor(i / 4) * 256); g.beginPath(); g.rect(0, 0, 256, 256); g.clip(); fn(); g.restore(); };
    const txt = (s, x, y, f, c, a = 'center') => { g.font = f; g.fillStyle = c; g.textAlign = a; g.textBaseline = 'middle'; g.fillText(s, x, y); };
    cell(0, () => { fillR(g, '#c23a22', 0, 0, 256, 256); fillR(g, '#f0c23a', 0, 150, 256, 106); g.save(); g.translate(128, 86); g.rotate(-.1); txt('ХРУСТ', 0, 0, '900 66px Arial', '#fff3d0'); g.restore(); g.fillStyle = '#e9a83a'; for (let i = 0; i < 6; i++) { g.beginPath(); g.ellipse(50 + i * 32, 200 + (i % 2) * 16, 28, 17, i, 0, 7); g.fill(); g.strokeStyle = '#a5691c'; g.lineWidth = 2; g.stroke(); } txt('паприка', 128, 140, '700 24px Arial', '#7b1f10'); });
    cell(1, () => { fillR(g, '#1d3d63', 0, 0, 256, 256); g.fillStyle = '#e8eef4'; g.beginPath(); g.moveTo(0, 150); g.lineTo(70, 90); g.lineTo(120, 130); g.lineTo(180, 70); g.lineTo(256, 150); g.lineTo(256, 170); g.lineTo(0, 170); g.fill(); txt('ПОЛЮС', 128, 206, '900 52px Arial', '#fff'); txt('КОЛА', 128, 40, '900 38px Arial', '#e35440'); });
    cell(2, () => { fillR(g, '#e6e0cc', 0, 0, 256, 256); fillR(g, '#2e6a50', 0, 86, 256, 90); txt('ПЕЛЬМЕНИ', 128, 131, '900 42px Arial', '#fff'); });
    cell(3, () => { fillR(g, '#b9b4a4', 0, 0, 256, 256); fillR(g, '#a2322a', 0, 70, 256, 110); txt('ТУШЁНКА', 128, 125, '900 42px Arial', '#f3e7c4'); });
    cell(4, () => { fillR(g, '#a2261d', 0, 0, 256, 256); txt('ПРОДУКТЫ', 128, 128, '900 40px Arial', '#f4ecd8'); });
    cell(5, () => { fillR(g, '#2b3f3a', 0, 0, 256, 256); txt('КОТЕЛЬНАЯ', 128, 108, '900 37px Arial', '#e9e2cc'); txt('№ 4', 128, 160, '900 40px Arial', '#e9e2cc'); });
    cell(6, () => { fillR(g, '#e8e2d2', 0, 0, 256, 256); fillR(g, '#a2261d', 0, 0, 256, 60); txt('ВНИМАНИЕ!', 128, 32, '900 34px Arial', '#fff'); for (let i = 0; i < 8; i++) fillR(g, '#6a6254', 24, 84 + i * 19, 208 - (i % 3) * 34, 6); });
    cell(7, () => { // özgün propaganda tarzı işçi posteri
      fillR(g, '#d8c79a', 0, 0, 256, 256); g.fillStyle = '#b23222'; for (let i = 0; i < 12; i++) { g.beginPath(); g.moveTo(128, 180); g.arc(128, 180, 260, i * Math.PI / 6, i * Math.PI / 6 + .26); g.fill(); } g.fillStyle = '#2a3230'; g.fillRect(96, 100, 64, 110); g.beginPath(); g.arc(128, 82, 26, 0, 7); g.fill(); g.fillRect(150, 40, 14, 90); g.fillRect(136, 30, 44, 20); fillR(g, '#2a3230', 0, 212, 256, 44); txt('ТЕПЛО = ЖИЗНЬ', 128, 235, '900 26px Arial', '#f1e3bc');
    });
    cell(8, () => { fillR(g, '#efe9da', 0, 0, 256, 256); fillR(g, '#9c2b22', 0, 0, 256, 58); txt('ДЕКАБРЬ', 128, 30, '900 34px Arial', '#fff'); for (let i = 0; i < 31; i++) { txt(i + 1, 28 + (i % 7) * 33, 84 + Math.floor(i / 7) * 36, '700 20px Arial', i % 7 > 4 ? '#b23222' : '#333'); } });
    cell(9, () => { fillR(g, '#4a3826', 0, 0, 256, 256); const q = g.createLinearGradient(0, 20, 0, 236); q.addColorStop(0, '#8aa3b5'); q.addColorStop(.6, '#d7c9a7'); q.addColorStop(1, '#6d7a5a'); g.fillStyle = q; g.fillRect(20, 20, 216, 216); g.fillStyle = '#33452f'; for (let i = 0; i < 9; i++) { const x = 30 + i * 24; g.beginPath(); g.moveTo(x, 90 + (i % 3) * 20); g.lineTo(x + 16, 196); g.lineTo(x - 16, 196); g.fill(); } fillR(g, '#cdd8dc', 20, 196, 216, 40); });
    cell(10, () => { fillR(g, '#d9d4c6', 0, 0, 256, 256); g.strokeStyle = '#222'; g.lineWidth = 8; g.beginPath(); g.arc(128, 128, 116, 0, 7); g.stroke(); for (let i = 0; i < 12; i++) { g.save(); g.translate(128, 128); g.rotate(i * Math.PI / 6); fillR(g, '#222', -4, -106, 8, 20); g.restore(); } });
    cell(11, () => { fillR(g, '#e9e4d4', 0, 0, 256, 256); txt('БЛОК', 128, 74, '900 48px Arial', '#1f3b57'); txt('9', 128, 168, '900 128px Arial', '#1f3b57'); });
    cell(12, () => { fillR(g, '#e9e4d4', 0, 0, 256, 256); txt('БЛОК', 128, 74, '900 48px Arial', '#1f3b57'); txt('7', 128, 168, '900 128px Arial', '#1f3b57'); });
    cell(13, () => { fillR(g, '#c98a4a', 0, 0, 256, 256); for (let i = 0; i < 6; i++) { g.strokeStyle = 'rgba(90,46,12,.6)'; g.lineWidth = 6; g.beginPath(); g.moveTo(20 + i * 40, 60); g.lineTo(44 + i * 40, 200); g.stroke(); } noise(g, 1024, 1024, 0); });
    cell(14, () => { fillR(g, '#dcd8ca', 0, 0, 256, 256); g.strokeStyle = '#333'; g.lineWidth = 6; g.beginPath(); g.arc(128, 128, 104, 0, 7); g.stroke(); g.strokeStyle = '#b02a1e'; g.lineWidth = 16; g.beginPath(); g.arc(128, 128, 86, -.6, .75); g.stroke(); g.strokeStyle = '#2c6e4c'; g.beginPath(); g.arc(128, 128, 86, 2.4, -.65); g.stroke(); txt('бар', 128, 176, '700 26px Arial', '#333'); });
    cell(15, () => { fillR(g, '#20262a', 0, 0, 256, 256); for (let y = 0; y < 5; y++) for (let x = 0; x < 3; x++) fillR(g, y == 0 && x == 2 ? '#c0392b' : '#8d9598', 40 + x * 64, 28 + y * 44, 44, 26); });
  }, { clamp: 1 });
  TX.books = tex(512, 128, (g, w, h) => { fillR(g, '#20130b', 0, 0, w, h); let x = 2; while (x < w - 8) { const bw = R(9, 24), bh = R(84, 122); g.fillStyle = pick2(['#6b2a22', '#2c4a43', '#8a7440', '#39405e', '#8c8a7c', '#4b2f3f', '#a65a32']); g.fillRect(x, h - bh, bw - 1, bh); fillR(g, 'rgba(230,200,130,.6)', x + 2, h - bh + 12, bw - 5, 3); fillR(g, 'rgba(230,200,130,.5)', x + 2, h - 22, bw - 5, 3); fillR(g, 'rgba(0,0,0,.3)', x + bw - 3, h - bh, 2, bh); x += bw; } });
  TX.blood = tex(256, 256, (g, w, h) => {
    g.clearRect(0, 0, w, h); g.fillStyle = 'rgba(92,6,6,.93)';
    for (let i = 0; i < 60; i++) { const a = R(0, 7), d = R(0, 1) ** 2 * 110, r = R(2, 20) * (1 - d / 130); g.beginPath(); g.arc(128 + Math.cos(a) * d, 96 + Math.sin(a) * d * .8, r, 0, 7); g.fill(); }
    for (let i = 0; i < 12; i++) { const x = R(60, 200); g.fillRect(x, R(80, 130), R(2, 5), R(30, 110)); }
  }, { clamp: 1 });
  TX.soft = tex(64, 64, (g) => { const q = g.createRadialGradient(32, 32, 0, 32, 32, 32); q.addColorStop(0, 'rgba(255,255,255,1)'); q.addColorStop(.4, 'rgba(255,255,255,.45)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 64, 64); }, { clamp: 1 });
  TX.foot = tex(64, 128, (g) => { g.clearRect(0, 0, 64, 128); g.fillStyle = 'rgba(70,84,110,.75)'; g.beginPath(); g.ellipse(32, 42, 17, 32, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(32, 102, 14, 17, 0, 0, 7); g.fill(); }, { clamp: 1 });
  TX.ice = tex(256, 256, (g, w, h) => { fillR(g, '#9fb6c6', 0, 0, w, h); stains(g, w, h, 30, 'rgba(255,255,255,', 10, 70, .35); stains(g, w, h, 18, 'rgba(20,50,80,', 10, 60, .3); g.strokeStyle = 'rgba(255,255,255,.5)'; for (let i = 0; i < 24; i++) { let x = R(0, w), y = R(0, h); g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 4; k++) g.lineTo(x += R(-30, 30), y += R(-30, 30)); g.stroke(); } noise(g, w, h, 16); });
  TX.coal = tex(128, 128, (g, w, h) => { fillR(g, '#15161a', 0, 0, w, h); for (let i = 0; i < 160; i++) { const v = R(14, 60); g.fillStyle = `rgb(${v},${v},${v + 5})`; g.beginPath(); const x = R(0, w), y = R(0, h); for (let k = 0; k < 5; k++) g.lineTo(x + R(-9, 9), y + R(-9, 9)); g.fill(); } });
  // yüzler: 8 hücre; 0 = düz beyaz (yüz olmayan parçalar)
  TX.face = tex(1024, 128, (g) => {
    fillR(g, '#ffffff', 0, 0, 1024, 128);
    const face = (i, skin, o) => {
      g.save(); g.translate(i * 128, 0); g.beginPath(); g.rect(0, 0, 128, 128); g.clip(); fillR(g, skin, 0, 0, 128, 128);
      const sh = (x, y, r, c, a) => { const q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, c + a + ')'); q.addColorStop(1, c + '0)'); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); };
      sh(44, 58, 16, 'rgba(60,24,14,', o.eyeSh || .5); sh(84, 58, 16, 'rgba(60,24,14,', o.eyeSh || .5); sh(36, 80, 18, 'rgba(200,70,50,', .28); sh(92, 80, 18, 'rgba(200,70,50,', .28);
      for (const x of [44, 84]) { g.fillStyle = o.white || '#e8e2d8'; g.beginPath(); g.ellipse(x, 59, 8, o.eh || 4.4, 0, 0, 7); g.fill(); g.fillStyle = o.iris || '#3f5560'; g.beginPath(); g.arc(x, 59, 3.8, 0, 7); g.fill(); g.fillStyle = '#0a0a0a'; g.beginPath(); g.arc(x, 59, o.pup || 1.9, 0, 7); g.fill(); g.strokeStyle = o.brow || '#3b2a1c'; g.lineWidth = o.bw || 4; g.beginPath(); g.moveTo(x - 10, 48 + (x < 64 ? 0 : -2)); g.lineTo(x + 10, 48 + (x < 64 ? -2 : 0)); g.stroke(); }
      g.fillStyle = 'rgba(80,34,20,.35)'; g.beginPath(); g.moveTo(64, 58); g.lineTo(73, 80); g.lineTo(55, 80); g.fill(); g.fillStyle = 'rgba(255,220,190,.35)'; g.fillRect(62, 56, 4, 20);
      if (o.stub) { g.globalAlpha = .4; sh(64, 102, 34, 'rgba(40,30,24,', .9); g.globalAlpha = 1; }
      g.strokeStyle = o.lip || '#8a4a3e'; g.lineWidth = 4; g.beginPath(); if (o.smile) { g.moveTo(30, 88); g.quadraticCurveTo(64, 122, 98, 88); g.stroke(); g.fillStyle = '#150606'; g.beginPath(); g.moveTo(30, 88); g.quadraticCurveTo(64, 124, 98, 88); g.quadraticCurveTo(64, 104, 30, 88); g.fill(); g.fillStyle = '#d8d0b8'; for (let k = 0; k < 9; k++) g.fillRect(38 + k * 6, 95 + Math.sin(k / 8 * 3.14) * 9, 4, 6); } else { g.moveTo(52, 94); g.quadraticCurveTo(64, 97, 76, 94); g.stroke(); }
      if (o.mus) { g.strokeStyle = o.mus; g.lineWidth = 9; g.beginPath(); g.moveTo(42, 90); g.quadraticCurveTo(64, 80, 86, 90); g.stroke(); }
      if (o.wr) { g.strokeStyle = 'rgba(90,50,34,.45)'; g.lineWidth = 1.6; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(34, 26 + k * 6); g.quadraticCurveTo(64, 22 + k * 6, 94, 26 + k * 6); g.stroke(); } for (const s of [-1, 1]) { g.beginPath(); g.moveTo(64 + s * 16, 78); g.quadraticCurveTo(64 + s * 26, 88, 64 + s * 22, 104); g.stroke(); } }
      g.restore();
    };
    face(1, '#d3a184', { brow: '#4a3422', stub: 1 });                         // Sergey
    face(2, '#d9ab8e', { brow: '#5a3a26', lip: '#b03a3a', bw: 3 });            // Galina
    face(3, '#c99a7e', { brow: '#8c8780', mus: '#8c8780', wr: 1, bw: 6 });     // Boris
    face(4, '#d8b196', { brow: '#b9b3a8', wr: 1, bw: 2 });                     // Vera
    face(5, '#c8b4a6', { smile: 1, pup: 3.8, iris: '#0a0a0a', eh: 6.5, eyeSh: .85, brow: '#4a3422' }); // taklit
    face(6, '#8d9da8', { white: '#dfe9ee', iris: '#dfe9ee', pup: .6, eyeSh: .95, eh: 5, brow: '#5c6a74', lip: '#2a2f36' }); // donmuş
    face(7, '#cfa084', { brow: '#2e2018' });                                   // sıradan
  }, { clamp: 1 });
}
const pick2 = a => a[Math.floor(rnd() * a.length)];
const labelUV = i => { const x = i % 4, y = Math.floor(i / 4); return [x / 4 + .002, 1 - (y + 1) / 4 + .002, (x + 1) / 4 - .002, 1 - y / 4 - .002]; };

/* --- geometri birleştirici: tek malzeme = tek çizim --- */
class GB {
  constructor(o = {}) { this.bufs = new Map(); this.m = null; this.stack = []; this.bone = 0; this.o = o; this.sub = o.sub || 0; }
  push(x = 0, y = 0, z = 0, ry = 0, rx = 0, rz = 0, s = 1) {
    const q = new T.Matrix4().makeRotationFromEuler(new T.Euler(rx, ry, rz, 'YXZ')); q.setPosition(x, y, z); if (s !== 1) q.multiply(new T.Matrix4().makeScale(s, s, s));
    this.stack.push(this.m); this.m = this.m ? this.m.clone().multiply(q) : q; return this;
  }
  pop() { this.m = this.stack.pop(); return this; }
  buf(mat) { let b = this.bufs.get(mat); if (!b) this.bufs.set(mat, b = { p: [], n: [], u: [], c: [], i: [], b: [] }); return b; }
  vert(b, x, y, z, nx, ny, nz, u, v, c) {
    if (this.m) { const e = this.m.elements; const X = e[0] * x + e[4] * y + e[8] * z + e[12], Y = e[1] * x + e[5] * y + e[9] * z + e[13], Z = e[2] * x + e[6] * y + e[10] * z + e[14]; const A = e[0] * nx + e[4] * ny + e[8] * nz, B = e[1] * nx + e[5] * ny + e[9] * nz, C = e[2] * nx + e[6] * ny + e[10] * nz; const l = Math.hypot(A, B, C) || 1; x = X; y = Y; z = Z; nx = A / l; ny = B / l; nz = C / l; }
    if (this.fuv) { u = this.fuv[0]; v = this.fuv[1]; }
    b.p.push(x, y, z); b.n.push(nx, ny, nz); b.u.push(u, v); b.c.push(c.r, c.g, c.b); b.b.push(this.bone); return b.p.length / 3 - 1;
  }
  /* a: sol alt, b: sağ alt, c: sağ üst, d: sol üst (önden bakınca) */
  quad(mat, a, b, c, d, o = {}) {
    const B = this.buf(mat), col = o.col ? toCol(o.col) : WHITE, col2 = o.col2 ? toCol(o.col2) : col;
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2];
    let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
    const uv = o.uv || [0, 0, 1, 1], s = o.sub ?? this.sub; const lu = Math.hypot(ux, uy, uz), lv = Math.hypot(vx, vy, vz);
    const nu = s ? Math.max(1, Math.min(40, Math.ceil(lu / s))) : 1, nv = s ? Math.max(1, Math.min(40, Math.ceil(lv / s))) : 1; const idx = [];
    for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) {
      const s1 = i / nu, t = j / nv, p = [0, 1, 2].map(k => (a[k] * (1 - s1) + b[k] * s1) * (1 - t) + (d[k] * (1 - s1) + c[k] * s1) * t);
      const cc = col2 === col ? col : col.clone().lerp(col2, t);
      idx.push(this.vert(B, p[0], p[1], p[2], nx, ny, nz, lerp(uv[0], uv[2], s1), lerp(uv[1], uv[3], t), cc));
    }
    for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const k = j * (nu + 1) + i; B.i.push(idx[k], idx[k + 1], idx[k + nu + 2], idx[k], idx[k + nu + 2], idx[k + nu + 1]); }
  }
  box(mat, x0, y0, z0, x1, y1, z1, o = {}) {
    const sk = o.skip || '', s = (mat.userData.scale || 1), f = o.fit; const U = (a, b, c, d) => f ? (Array.isArray(f) ? f : [0, 0, 1, 1]) : [a / s, b / s, c / s, d / s];
    if (!sk.includes('Z')) this.quad(mat, [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], { ...o, uv: U(x0, y0, x1, y1) });
    if (!sk.includes('z')) this.quad(mat, [x1, y0, z0], [x0, y0, z0], [x0, y1, z0], [x1, y1, z0], { ...o, uv: U(-x1, y0, -x0, y1) });
    if (!sk.includes('X')) this.quad(mat, [x1, y0, z1], [x1, y0, z0], [x1, y1, z0], [x1, y1, z1], { ...o, uv: U(-z1, y0, -z0, y1) });
    if (!sk.includes('x')) this.quad(mat, [x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0], { ...o, uv: U(z0, y0, z1, y1) });
    if (!sk.includes('Y')) this.quad(mat, [x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0], { ...o, uv: U(x0, -z1, x1, -z0) });
    if (!sk.includes('y')) this.quad(mat, [x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1], { ...o, uv: U(x0, z0, x1, z1) });
  }
  /* merkezli kutu */
  cb(mat, x, y, z, w, h, d, o) { this.box(mat, x - w / 2, y - h / 2, z - d / 2, x + w / 2, y + h / 2, z + d / 2, o); }
  /* y ekseninde silindir / koni */
  cyl(mat, x, y0, z, y1, r0, r1, seg = 8, o = {}) {
    const B = this.buf(mat), col = o.col ? toCol(o.col) : WHITE, col2 = o.col2 ? toCol(o.col2) : col, sc = mat.userData.scale || 1, uv = o.uv; const h = y1 - y0, sl = (r0 - r1) / (h || 1), nl = Math.hypot(1, sl); const base = [];
    for (let i = 0; i <= seg; i++) { const a = i / seg * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), u = uv ? lerp(uv[2], uv[0], i / seg) : i / seg * Math.max(1, Math.round(Math.PI * 2 * r0 / sc)); base.push(this.vert(B, x + c * r0, y0, z + s * r0, c / nl, sl / nl, s / nl, u, uv ? uv[1] : y0 / sc, col), this.vert(B, x + c * r1, y1, z + s * r1, c / nl, sl / nl, s / nl, u, uv ? uv[3] : y1 / sc, col2)); }
    for (let i = 0; i < seg; i++) { const a = base[i * 2], b = base[i * 2 + 1], c = base[i * 2 + 2], d = base[i * 2 + 3]; B.i.push(a, b, d, a, d, c); }
    const cap = (y, r, n) => { if (r < .002) return; const m = this.vert(B, x, y, z, 0, n, 0, .5, .5, n > 0 ? col2 : col); let pr = -1; for (let i = 0; i <= seg; i++) { const a = i / seg * Math.PI * 2; const v = this.vert(B, x + Math.cos(a) * r, y, z + Math.sin(a) * r, 0, n, 0, .5 + Math.cos(a) * .5, .5 + Math.sin(a) * .5, n > 0 ? col2 : col); if (i) n > 0 ? B.i.push(m, v, pr) : B.i.push(m, pr, v); pr = v; } };
    if (!o.open) { cap(y1, r1, 1); cap(y0, r0, -1); }
  }
  /* iki nokta arası boru */
  pipe(mat, a, b, r, seg = 6, o = {}) {
    const d = V3(b[0] - a[0], b[1] - a[1], b[2] - a[2]), l = d.length(); const q = new T.Quaternion().setFromUnitVectors(V3(0, 1, 0), d.normalize()); const m = new T.Matrix4().compose(V3(...a), q, V3(1, 1, 1));
    this.stack.push(this.m); this.m = this.m ? this.m.clone().multiply(m) : m; this.cyl(mat, 0, 0, 0, l, r, o.r1 ?? r, seg, o); this.m = this.stack.pop();
  }
  ball(mat, x, y, z, rx, ry, rz, o = {}) {
    const B = this.buf(mat), col = o.col ? toCol(o.col) : WHITE, W = o.w || 10, H = o.h || 7, id = []; const uvf = o.uvf;
    for (let j = 0; j <= H; j++) for (let i = 0; i <= W; i++) { const a = i / W * Math.PI * 2, t = j / H * Math.PI, sx = Math.sin(t) * Math.cos(a), sy = Math.cos(t), sz = Math.sin(t) * Math.sin(a); const uv = uvf ? uvf(sx, sy, sz) : [i / W, 1 - j / H]; id.push(this.vert(B, x + sx * rx, y + sy * ry, z + sz * rz, sx / rx, sy / ry, sz / rz, uv[0], uv[1], col)); if (!this.m) { const k = B.n.length - 3, l = Math.hypot(B.n[k], B.n[k + 1], B.n[k + 2]); B.n[k] /= l; B.n[k + 1] /= l; B.n[k + 2] /= l; } }
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const k = j * (W + 1) + i; B.i.push(id[k], id[k + 1], id[k + W + 2], id[k], id[k + W + 2], id[k + W + 1]); }
  }
  geos() {
    const out = [];
    for (const [mat, b] of this.bufs) {
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(b.p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(b.n, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(b.u, 2)); g.setAttribute('aCol', new T.Float32BufferAttribute(b.c, 3));
      if (this.o.bones) g.setAttribute('aBone', new T.Float32BufferAttribute(b.b, 1)); g.setIndex(b.i); out.push([mat, g]);
    } return out;
  }
  build(parent, o = {}) {
    const grp = o.group || new T.Group();
    for (const [mat, g] of this.geos()) { if (o.ao) bakeAO(g, o.ao); g.computeBoundingSphere(); const m = new T.Mesh(g, mat); if (o.order) m.renderOrder = o.order; if (mat.transparent) m.renderOrder = 5; grp.add(m); }
    if (parent) parent.add(grp); return grp;
  }
}
const WHITE = new T.Color(1, 1, 1), _cc = new Map();
const toCol = c => { if (c.isColor) return c; let k = _cc.get(c); if (!k) _cc.set(c, k = new T.Color(c)); return k; };
