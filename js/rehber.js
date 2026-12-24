'use strict';
/* Rehber: oyuncu görevinin yerini 15 saniyede bulamazsa yerde akan oklar ve ekranda bir ok yolu gösterir. */
{
  const { sin, cos, min, max, abs, hypot, atan2, PI } = Math, N = 14, ARA = 1.35, BEKLE = 15, oy = O.oy, $ = i => document.getElementById(i), V = new THREE.Vector3(), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0);
  let ag, sure = 0, anahtar = '', hdf = null, hT = 0, yol = null, yT = 0, guc = 0, akis = 0, uyari = 0; const son = { x: 1e9, z: 0, hx: 1e9, hz: 0 };
  const oge = () => { const s = new THREE.Shape(); [[0, .36], [.34, 0], [.34, -.2], [0, .16], [-.34, -.2], [-.34, 0]].forEach((p, i) => i ? s.lineTo(...p) : s.moveTo(...p)); const g = new THREE.ShapeGeometry(s); g.rotateX(PI / 2); return g; };
  O.rehberKur = () => {
    const mal = new THREE.MeshBasicMaterial({ color: new THREE.Color(1.05, .6, .03), transparent: true, opacity: .9, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, fog: false }); ag = O.rehberAg = new THREE.InstancedMesh(oge(), mal, N); ag.frustumCulled = false; ag.castShadow = ag.receiveShadow = false; ag.renderOrder = 3; ag.visible = false; O.sahne.add(ag);
  };
  /* hedef: varsa görevin işareti, yoksa şu an yapılabilecek en yakın iş */
  const hedefBul = () => {
    const I = O.isaretYer; if (I) return typeof I === 'function' ? I() : I; if (!$('gorevYazi').textContent) return null; let en = null, eu = 1e9;
    for (const e of O.etkiler) { if (e.kalici || e.istege || (e.gerekli && !e.gerekli()) || (e.kosul && !e.kosul())) continue; const n = e.npc; if (n && (n.gizli || n.silindi || (!n.sag && !e.olu))) continue; const x = n ? n.x : e.p[0], y = n ? n.y + 2 : e.p[1] + .3, z = n ? n.z : e.p[2], u = hypot(x - oy.p.x, z - oy.p.z); if (u < eu) { eu = u; en = [x, y, z]; } } return en;
  };
  const goster = a => { $('yolOk').classList.toggle('acik', a); };
  O.rehberGuncelle = dt => {
    if (!ag) return; const kilit = oy.kilit || oy.bakKilit || oy.oturuyor || O.ui.acik || !oy.sag || oy.yikik; hT -= dt; if (hT < 0) { hT = .3; hdf = hedefBul(); const a = $('gorevYazi').textContent + '|' + $('gorevAlt').textContent.replace(/\d+[.,]\d+/g, '') + (Array.isArray(O.isaretYer) ? O.isaretYer.map(Math.round).join() : ''); if (a !== anahtar) { anahtar = a; sure = 0; } }
    if (!kilit) sure += dt; const u = hdf ? hypot(hdf[0] - oy.p.x, hdf[2] - oy.p.z) : 0, ac = O.ayar.rehber && hdf && !kilit && sure > BEKLE; guc = O.sonum(guc, ac ? 1 : 0, ac ? 3 : 9, dt);
    if (ac && !uyari) { uyari = 1; O.ui.ipucu('Sarı oklar görev yerini gösteriyor', 5); } if (guc < .02) { if (ag.visible) { ag.visible = false; goster(false); yol = null; } return; }
    /* yol: yarım saniyede bir, yalnız oyuncu ya da hedef yer değiştirdiyse yeniden aranır */
    yT -= dt; if (hdf && yT < 0) { yT = .5; if (!yol || hypot(son.x - oy.p.x, son.z - oy.p.z) > .6 || hypot(son.hx - hdf[0], son.hz - hdf[2]) > .8) { son.x = oy.p.x; son.z = oy.p.z; son.hx = hdf[0]; son.hz = hdf[2]; yol = [[oy.p.x, oy.p.z], ...O.yolBul(oy.p.x, oy.p.z, hdf[0], hdf[2])]; } }
    ag.visible = u > 2.2 && !!yol; if (!hdf) return goster(false); akis = (akis + dt * (O.azHareket ? 0 : 1.5)) % ARA; let on = [hdf[0], hdf[2]];
    if (yol) {
      let i = 0, g = 1.3 + akis, ka = 0, top = 0; for (let k = 1; k < yol.length; k++) top += hypot(yol[k][0] - yol[k - 1][0], yol[k][1] - yol[k - 1][1]); let y = oy.p.y;
      for (let k = 1; k < yol.length && i < N; k++) { const a = yol[k - 1], b = yol[k], L = hypot(b[0] - a[0], b[1] - a[1]); if (ka < 4 && ka + L >= 4) { const f = (4 - ka) / L; on = [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f]; } while (g < ka + L && i < N && g < top - .7) { const f = (g - ka) / L, x = a[0] + (b[0] - a[0]) * f, z = a[1] + (b[1] - a[1]) * f; y = O.zemin(x, z, y + O.BASAMAK + .25); const uc = min(1, (g - 1.1) / .9) * min(1, (1.3 + ARA * N - g) / 3) * guc; Q.setFromAxisAngle(Y, atan2(b[0] - a[0], b[1] - a[1])); S.setScalar(max(.001, uc)); M.compose(V.set(x, y + .05, z), Q, S); ag.setMatrixAt(i++, M); g += ARA; } ka += L; } ag.count = i; ag.instanceMatrix.needsUpdate = true;
    }
    /* ekrandaki ok: hedef görünüyorsa üstünde durur, değilse dönülecek yönü gösterir */
    const e = $('yolOk'), W = innerWidth, H = innerHeight; V.set(hdf[0], hdf[1], hdf[2]).project(O.kamera); const gor = V.z < 1 && abs(V.x) < .92 && abs(V.y) < .8; let x, yy, d; if (gor) { x = (V.x * .5 + .5) * W; yy = (-V.y * .5 + .5) * H - 62 - (O.azHareket ? 0 : abs(sin(O.zaman * 4)) * 9); d = PI; } else { const a = O.aciFark(oy.yon, atan2(-(on[0] - oy.p.x), -(on[1] - oy.p.z))); x = W / 2 - sin(a) * min(W * .33, 190); yy = H * .46 - cos(a) * min(H * .3, 150); d = -a; }
    e.style.transform = `translate(calc(${x.toFixed(1)}px - 50%),calc(${yy.toFixed(1)}px - 50%))`; e.firstElementChild.style.transform = `rotate(${d.toFixed(3)}rad)`; const m = gor ? '' : Math.round(u) + ' m'; if (e.lastElementChild.textContent !== O.cev(m)) e.lastElementChild.textContent = m; goster(!!ac);
  };
  O.rehberDurum = () => ({ sure, guc, hdf, ok: ag && ag.visible ? ag.count : 0 });
}
