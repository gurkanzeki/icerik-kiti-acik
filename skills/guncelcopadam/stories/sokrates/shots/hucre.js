// hucre.js : the prison cell, night. ONE warm light: the glowing cup (plus a weak oil lamp in a niche and cold moonlight).
//   'kase'  Socrates seated, the cup in his hands, slow push in (opening)
//   'genis' the whole cell, the cup on a stool beside him
//   'kriton' Kriton offers a purse, Socrates shakes his head
//   'icme'  he lifts the cup to his mouth
//   'son'   eyes closed, Kriton bows his head, a rooster by the door, the glow sinks
//   'bos'   the empty bench, the cup alone
import { card, quad, lerp, smoother, clamp01, ramp, PAL, glowTex, setCam, KADRO, HERO, MOON, stoneTex, pool, shadow, kupa, kupaPaint, kese, kandil, horoz,
  move, handAt, NIGHT, lit, shown } from './_ortak.js';
import { kuklaCard, talk, blink } from '/engine/src/kukla.js';
import { hangTag, nameLabel } from '/engine/src/kit.js';

export const CUES = info => ({
  kase: [{ t: .1, k: 'parilti' }], genis: [{ t: .3, k: 'saat' }], kriton: [{ t: .6, k: 'kagit' }, { t: 2.9, k: 'tik' }],
  icme: [{ t: .5, k: 'cam' }, { t: 1.6, k: 'sonme' }], son: [{ t: .4, k: 'sonme' }], bos: [{ t: .2, k: 'ruzgar' }],
}[info.v] || []);

let S, K, stool, halo, haloS, cupS, rooster, door;
const SP = [0, 0, -1.25], KP = [-.78, 0, -1.0], H = 1.75;

export async function setup(ctx, G) {
  // back wall: big dressed stones, a barred window up left (moonlight), a niche with an oil lamp right
  card(G, 7, 4.6, (g, w, h) => {
    stoneTex(g, w, h, { seed: 11, base: '#211b19', rows: 9, cols: 6, vary: .1 });
    const wx = w * .26, wy = h * .2, ww = w * .1, wh = h * .14;
    pool(g, w, h, wx + ww / 2, wy + wh / 2, w * .2, .22, MOON);
    g.fillStyle = '#1c2640'; g.fillRect(wx, wy, ww, wh); pool(g, w, h, wx + ww / 2, wy + wh / 2, ww * .7, .5, MOON);
    g.strokeStyle = '#120e0c'; g.lineWidth = ww * .09; for (let i = 1; i < 4; i++) { g.beginPath(); g.moveTo(wx + ww * i / 4, wy); g.lineTo(wx + ww * i / 4, wy + wh); g.stroke(); }
    g.lineWidth = ww * .06; g.strokeRect(wx, wy, ww, wh);
    const nx = w * .74, ny = h * .5; g.fillStyle = '#16110e'; g.beginPath(); g.roundRect(nx - w * .05, ny - h * .07, w * .1, h * .1, [w * .05, w * .05, 0, 0]); g.fill();
    pool(g, w, h, nx, ny - h * .02, w * .18, .3, '255,190,110');
    pool(g, w, h, w * .5, h * .78, w * .3, .32);      // the cup's warm pool behind Socrates
  }, { pos: [0, 2.3, -2.4], px: 110, order: 1 });
  card(G, .26, .2, (g, w, h) => kandil(g, w * .4, h * .6, w * .26, 0), { pos: [1.36, 2.12, -2.38], px: 500, order: 2 });
  // side walls (depth) and the door left
  card(G, 4, 4.6, (g, w, h) => { stoneTex(g, w, h, { seed: 12, base: '#1a1514', rows: 9, cols: 4 }); pool(g, w, h, w * .9, h * .8, w * .4, .12); },
    { pos: [-2.6, 2.3, -.4], rot: [0, Math.PI / 2, 0], px: 90, order: 1 });
  door = card(G, 1.1, 2.2, (g, w, h) => { g.fillStyle = '#2a1a10'; g.fillRect(0, 0, w, h); g.strokeStyle = '#120a06'; g.lineWidth = w * .04;
    for (let i = 1; i < 5; i++) { g.beginPath(); g.moveTo(w * i / 5, 0); g.lineTo(w * i / 5, h); g.stroke(); }
    g.fillStyle = '#4a4038'; for (const y of [.2, .8]) g.fillRect(0, h * y, w, h * .05); g.strokeRect(0, 0, w, h); },
    { pos: [-2.58, 1.1, .3], rot: [0, Math.PI / 2, 0], px: 160, order: 2 });
  // floor: big flagstones, lit around the bench
  card(G, 7, 6, (g, w, h) => { stoneTex(g, w, h, { seed: 13, base: '#221c18', rows: 6, cols: 6 }); pool(g, w, h, w * .5, h * .25, w * .3, .3); shadow(g, w * .5, h * .2, w * .14, h * .04, .4); },
    { pos: [0, 0, .4], rot: [-Math.PI / 2, 0, 0], px: 90, order: 0 });
  // stone bench behind Socrates (he sits on it: card order puts it under him)
  card(G, 1.9, .5, (g, w, h) => { stoneTex(g, w, h, { seed: 14, base: '#3a332e', rows: 1, cols: 3 }); pool(g, w, h, w * .5, 0, w * .4, .35); g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, h * .85, w, h * .15); },
    { pos: [0, .25, -1.42], px: 200, order: 10 });
  // a straw mat and a water jug (fill the room: this style wants 10-20 things)
  card(G, 1.2, .5, (g, w, h) => { g.fillStyle = '#8a7044'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(40,25,10,.4)'; g.lineWidth = 3; for (let i = 0; i < 30; i++) { g.beginPath(); g.moveTo(i * w / 30, 0); g.lineTo(i * w / 30, h); g.stroke(); } },
    { pos: [1.6, .005, -1.2], rot: [-Math.PI / 2, 0, 0], px: 160, order: 3 });
  card(G, .4, .6, (g, w, h) => { g.beginPath(); g.ellipse(w / 2, h * .62, w * .4, h * .32, 0, 0, 7); g.fillStyle = '#8a4a2a'; g.fill(); g.lineWidth = w * .05; g.strokeStyle = PAL.ink; g.stroke();
    g.fillRect(w * .36, h * .12, w * .28, h * .24); g.strokeRect(w * .36, h * .12, w * .28, h * .24); pool(g, w, h, w * .2, h * .6, w * .4, .25); },
    { pos: [1.35, .3, -1.6], px: 300, order: 12 });
  // the people
  S = kuklaCard(G, KADRO.sokrates, { h: H, pos: SP, order: 20, wide: 1.2 });
  K = kuklaCard(G, KADRO.kriton, { h: H, pos: KP, order: 21, wide: 1.2 });
  // stool with the cup (genis / bos)
  stool = card(G, .5, .42, (g, w, h) => { g.fillStyle = '#4a3020'; g.fillRect(0, 0, w, h * .18); g.fillRect(w * .1, 0, w * .12, h); g.fillRect(w * .78, 0, w * .12, h); g.lineWidth = 3; g.strokeStyle = PAL.ink; g.strokeRect(0, 0, w, h * .18); },
    { pos: [.72, .21, -1.0], px: 300, order: 22 });
  cupS = card(G, .42, .32, (g, w, h, k = 1) => kupaPaint(g, w, h, k), { pos: [.72, .55, -.99], px: 500, order: 23 });
  haloS = card(G, 1.6, 1.6, (g, w, h) => glowTex(g, w, h, HERO, .2), { pos: [.72, .6, -1.02], add: true, order: 24 });
  halo = card(G, 1.0, 1.0, (g, w, h) => glowTex(g, w, h, HERO, .2), { pos: [0, 1, -1.2], add: true, order: 18 });
  rooster = card(G, .36, .36, (g, w, h) => horoz(g, w * .5, h * .5, w * .38), { pos: [.55, .18, -.55], px: 500, order: 30 });
}

