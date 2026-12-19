// mahkeme.js : the people's court (open air, daylight turning to dusk). 500 jurors on stepped benches, a speaker's platform (bema),
// a water clock, two voting urns. Variants: genis · suclayan · oy · ceza · kefil · olum
import { card, lerp, smoother, clamp01, ramp, rng, mix, PAL, glowTex, KADRO, yunan, SUN, HERO, pool, stoneTex, skyTex, column, cakil, amfora, sikke,
  move, DAY, DUSK, lit } from './_ortak.js';
import { kuklaCard, drawKukla, talk, blink } from '/engine/src/kukla.js';
import { hangTag, nameLabel, FONTS } from '/engine/src/kit.js';

export const CUES = info => ({
  genis: [{ t: 0, k: 'kalabalik', dur: 5, g: .9 }],
  suclayan: [{ t: .6, k: 'muhur' }, { t: 1.8, k: 'muhur' }, { t: 3.0, k: 'muhur' }],
  oy: [...Array(10)].map((_, i) => ({ t: .6 + i * .32, k: 'tik' })).concat([{ t: 6.0, k: 'muhur' }]),
  ceza: [{ t: 2.4, k: 'kalabalik', dur: 1.6, g: 1.1 }],
  kefil: [...Array(8)].map((_, i) => ({ t: 1.0 + i * .28, k: 'tik' })),
  olum: [{ t: .2, k: 'muhur' }, { t: .4, k: 'sonme' }],
}[info.v] || []);

const H = 1.75, A = {}; let jury, urnA, urnB, pebA, pebB, clock, water;
const place = (m, x, z) => m.position.set(x, H / 2 - .35 * H / 7.2, z);

