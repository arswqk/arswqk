/* ===================== 3b. DURUŞLAR: insanların ve yaratıkların hareketleri ===================== */
const _ex = (h, n, x = 0, y = 0, z = 0) => { h.ex[HI[n]] = { x, y, z }; };
Object.assign(Human.prototype, {
  /* nefes + ağırlık aktarma: durağan insan hiç tam durmaz */
  breathe(t, k = 1) { const b = Math.sin(t * 1.55 + this.ph) * .5 + .5; _ex(this, 'chest', -.022 * b * k, 0, 0); _ex(this, 'clavL', 0, 0, .03 * b * k); _ex(this, 'clavR', 0, 0, -.03 * b * k); },
  idle(t) {
    this.zero(); const r = this.rot, s = Math.sin(t * .42), q = Math.sin(t * .23 + 1); this.breathe(t);
    r[0].z = s * .035; r[7].z = -s * .035 + .03; r[9].z = -s * .035 - .03; this.off.x = -s * .025; r[8].x = Math.max(0, s) * .1; r[7].x = -Math.max(0, s) * .06; r[10].x = Math.max(0, -s) * .1; r[9].x = -Math.max(0, -s) * .06;
    r[1].x = .03; r[1].z = -s * .03; r[1].y = q * .05; r[2].y = q * .1; r[2].x = .02 + Math.sin(t * .31) * .03; r[3].x = -.06 + s * .03; r[5].x = -.05 - s * .03; r[4].x = -.2; r[6].x = -.22; this.curl[0] = .25; this.curl[1] = .3;
  },
  walk(ph, k = 1) {
    this.zero(); const r = this.rot, s = Math.sin(ph), c = Math.cos(ph); r[0].y = -s * .09 * k; r[0].z = c * .025; r[1].y = s * .16 * k; r[1].x = .05 * k; r[2].y = -s * .05; r[2].x = -.02;
    r[7].x = -s * .46 * k - .05; r[9].x = s * .46 * k - .05; r[8].x = .1 + Math.max(0, Math.cos(ph - .35)) * .85 * k; r[10].x = .1 + Math.max(0, -Math.cos(ph - .35)) * .85 * k;
    r[3].x = s * .38 * k; r[5].x = -s * .38 * k; r[4].x = -.28 - Math.max(0, -s) * .25; r[6].x = -.28 - Math.max(0, s) * .25; this.curl[0] = this.curl[1] = .35; this.off.x = c * .015;
  },
  talk(t) {
    this.idle(t); const r = this.rot, a = Math.sin(t * 2.3), b = Math.sin(t * 1.7 + 2), g = Math.max(0, Math.sin(t * .8)); r[5].x = -.35 - g * .35 + a * .1; r[5].z = -.12; r[6].x = -.7 - g * .55 + b * .2; r[6].y = .2 * a; this.hr[1].x = -.2 + .25 * b; this.curl[1] = .15 + .2 * (a * .5 + .5);
    r[2].x = .02 + Math.sin(t * 3.3) * .045; r[2].z = b * .05; this.jaw = Math.max(0, Math.sin(t * 13) * .5 + Math.sin(t * 7.3) * .5) * .65;
  },
  /* oturma: ph yüksekliğe göre değil, ayaklar yere basar */
  sit(t = 0) { this.zero(); this.breathe(t); const r = this.rot; r[0].x = -.08; r[7].x = r[9].x = -1.45; r[7].z = .1; r[9].z = -.1; r[8].x = 1.4; r[10].x = 1.36; r[1].x = .16; r[2].x = -.05 + Math.sin(t * .5) * .04; r[2].y = Math.sin(t * .31) * .22; r[3].x = -.5; r[5].x = -.55; r[4].x = -.62; r[6].x = -.58; r[4].z = -.18; r[6].z = .18; this.curl[0] = this.curl[1] = .35; },
  drive(t = 0) { this.sit(t); const r = this.rot, s = Math.sin(t * .7) * .06; r[1].x = .05; r[3].x = -1.05 + s; r[5].x = -1.05 - s; r[4].x = -.75; r[6].x = -.75; this.curl[0] = this.curl[1] = 1.3; r[2].y = 0; },
  /* cama ya da yere vurma: iki yumruk */
  bang(t) { this.zero(); const r = this.rot, a = Math.sin(t * 9), b = Math.sin(t * 9 + 2.4); r[3].x = -2.1 + a * .4; r[4].x = -.7 - a * .35; r[5].x = -2.1 + b * .4; r[6].x = -.7 - b * .35; r[3].z = -.1; r[5].z = .1; r[1].x = .15; r[2].x = -.12; this.curl[0] = this.curl[1] = 1.5; this.jaw = .6 + .3 * a; r[7].x = -.2; r[8].x = .2; },
  knock(t) { this.idle(t); const r = this.rot, k = t % 5.2, h = k < .9 ? Math.max(0, Math.sin(k / .3 * Math.PI * 2)) : 0; r[5].x = k < 1.5 ? -1.35 : -.2; r[6].x = k < 1.5 ? -1.0 + h * .35 : -.25; this.curl[1] = 1.5; r[1].x = .06; },
  help(t) { this.idle(t); const r = this.rot; r[5].x = -2.75; r[5].z = -.1 + Math.sin(t * 5) * .32; r[6].z = Math.sin(t * 5 - .7) * .3; r[3].x = -1.5; r[4].x = -.75; this.hr[0].x = -1; this.curl[0] = 0; this.curl[1] = .05; r[2].y = 0; r[2].x = -.05; },
  /* ritmik, yanlış el sallama: yalnızca bilek oynar */
  wave(t) { this.zero(); this.breathe(t, .3); const r = this.rot; r[5].x = -2.6; r[6].x = -.35; this.hr[1].z = (Math.floor(t * 1.5) % 2 ? .5 : -.5); this.curl[1] = 0; r[2].z = .28; },
  fall(t) { this.zero(); this.ground = false; const r = this.rot; r[3].x = -2.2 + Math.sin(t * 9) * .7; r[3].z = .9; r[5].x = -2 + Math.sin(t * 8 + 1) * .7; r[5].z = -.9; r[7].x = -.6 + Math.sin(t * 7) * .5; r[9].x = .5 + Math.sin(t * 6) * .5; r[8].x = .8; r[10].x = 1; this.jaw = 1; },
  lie() { this.zero(); this.ground = false; this.noBlink = true; const r = this.rot; r[0].x = -Math.PI / 2; this.off.y = -R0[0].y + .12; r[3].z = 1.05; r[3].x = -.2; r[4].x = -.5; r[5].z = -.7; r[6].x = -.8; r[7].z = .22; r[8].x = .5; r[9].x = -.2; r[2].y = .7; r[2].x = -.15; this.curl[0] = .5; this.curl[1] = .4; this.jaw = .35; },
  /* yüzünü duvara dönmüş, kolları sarkık */
  wall(t) { this.zero(); this.breathe(t, .5); const r = this.rot; r[1].x = .1; r[2].x = .42; r[3].x = -.05; r[5].x = -.05; r[4].x = -.05; r[6].x = -.05; r[3].z = .02; r[5].z = -.02; this.curl[0] = this.curl[1] = .1; this.off.z = Math.sin(t * .7) * .012; },
  still() { this.zero(); const r = this.rot; r[4].x = r[6].x = -.08; this.curl[0] = this.curl[1] = .2; },
  phone(t) { this.idle(t); const r = this.rot; r[5].x = -.62; r[6].x = -1.45; r[6].y = .5; r[2].x = .32; this.curl[1] = .9; },
  shop(t) { this.idle(t); const r = this.rot, k = (Math.sin(t * .45) * .5 + .5), q = smooth(.25, .7, k); r[5].x = lerp(-.1, -1.5, q); r[6].x = lerp(-.25, -.35, q); this.curl[1] = lerp(.2, .9, smooth(.7, .95, k)); r[2].x = .1; r[2].y = .22 * Math.sin(t * .7); r[3].x = -.35; r[4].x = -1.25; this.curl[0] = 1.2; },
  counter(t) { this.idle(t); const r = this.rot; r[1].x = .2; r[3].x = -.62; r[4].x = -.55; r[5].x = -.62; r[6].x = -.55; r[3].z = .12; r[5].z = -.12; this.hr[0].x = this.hr[1].x = -.7; this.curl[0] = this.curl[1] = .05; r[2].x = -.05; },
  hang(t) { this.idle(t); const r = this.rot, s = Math.sin(t * 1.1) * .05; r[5].x = -2.95 + s; r[5].z = -.05; r[6].x = -.25; this.curl[1] = 1.5; r[1].z = s * .6; r[0].z = s * .4; },
  smoke(t) { this.idle(t); const r = this.rot, k = t % 6, q = smooth(0, .8, k) * (1 - smooth(2, 2.8, k)); r[5].x = lerp(-.25, -.85, q); r[6].x = lerp(-.7, -2.2, q); this.curl[1] = .8; r[3].x = -.3; r[4].x = -1.35; r[2].x = q * -.05; },
  cower(t) { this.zero(); const r = this.rot, s = Math.sin(t * 17) * .015; r[7].x = -1.9; r[9].x = -1.85; r[8].x = 2.15; r[10].x = 2.1; r[1].x = .55 + s; r[2].x = .4; r[3].x = -2.3; r[4].x = -1.7; r[5].x = -2.35; r[6].x = -1.75; r[3].z = -.25; r[5].z = .25; },
  /* bıçakla atılma: k 0→1 */
  lunge(k, t = 0) { this.zero(); const r = this.rot, a = smooth(0, .4, k), b = smooth(.4, .72, k), s = k >= 1 ? Math.max(0, Math.sin(t * 9)) : 0; r[1].x = .1 - a * .12 + b * .5; r[1].y = -a * .5 + b * .8 - s * .3; r[5].x = -a * 2.75 + b * 1.5 - s * 1.1; r[5].z = -.2; r[6].x = -.4 - a * .8 + b * .7; r[3].x = -.3 - b * 1.2; r[4].x = -.5; this.curl[1] = 1.55; this.curl[0] = .9; r[7].x = -.1 - b * .7; r[8].x = .15 + b * .5; r[9].x = .1 + b * .35; r[10].x = .2; r[2].x = -.1 - b * .2; },
  /* arkasından yakalanma */
  struck(k, t = 0) { this.zero(); const r = this.rot, a = smooth(0, .35, k), j = Math.sin(t * 13) * .05 * a; r[1].x = -.25 * a + j; r[1].y = .3 * a; r[2].x = -.55 * a; r[2].z = .25 * a; r[3].x = -1.5 * a; r[3].z = .6 * a; r[4].x = -1.2 * a; r[5].x = -1.1 * a; r[5].z = -.5 * a; r[6].x = -1.5 * a; r[7].x = -.45 * a; r[8].x = .85 * a; r[9].x = -.1 * a; r[10].x = .5 * a; this.jaw = a; this.lid = -.4 * a; this.curl[0] = this.curl[1] = .1; },
  /* ---- yaratıklar ---- */
  mstand(t, s = 0) {
    const id = this.id; if (id === 'surunen') return this.crawl(this.ph, t, 0); this.zero(); const r = this.rot, tw = Math.sin(t * 19 + s) > .985 ? 1 : 0;
    if (id === 'uzun') { this.breathe(t * .5, .6); r[1].x = .1; r[1].z = Math.sin(t * .4 + s) * .02; r[2].x = .28; r[2].z = .14 + Math.sin(t * .27 + s) * .05 + tw * .5; r[4].x = r[6].x = -.06; r[3].z = .03; r[5].z = -.03; this.curl[0] = this.curl[1] = .3 + tw; this.noBlink = true; }
    else { r[1].x = .02; r[2].z = .3 + Math.sin(t * .5 + s) * .08; r[2].x = -.05; r[2].y = Math.sin(t * .21 + s) * .1 + tw * .5; r[4].x = r[6].x = -.05; r[3].z = .02; r[5].z = -.02; this.jaw = .12 + tw * .7; this.noBlink = true; this.curl[0] = this.curl[1] = .05; }
  },
  mwalk(ph, t, run) {
    const id = this.id; if (id === 'surunen') return this.crawl(ph, t, run ? 1 : .55); const r = this.rot;
    if (id === 'uzun') { this.walk(ph * .62, .75); r[1].x = run ? .42 : .12; r[2].x = run ? -.3 : .2; r[2].z = .15; r[3].x *= .3; r[5].x *= .3; if (run) { r[3].x = -1.35 + Math.sin(ph * .62) * .2; r[5].x = -1.35 - Math.sin(ph * .62) * .2; } r[4].x = r[6].x = -.15; this.curl[0] = this.curl[1] = run ? 0 : .3; this.noBlink = true; }
    else { /* taklit: yürümeyi ezberlemiş ama kolları unutmuş */ this.walk(ph, run ? 1.15 : .7); r[3].x = r[5].x = run ? .35 : -.02; r[4].x = r[6].x = 0; r[1].y = 0; r[1].x = run ? .3 : 0; r[2].x = run ? -.35 : 0; r[2].z = .3; this.jaw = run ? 1 : .15; this.curl[0] = this.curl[1] = 0; this.noBlink = true; }
  },
  crawl(ph, t, k = 1) {
    this.zero(); this.ground = false; this.noBlink = true; const r = this.rot, s = Math.sin(ph), c = Math.cos(ph), q = Math.sin(t * 21) > .97 ? 1 : 0; const H = this.R0[0].y; this.off.set(s * .05 * k, -H + .46 + Math.abs(c) * .03 * k, -.32);
    r[0].x = 1.36; r[0].y = s * .14 * k; r[0].z = 0; r[1].x = .1; r[1].z = s * .16 * k; r[2].x = -1.22 + q * .3; r[2].z = Math.sin(t * .9) * .25 + q * .4;
    r[3].x = -1.85 - s * .55 * k; r[5].x = -1.85 + s * .55 * k; r[3].z = .42; r[5].z = -.42; r[4].x = -.35 - Math.max(0, c) * .55 * k; r[6].x = -.35 - Math.max(0, -c) * .55 * k; this.hr[0].x = this.hr[1].x = -.75; this.curl[0] = this.curl[1] = .35;
    r[7].x = -1.42 + s * .45 * k; r[9].x = -1.42 - s * .45 * k; r[7].z = .4; r[9].z = -.4; r[8].x = 1.72 + Math.max(0, -c) * .3 * k; r[10].x = 1.72 + Math.max(0, c) * .3 * k; this.jaw = .3 + q * .6;
  },
  matk(k) { const r = this.rot, a = k < .5 ? k * 2 : 2 - k * 2; if (this.id === 'surunen') { r[0].x = 1.36 - a * .7; r[3].x = -2.7 * a - 1.2 * (1 - a); r[5].x = -2.5 * a - 1.2 * (1 - a); this.jaw = a; return; } r[3].x = -1.9 * a - .3; r[5].x = -1.7 * a - .4; r[4].x = -.3; r[6].x = -.3; r[1].x = .2 + a * .25; r[2].x = -.4 * a; this.jaw = a; this.curl[0] = this.curl[1] = a > .5 ? 1.1 : 0; },
  reach() { const r = this.rot; r[3].x = -1.75; r[5].x = -1.7; r[4].x = r[6].x = -.1; r[1].x = .2; r[2].x = -.15; this.curl[0] = this.curl[1] = .1; }
});
/* poz adı → çağrı */
const POSE = { idle: (r, n) => r.idle(n.t), talk: (r, n) => r.talk(n.t), sit: (r, n) => r.sit(n.t), drive: (r, n) => r.drive(n.t), bang: (r, n) => r.bang(n.t), knock: (r, n) => r.knock(n.t), help: (r, n) => r.help(n.t), wave: (r, n) => r.wave(n.t), fall: (r, n) => r.fall(n.t), lie: r => r.lie(), still: r => r.still(), wall: (r, n) => r.wall(n.t), phone: (r, n) => r.phone(n.t), shop: (r, n) => r.shop(n.t), counter: (r, n) => r.counter(n.t), hang: (r, n) => r.hang(n.t), smoke: (r, n) => r.smoke(n.t), cower: (r, n) => r.cower(n.t), mim: (r, n) => r.mstand(n.t), reach: (r, n) => { r.mstand(n.t); r.reach(); }, lunge: (r, n) => r.lunge(n.k || 0, n.t), struck: (r, n) => r.struck(n.k || 0, n.t) };
