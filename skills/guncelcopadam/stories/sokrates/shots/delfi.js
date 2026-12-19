// delfi.js : Delphi. Khairephon kneels before the seated Pythia on her tripod; smoke rises, lit gold from below. Dusk outside.
import { card, lerp, smoother, clamp01, ramp, rng, PAL, glowTex, KADRO, HERO, pool, stoneTex, skyTex, column, tripod, move, DUSK, lit } from './_ortak.js';
import { kuklaCard, talk, blink } from '/engine/src/kukla.js';
import { hangTag } from '/engine/src/kit.js';

export const CUES = info => [{ t: .2, k: 'ruzgar', dur: 4 }, { t: info.dur - 1.0, k: 'parilti' }];
const H = 1.75; let P, K, tri, smoke, halo;
const place = (m, x, z) => m.position.set(x, H / 2 - .35 * H / 7.2, z);

export async function setup(ctx, G) {
  card(G, 16, 9, (g, w, h) => skyTex(g, w, h, { top: '#2a2440', bottom: '#d88a5a', clouds: 4, seed: 11 }), { pos: [0, 4, -12], px: 30, order: 0 });
  card(G, 14, 4, (g, w, h) => { g.fillStyle = '#3a2a30'; g.beginPath(); g.moveTo(0, h); for (let x = 0; x <= w; x += w / 24) g.lineTo(x, h * (.2 + .25 * Math.abs(Math.sin(x / w * 5)))); g.lineTo(w, h); g.fill(); }, { pos: [0, 1.6, -10], px: 40, order: 1 });
  // the inner room: dark stone, two columns framing the view
  card(G, 6, 5, (g, w, h) => { stoneTex(g, w, h, { seed: 31, base: '#2e2420', rows: 9, cols: 6 }); g.fillStyle = 'rgba(0,0,0,0)'; g.clearRect(w * .3, h * .1, w * .4, h * .9);
    column(g, w * .3, h * .1, h, w * .07, { col: '#8a7a6a' }); column(g, w * .7, h * .1, h, w * .07, { col: '#8a7a6a' }); pool(g, w, h, w * .5, h * .8, w * .4, .35, HERO); }, { pos: [0, 2.3, -3.2], px: 110, order: 2 });
  card(G, 8, 6, (g, w, h) => { stoneTex(g, w, h, { seed: 32, base: '#3a2e28', rows: 8, cols: 6 }); pool(g, w, h, w * .5, h * .45, w * .3, .5, HERO); }, { pos: [0, 0, -1.5], rot: [-Math.PI / 2, 0, 0], px: 70, order: 3 });
  halo = card(G, 2.6, 2.6, (g, w, h) => glowTex(g, w, h, HERO, .2), { pos: [.45, .9, -1.9], px: 120, order: 15, add: true, opacity: .6 });
  tri = card(G, .7, .9, (g, w, h) => tripod(g, w / 2, h * .95, h * .9, 0), { pos: [.45, .45, -1.75], px: 300, order: 19 });
  smoke = card(G, 1.4, 2.4, (g, w, h) => { const R = rng(7); for (let i = 0; i < 30; i++) { const y = h * (1 - i / 30), x = w * (.5 + .25 * Math.sin(i * .6) * (i / 30)), r = w * (.06 + .1 * i / 30);
    const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(255,214,150,${.18 * (1 - i / 34)})`); gr.addColorStop(1, 'rgba(255,214,150,0)'); g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r); } },
    { pos: [.45, 1.9, -1.8], px: 160, order: 28, add: true });
  P = kuklaCard(G, KADRO.pythia, { h: H, order: 20 }); place(P, .45, -2.0); P.position.y += .25;
  K = kuklaCard(G, KADRO.khairephon, { h: H, order: 22, wide: 1.2 }); place(K, -.55, -1.2);
}

export function frame(tl, ctx, G, info) {
  const t = info.t, sw = Math.sin(t * 1.1), D = info.dur, yok = smoother(ramp(tl, D - 1.0, D - .5));
  move(ctx, info, tl, { pos: [-.3, 1.9, 3.6], look: [0, 1.15, -1.8], fov: 52 }, { pos: [-.15, 1.4, 2.5], look: [.1, 1.1, -1.8], fov: 50 });
  smoke.position.x = .45 + .05 * sw; smoke.scale.set(1 + .05 * sw, 1 + .04 * Math.sin(t * .7), 1);
  halo.material.opacity = .5 + .15 * yok + .05 * Math.sin(t * 3);
  P.setPose({ sit: true, look: [-.35, .1], mouth: talk(t, info.t0 + D - 1.0, info.t0 + D - .3, 4), handL: [-.6, -2.3], handR: [.6, -2.3], light: lit(0, HERO, .8, .45), blink: tl > D - 1.0 ? 0 : 1 });
  K.setPose({ sit: true, look: [.4, .1], brow: lerp(.6, 1, yok), wide: yok > .5, mouth: talk(t, info.t0 + 1.0, info.t0 + 3.2, 2), handR: [1.1, -3.0], handL: [-.4, -2.0], light: lit(1, HERO, .7, .35), blink: blink(t, 5), lean: .08 });
  return { ...DUSK, bloom: .85, bloomAt: .92, focus: ctx.cam.position.distanceTo(K.position), range: 2 };
}

export function overlay(g, tl, ctx, info) {
  if (tl > .4) hangTag(g, 'DELFİ', 540, 300, { w: 360, h: 140, ax: 540, ay: -10, rot: -.04 });
  if (tl > 1.0) hangTag(g, 'Sokrates\'ten bilgesi var mı?', 540, 500, { w: 820, h: 120, ax: 540, ay: 370, rot: .03, size: 48 });
}