export async function setup(ctx, G) {
  card(G, 20, 10, (g, w, h) => skyTex(g, w, h, { top: '#86aed4', bottom: '#f2dcb4', clouds: 5, seed: 17 }), { pos: [0, 5, -14], px: 30, order: 0 });
  // stepped jury benches, painted once with ~120 tiny jurors (drawKukla straight into the canvas)
  jury = card(G, 9, 3.6, (g, w, h, dark = 0) => {
    const R = rng(77), rows = 5;
    for (let r = 0; r < rows; r++) {
      const y = h * (.22 + r * .17), shade = mix('#cdb894', '#a89070', r / rows);
      g.fillStyle = shade; g.fillRect(0, y + h * .1, w, h * .07); g.strokeStyle = 'rgba(60,40,20,.5)'; g.lineWidth = 3; g.strokeRect(0, y + h * .1, w, h * .07);
      const n = 22 + r * 2, Rr = h * .028 * (1 + r * .12);
      for (let i = 0; i < n; i++) { const x = w * (i + .5 + (R() - .5) * .3) / n;
        drawKukla(g, yunan(r * 40 + i + 5), { look: [(.5 - i / n) * .8, .1], light: { side: 1, col: SUN, k: .4, wash: .2 }, handR: dark && R() < .6 ? [.9, -4.6] : undefined, noLegs: true }, x, y + h * .12, Rr); }
    }
  }, { pos: [0, 1.6, -5.2], px: 150, order: 6 });
  card(G, 12, 9, (g, w, h) => { stoneTex(g, w, h, { seed: 51, base: '#c4b090', rows: 10, cols: 10, joint: 'rgba(90,70,45,.35)' }); pool(g, w, h, w * .5, h * .6, w * .4, .15, SUN); },
    { pos: [0, 0, -2.5], rot: [-Math.PI / 2, 0, 0], px: 50, order: 3 });
  // side colonnade
  card(G, 3, 4, (g, w, h) => { for (let i = 0; i < 3; i++) column(g, w * (.2 + i * .3), h * .05, h, w * .1, { col: '#e6dac2' }); g.fillStyle = '#e6d8bc'; g.fillRect(0, 0, w, h * .07); g.strokeStyle = PAL.ink; g.lineWidth = 4; g.strokeRect(0, 0, w, h * .07); },
    { pos: [-3.6, 2, -3.5], px: 90, order: 5 });
  // bema (speaker's platform)
  card(G, 1.3, .3, (g, w, h) => { g.fillStyle = '#d8c8a8'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(0,0,0,.2)'; g.fillRect(0, h * .7, w, h * .3); g.strokeStyle = PAL.ink; g.lineWidth = 4; g.strokeRect(0, 0, w, h); },
    { pos: [.3, .15, -1.55], px: 200, order: 19 });
  // water clock: two jars, a stream
  clock = card(G, .5, 1.0, (g, w, h, k = 0) => { amfora(g, w * .45, h * .32, h * .22, '#b06a3a'); amfora(g, w * .55, h * .85, h * .18, '#8a4a2a');
    g.strokeStyle = 'rgba(120,180,230,.9)'; g.lineWidth = 5; g.beginPath(); g.moveTo(w * .47, h * .5); g.lineTo(w * .5, h * .7); g.stroke(); }, { pos: [1.35, .5, -1.6], px: 300, order: 19 });
  // voting urns and pebbles
  urnA = card(G, .6, .6, (g, w, h) => { amfora(g, w * .5, h * .6, h * .4, '#3a3430'); g.fillStyle = '#f2e6cc'; g.font = `700 ${h * .12}px ${FONTS.ui}`; g.textAlign = 'center'; g.fillText('SUÇLU', w * .5, h * .97); },
    { pos: [-.45, .3, -.9], px: 400, order: 24 });
  urnB = card(G, .6, .6, (g, w, h) => { amfora(g, w * .5, h * .6, h * .4, '#b8a888'); g.fillStyle = '#2a1a10'; g.font = `700 ${h * .12}px ${FONTS.ui}`; g.textAlign = 'center'; g.fillText('SUÇSUZ', w * .5, h * .97); },
    { pos: [.45, .3, -.9], px: 400, order: 24 });
  pebA = card(G, .5, .3, (g, w, h, n = 0) => cakil(g, w * .5, h * .9, w * .05, n, '#2e2a26', 3), { pos: [-.45, .55, -.85], px: 400, order: 25 });
  pebB = card(G, .5, .3, (g, w, h, n = 0) => cakil(g, w * .5, h * .9, w * .05, n, '#e8dcc4', 4), { pos: [.45, .55, -.85], px: 400, order: 25 });
  for (const [k, spec] of [['S', KADRO.sokrates], ['M', KADRO.meletos], ['A', KADRO.anytos], ['L', KADRO.lykon], ['P', KADRO.platon], ['K', KADRO.kriton]])
    A[k] = kuklaCard(G, spec, { h: H, order: 20, wide: 1.25 });
}

const CAM = {
  genis: [{ pos: [0, 3.2, 5.2], look: [0, 1.5, -3.5], fov: 54 }, { pos: [.1, 2.4, 3.9], look: [.1, 1.3, -3], fov: 52 }],
  suclayan: [{ pos: [-.7, 1.35, 2.4], look: [-.7, 1.05, -1.6], fov: 50 }, { pos: [-.55, 1.3, 2.0], look: [-.6, 1.05, -1.6], fov: 50 }],
  oy: [{ pos: [0, 1.4, 1.9], look: [0, .6, -.9], fov: 52 }, { pos: [0, 1.25, 1.45], look: [0, .6, -.9], fov: 50 }],
  ceza: [{ pos: [.35, 1.55, 2.4], look: [.3, 1.2, -1.6], fov: 50 }, { pos: [.3, 1.48, 1.95], look: [.3, 1.22, -1.6], fov: 50 }],
  kefil: [{ pos: [-.1, 1.35, 2.7], look: [0, 1.05, -1.6], fov: 50 }, { pos: [.05, 1.3, 2.25], look: [0, 1.05, -1.6], fov: 50 }],
  olum: [{ pos: [.3, 1.7, 2.2], look: [.3, 1.25, -1.6], fov: 48 }, { pos: [.3, 1.6, 1.6], look: [.3, 1.28, -1.6], fov: 46 }],
};

export function frame(tl, ctx, G, info) {
  const t = info.t, v = info.v, t0 = info.t0;
  move(ctx, info, tl, ...CAM[v]);
  const vis = { S: v !== 'oy', M: v === 'suclayan' || v === 'genis', A: v === 'suclayan' || v === 'genis', L: v === 'suclayan' || v === 'genis', P: v === 'kefil', K: v === 'kefil' };
  for (const k in A) A[k].visible = !!vis[k];
  for (const o of [urnA, urnB, pebA, pebB]) o.visible = v === 'oy';
  place(A.S, .3, -1.55); A.S.position.y += .3;
  place(A.M, -1.05, -1.7); place(A.A, -.55, -2.0); place(A.L, -1.5, -2.1);
  place(A.P, -.65, -1.2); place(A.K, -1.25, -1.5);
  const dark = v === 'olum' ? smoother(ramp(tl, .1, 1.2)) : 0;
  if (jury.userData.dark !== (dark > .5)) { jury.userData.dark = dark > .5; jury.userData.paint.redraw(dark > .5 ? 1 : 0); }
  clock.visible = v !== 'oy';
  const Sl = lit(1, v === 'olum' ? '255,150,110' : SUN, .6, .25);
  let look = v === 'olum' ? { ...DUSK } : { ...DAY };
  if (v === 'genis') {
    A.S.setPose({ look: [0, 0], light: Sl, blink: blink(t, 3) });
    for (const k of ['M', 'A', 'L']) A[k].setPose({ look: [.4, 0], brow: -.5, light: lit(1, SUN, .5, .2), handR: k === 'M' ? [1.2, -3.4] : undefined });
    look.coc = 3; look.range = 6;
  }
  if (v === 'suclayan') {
    const on = i => smoother(ramp(tl, .6 + i * 1.2, 1.0 + i * 1.2));
    A.M.setPose({ handR: [lerp(.9, 1.4, on(0)), lerp(-1.2, -3.8, on(0))], look: [.45, 0], brow: -.7, mouth: talk(t, t0 + .5, t0 + 4.5, 3), light: lit(1, SUN, .5, .2), blink: blink(t, 2) });
    A.A.setPose({ handR: [lerp(.9, 1.3, on(1)), lerp(-1.2, -3.6, on(1))], look: [.4, 0], brow: -.8, light: lit(1, SUN, .5, .2), blink: blink(t, 4) });
    A.L.setPose({ handR: [lerp(.9, 1.3, on(2)), lerp(-1.2, -3.6, on(2))], look: [.4, 0], brow: -.6, light: lit(1, SUN, .5, .2), blink: blink(t, 6) });
    A.S.setPose({ look: [-.4, 0], smile: .2, brow: .3, light: Sl, blink: blink(t, 3) });
  }
  if (v === 'oy') {
    const n = Math.floor(clamp01((tl - .5) / 5) * 28);
    pebA.userData.paint.redraw(n); pebB.userData.paint.redraw(Math.floor(n * 220 / 280));
    look.focus = ctx.cam.position.distanceTo(urnA.position); look.coc = 7; look.range = 1.4;
    return look;
  }
  if (v === 'ceza') {
    A.S.setPose({ mouth: talk(t, t0 + .3, t0 + 3.6, 1), smile: .55, handR: [1.1, -3.3], handL: [-.95, -2.0], look: [.1, 0], brow: .2, light: Sl, blink: blink(t, 3) });
  }
  if (v === 'kefil') {
    A.S.setPose({ look: [-.4, 0], smile: .3, light: Sl, blink: blink(t, 3) });
    A.P.setPose({ handR: [1.15, -3.6], look: [.4, 0], brow: .4, mouth: talk(t, t0 + .8, t0 + 3.2, 7), light: lit(1, SUN, .55, .2), blink: blink(t, 5) });
    A.K.setPose({ handR: [1.1, -3.4], look: [.4, 0], brow: .3, light: lit(1, SUN, .5, .2), blink: blink(t, 6) });
  }
  if (v === 'olum') {
    A.S.setPose({ look: [0, .1], smile: lerp(.1, .3, dark), eyes: undefined, light: Sl, blink: blink(t, 3) });
    look.gain = [1.05, .92, .88]; look.vignette = .65;
  }
  look.focus = ctx.cam.position.distanceTo((v === 'suclayan' ? A.M : v === 'kefil' ? A.P : A.S).position);
  return look;
}

export function overlay(g, tl, ctx, info) {
  const v = info.v;
  if (v === 'genis' && tl > .5) hangTag(g, 'HALK MAHKEMESİ · ~500 JÜRİ', 540, 300, { w: 860, h: 130, ax: 540, ay: -10, rot: -.03, size: 52 });
  if (v === 'suclayan') {
    const tags = [['MELETOS', 210, 360, -.06], ['ANYTOS', 540, 290, .02], ['LYKON', 860, 380, .06]];
    tags.forEach(([s, x, y, r], i) => { if (tl > .6 + i * 1.2) hangTag(g, s, x, y, { w: 330, h: 110, ax: x, ay: -10, rot: r, size: 46 }); });
    if (tl > 4.0) hangTag(g, 'DİNSİZLİK · GENÇLERİ BOZMAK', 540, 560, { w: 900, h: 120, ax: 540, ay: 400, rot: -.02, size: 46, col: '#d8b070' });
  }
  if (v === 'oy') {
    const n = Math.floor(clamp01((tl - .5) / 5) * 280), m = Math.floor(n * 220 / 280);
    hangTag(g, `SUÇLU ${n}`, 270, 330, { w: 420, h: 130, ax: 270, ay: -10, rot: -.05 });
    hangTag(g, `SUÇSUZ ${m}`, 810, 330, { w: 420, h: 130, ax: 810, ay: -10, rot: .05 });
    if (tl > 5.8) hangTag(g, '30 OY DAHA → BERAAT', 540, 560, { w: 760, h: 130, ax: 540, ay: 395, rot: -.03, size: 52, col: '#d8b070' });
  }
  if (v === 'ceza' && tl > .8) hangTag(g, 'TEKLİFİ: ÖMÜR BOYU BEDAVA YEMEK', 540, 330, { w: 940, h: 120, ax: 540, ay: -10, rot: -.03, size: 46 });
  if (v === 'kefil') {
    const n = tl < 1 ? 1 : Math.min(30, 1 + Math.floor((tl - 1) / 2.2 * 29));
    hangTag(g, `CEZA: ${n} MİNA`, 540, 330, { w: 560, h: 140, ax: 540, ay: -10, rot: -.04 });
    nameLabel(g, 'Platon', 'KEFİL', 90, 1440, tl - 1.0, { side: 'left' });
  }
  if (v === 'olum' && tl > .2) hangTag(g, 'KARAR: ÖLÜM', 540, 360, { w: 620, h: 160, ax: 540, ay: -10, rot: -.04, col: '#b0302a', ink: '#f2e6cc' });
}
