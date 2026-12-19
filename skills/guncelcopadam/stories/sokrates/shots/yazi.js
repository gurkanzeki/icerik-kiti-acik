// yazi.js : Platon writes by an oil lamp (night). The papyrus fills with lines as the narration says "Platon yazdı".
import { card, lerp, smoother, clamp01, ramp, rng, PAL, glowTex, KADRO, HERO, pool, plasterTex, papirus, kandil, move, NIGHT, lit } from './_ortak.js';
import { kuklaCard, blink } from '/engine/src/kukla.js';
import { nameLabel } from '/engine/src/kit.js';

export const CUES = [{ t: .6, k: 'kalem', dur: 3.5 }];
const H = 1.75; let P, pap, lamp, halo;

export async function setup(ctx, G) {
  card(G, 6, 4, (g, w, h) => { plasterTex(g, w, h, { seed: 41, base: '#2e241c' }); pool(g, w, h, w * .55, h * .62, w * .35, .5, HERO);
    for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { g.fillStyle = '#4a3a28'; g.beginPath(); g.arc(w * (.1 + i * .06), h * (.3 + j * .12), w * .02, 0, 7); g.fill(); g.strokeStyle = '#1b1411'; g.lineWidth = 3; g.stroke(); } },
    { pos: [0, 1.8, -2.4], px: 140, order: 2 });
  card(G, 1.6, .7, (g, w, h) => { g.fillStyle = '#5a3c24'; g.fillRect(0, 0, w, h); pool(g, w, h, w * .6, h * .5, w * .5, .45, HERO); }, { pos: [.1, .62, -1.0], rot: [-Math.PI / 2, 0, 0], px: 200, order: 22 });
  card(G, 1.6, .62, (g, w, h) => { g.fillStyle = '#3a2616'; g.fillRect(0, 0, w, h); g.strokeStyle = PAL.ink; g.lineWidth = 4; g.strokeRect(0, 0, w, h); }, { pos: [.1, .31, -.65], px: 200, order: 23 });
  card(G, 6, 4, (g, w, h) => { g.fillStyle = '#241a12'; g.fillRect(0, 0, w, h); pool(g, w, h, w * .55, h * .3, w * .3, .3, HERO); }, { pos: [0, 0, -.5], rot: [-Math.PI / 2, 0, 0], px: 60, order: 1 });
  pap = card(G, .7, .4, (g, w, h, k = 0) => papirus(g, 0, 0, w, h, k, 5), { pos: [.15, .64, -.95], rot: [-Math.PI / 2.6, 0, 0], px: 500, order: 24 });
  halo = card(G, 1.8, 1.8, (g, w, h) => glowTex(g, w, h, HERO, .18), { pos: [.75, .9, -1.0], px: 120, order: 25, add: true, opacity: .7 });
  lamp = card(G, .3, .3, (g, w, h, t = 0) => kandil(g, w / 2, h * .7, h * .5, t), { pos: [.75, .72, -.95], px: 400, order: 26 });
  P = kuklaCard(G, KADRO.platon, { h: H, order: 20, wide: 1.2 }); P.position.set(-.25, H / 2 - .35 * H / 7.2, -1.35);
}

export function frame(tl, ctx, G, info) {
  const t = info.t, k = clamp01((tl - .5) / 4.5), wr = Math.sin(tl * 9);
  move(ctx, info, tl, { pos: [-.2, 1.45, 2.3], look: [.05, .85, -1.0], fov: 48 }, { pos: [0, 1.3, 1.6], look: [.1, .8, -1.0], fov: 46 });
  pap.userData.paint.redraw(Math.round(k * 40) / 40);
  lamp.userData.paint.redraw(Math.round(tl * 8) / 8);
  halo.material.opacity = .62 + .08 * Math.sin(t * 7) * Math.sin(t * 3.1);
  P.setPose({ sit: true, look: [.35, .6], brow: .2, handR: [1.0 + .1 * wr, -2.55], handL: [.4, -2.4], light: lit(1, HERO, .85, .5), blink: blink(t, 4), lean: .1 });
  return { ...NIGHT, focus: ctx.cam.position.distanceTo(pap.position), range: 1.4, coc: 7 };
}

export function overlay(g, tl, ctx, info) {
  nameLabel(g, 'Platon', 'ÖĞRENCİSİ · YAZAN', 90, 1440, tl - .8, { side: 'left' });
}
