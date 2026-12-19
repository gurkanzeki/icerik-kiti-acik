// atolye.js : the family. Father Sophroniskos at a marble block (stonemason), mother Phainarete beside him; young Sokrates between.
// Warm afternoon light from a doorway on the right, dust in the beam.
import { card, lerp, smoother, clamp01, ramp, rng, mix, PAL, KADRO, SUN, pool, shadow, stoneTex, plasterTex, move, DAY, lit } from './_ortak.js';
import { kuklaCard, talk, blink } from '/engine/src/kukla.js';
import { nameLabel } from '/engine/src/kit.js';

export const CUES = [{ t: .4, k: 'tik' }, { t: 1.1, k: 'tik' }, { t: 1.8, k: 'tik' }, { t: 2.5, k: 'tik' }];
const H = 1.75, A = {}; let dust;
const place = (m, x, z, h = H) => m.position.set(x, h / 2 - .35 * h / 7.2, z);

export async function setup(ctx, G) {
  card(G, 7, 4, (g, w, h) => { plasterTex(g, w, h, { seed: 8, base: '#b89a72' }); pool(g, w, h, w * .72, h * .45, w * .45, .38, SUN);
    g.fillStyle = '#ffe9c0'; g.fillRect(w * .82, h * .15, w * .13, h * .85); g.strokeStyle = PAL.ink; g.lineWidth = 6; g.strokeRect(w * .82, h * .15, w * .13, h * .85);
    for (let i = 0; i < 5; i++) { g.fillStyle = '#7a6a58'; g.fillRect(w * (.08 + i * .07), h * .3, w * .012, h * .1); } // tools on the wall
    g.strokeStyle = '#4a3a2a'; g.lineWidth = 8; g.beginPath(); g.moveTo(w * .05, h * .3); g.lineTo(w * .45, h * .3); g.stroke();
  }, { pos: [0, 2, -2.6], px: 130, order: 2 });
  card(G, 8, 5, (g, w, h) => { stoneTex(g, w, h, { seed: 12, base: '#8a735a', rows: 8, cols: 8 }); pool(g, w, h, w * .7, h * .5, w * .4, .3, SUN); },
    { pos: [0, 0, -1], rot: [-Math.PI / 2, 0, 0], px: 80, order: 3 });
  // the marble block with a half-carved head
  card(G, .9, .9, (g, w, h) => { g.fillStyle = '#e8e2d6'; g.fillRect(w * .1, h * .35, w * .8, h * .65); g.beginPath(); g.ellipse(w * .5, h * .3, w * .2, h * .22, 0, 0, 7); g.fill();
    g.fillStyle = 'rgba(120,110,95,.35)'; g.fillRect(w * .62, h * .35, w * .28, h * .65); g.beginPath(); g.ellipse(w * .58, h * .3, w * .1, h * .2, 0, 0, 7); g.fill();
    g.strokeStyle = PAL.ink; g.lineWidth = 5; g.strokeRect(w * .1, h * .35, w * .8, h * .65); g.beginPath(); g.ellipse(w * .5, h * .3, w * .2, h * .22, 0, 0, 7); g.stroke();
    g.fillStyle = 'rgba(255,240,210,.5)'; g.fillRect(w * .12, h * .37, w * .2, h * .6); }, { pos: [-.95, .45, -1.25], px: 300, order: 18 });
  dust = card(G, 2.4, 2.4, (g, w, h) => { const R = rng(4); for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(255,236,190,${.25 + R() * .5})`; g.beginPath(); g.arc(R() * w, R() * h, 1.5 + R() * 3, 0, 7); g.fill(); } }, { pos: [.9, 1.2, -1.0], px: 200, order: 30, add: true, opacity: .7 });
  A.B = kuklaCard(G, KADRO.baba, { h: H, order: 20, wide: 1.3 });
  A.M = kuklaCard(G, KADRO.anne, { h: H, order: 20, wide: 1.2 });
  A.K = kuklaCard(G, { ...KADRO.sokrates, hair: { style: 'curly', col: '#5a3a22' }, beard: null, coat: '#c8b898', bodyW: 1.0 }, { h: 1.2, order: 21 });
  place(A.B, -.55, -1.35); place(A.M, .75, -1.45); place(A.K, .15, -1.1, 1.2);
}

export function frame(tl, ctx, G, info) {
  const t = info.t, hit = Math.abs(Math.sin(tl * Math.PI / .7));
  move(ctx, info, tl, { pos: [-.1, 1.25, 2.6], look: [0, .95, -1.3], fov: 50 }, { pos: [.08, 1.2, 2.15], look: [.05, .95, -1.3], fov: 50 });
  A.B.setPose({ handR: [-1.0 + .1 * hit, -2.6 - .5 * hit], handL: [-1.05, -2.3], look: [-.5, .2], brow: -.2, light: lit(1, SUN, .6, .25), blink: blink(t, 4) });
  A.M.setPose({ handL: [-.8, -2.4], handR: [.6, -2.2], look: [-.45, 0], smile: .45, light: lit(1, SUN, .7, .25), blink: blink(t, 7) });
  A.K.setPose({ look: [lerp(-.4, .4, smoother(ramp(tl, 1.2, 2.2))), -.1], brow: .5, light: lit(1, SUN, .6, .25), blink: blink(t, 2), handR: [.95, -3.2] });
  dust.position.y = 1.2 + .05 * Math.sin(tl * .7); dust.rotation.z = tl * .02;
  return { ...DAY, bg: '#2a1c12', bloomAt: 1.0, bloom: .5, vignette: .5, focus: ctx.cam.position.distanceTo(A.K.position), range: 2.2 };
}

export function overlay(g, tl, ctx, info) {
  nameLabel(g, 'Sophroniskos', 'BABA · TAŞ USTASI', 70, 1360, tl - .6, { side: 'left' });
  nameLabel(g, 'Phainarete', 'ANNE · EBE', 470, 1510, tl - 1.6, { side: 'right' });
}