const cupProp = glow => { const f = (g, x, y) => kupa(g, x, y - .2, .42, glow); f.key = 'cup' + glow.toFixed(2); return f; };

export function frame(tl, ctx, G, info) {
  const t = info.t, v = info.v, k = clamp01(tl / info.dur);
  const breathe = 1 + .05 * Math.sin(t * 4.7);
  shown([S], v !== 'bos'); shown([K], v === 'kriton' || v === 'son'); shown([rooster], v === 'son');
  shown([stool, cupS, haloS], v === 'genis' || v === 'bos' || v === 'kriton' || v === 'son');
  halo.visible = v === 'kase' || v === 'icme';
  let look = { ...NIGHT };
  const Sl = lit(1, HERO, .75, .3), Kl = lit(1, HERO, .7);
  if (v === 'kase') {
    move(ctx, info, tl, { pos: [.2, 1.12, 2.3], look: [0, .95, -1.3], fov: 46 }, { pos: [.05, 1.08, 1.75], look: [0, .98, -1.3], fov: 44 });
    const g = lerp(.5, 1, smoother(ramp(tl, 0, .8))) * breathe;
    S.setPose({ sit: true, handR: [.42, -2.15], handL: [-.25, -2.0], holdR: cupProp(Math.min(1, g)), look: [.25, .35], smile: lerp(0, .55, smoother(ramp(tl, 1.0, 2.6))), blink: blink(t, 3), light: Sl, bob: .015 * Math.sin(t * 1.3) });
    halo.position.set(...handAt(SP, H, [.42, -2.2 + .25])); halo.position.z -= .08; halo.material.opacity = .35 * g;
    look.focus = ctx.cam.position.distanceTo(S.position);
  } else if (v === 'icme') {
    move(ctx, info, tl, { pos: [.25, 1.1, 2.0], look: [0, 1.0, -1.3], fov: 44 }, { pos: [.1, 1.12, 1.7], look: [0, 1.06, -1.3], fov: 42 });
    const up = smoother(ramp(tl, .3, 1.6)), hy = lerp(-2.15, -3.55, up), hx = lerp(.42, .18, up);
    const g = lerp(1, .25, smoother(ramp(tl, 1.4, 3.6))) * breathe;
    S.setPose({ sit: true, handR: [hx, hy], handL: [-.25, -2.0], holdR: cupProp(g), look: [.1, lerp(.35, -.1, up)], blink: up > .9 ? 1 : blink(t, 3), smile: .25, light: lit(1, HERO, .45 + .3 * g, .3), tilt: -.08 * up });
    halo.position.set(...handAt(SP, H, [hx, hy + .25])); halo.position.z -= .08; halo.material.opacity = .35 * g;
    look.focus = ctx.cam.position.distanceTo(S.position); look.bloom = .7 + .2 * g;
  } else {
    if (v === 'genis') move(ctx, info, tl, { pos: [-.45, 1.5, 4.3], look: [0, 1.05, -1.4], fov: 50 }, { pos: [-.2, 1.4, 3.8], look: [.1, 1.0, -1.4], fov: 50 });
    if (v === 'kriton') move(ctx, info, tl, { pos: [-.15, 1.3, 3.7], look: [-.2, 1.0, -1.2], fov: 48 }, { pos: [.05, 1.26, 3.25], look: [-.15, 1.0, -1.2], fov: 48 });
    if (v === 'son') move(ctx, info, tl, { pos: [.35, 1.35, 3.9], look: [0, .9, -1.2], fov: 50 }, { pos: [.25, 1.3, 3.5], look: [0, .85, -1.2], fov: 50 });
    if (v === 'bos') move(ctx, info, tl, { pos: [.5, 2.0, 3.0], look: [.6, .5, -1.0], fov: 46 }, { pos: [.6, 1.2, 2.2], look: [.7, .55, -1.0], fov: 44 });
    const gk = v === 'son' ? lerp(.7, .3, k) : v === 'bos' ? lerp(.55, .2, smoother(k)) : 1;
    const g = gk * breathe;
    cupS.userData.paint.redraw(Math.min(1, g)); haloS.material.opacity = .8 * g; cupS.material.color.setScalar(.9 + .35 * g);
    if (v === 'kriton') {
      const no = Math.sin(Math.max(0, tl - 3.0) * 6) * smoother(ramp(tl, 3.0, 3.3)) * (1 - smoother(ramp(tl, 4.6, 5.2)));
      K.setPose({ handL: [-.2, -2.9], handR: [.95, -2.6], holdR: (gg, x, y) => kese(gg, x + .2, y + .15, .62), mouth: talk(t, info.t0 + .3, info.t0 + 2.6, 2), brow: .5, look: [.4, 0], blink: blink(t, 6), light: Kl, lean: .05 });
      S.setPose({ sit: true, look: [-.4, .05], tilt: no * .12, mouth: talk(t, info.t0 + 3.6, info.t0 + 5.4, 4), smile: .3, blink: blink(t, 3), light: lit(-1, HERO, .8) });
    } else if (v === 'son') {
      K.setPose({ handL: [-.5, -2.4], handR: [.3, -2.6], tilt: .25, look: [.2, .5], blink: 1, brow: .6, light: Kl });
      S.setPose({ sit: true, look: [0, .3], blink: lerp(.3, 1, smoother(ramp(tl, 0, 1.2))), smile: .35, mouth: talk(t, info.t0 + .1, info.t0 + 2.2, 7) * .6, light: lit(1, HERO, .5), tilt: lerp(0, .18, smoother(k)) });
    } else {
      S.setPose({ sit: true, look: [.45, .3], smile: .25, blink: blink(t, 3), light: Sl, bob: .015 * Math.sin(t * 1.3) });
    }
    look.focus = ctx.cam.position.distanceTo(v === 'bos' ? cupS.position : S.position);
    if (v === 'son') look.fade = smoother(ramp(tl, info.dur - .5, info.dur)) * .2;
  }
  return look;
}

export function overlay(g, tl, ctx, info) {
  if (info.v === 'kase') hangTag(g, 'ATİNA · MÖ 399', 760, 330, { w: 440, h: 130, ax: 800, ay: -10, rot: .06 });
  if (info.v === 'kriton') nameLabel(g, 'Kriton', 'ESKİ DOSTU', 90, 1430, tl - .3, { side: 'left' });
  if (info.v === 'son' && tl > .9) hangTag(g, "ASKLEPİOS'A BİR HOROZ", 560, 360, { w: 760, h: 140, ax: 560, ay: -10, rot: -.04, size: 54 });
}
