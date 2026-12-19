// agora.js : the Athenian market by day. One set, many shots: the camera moves to a corner, the cast changes per variant.
// Daylight (style book "gündüz"): painted sky, soft warm sun from the right, short shadows, bloomAt >= 1.1.
//   soru · para · pazar · sofist · kese · skec · skec2 · yalinayak · soru2 · sorgu · sorgu2
// World: ground y 0, sophist's table at x -.75 z -1.5 (top y .5), stalls at z -3..-3.4, crowd z -4..-5, stoa z -6.5.
import { card, lerp, smoother, clamp01, ramp, rng, mix, PAL, glowTex, KADRO, yunan, SUN, HERO, pool, shadow, skyTex, stoneTex, plasterTex, column,
  sikke, yigin, kese, amfora, move, NIGHT, DAY, lit, shown, setCam, glide } from './_ortak.js';
import { kuklaCard, talk, blink } from '/engine/src/kukla.js';
import { hangTag, nameLabel } from '/engine/src/kit.js';

export const CUES = info => ({
  soru: [{ t: .2, k: 'adim' }], para: [{ t: .5, k: 'tik' }, { t: 1.3, k: 'el' }],
  pazar: [{ t: 0, k: 'kalabalik', dur: 3.2, g: .8 }], sofist: [{ t: .1, k: 'kalabalik', dur: 4, g: .5 }],
  kese: [0, 1, 2, 3, 4].map(i => ({ t: .35 + i * .38, k: 'tik' })).concat([{ t: 2.4, k: 'kagit' }]),
  skec: [{ t: .1, k: 'kalabalik', dur: 4.6, g: .35 }], skec2: [{ t: 1.4, k: 'tik' }],
  yalinayak: [0, 1, 2, 3, 4, 5, 6, 7].map(i => ({ t: .3 + i * .48, k: 'adim' })), soru2: [{ t: 2.6, k: 'tik' }],
  sorgu: [{ t: 1.6, k: 'kagit' }, { t: 2.3, k: 'kagit' }, { t: 3.0, k: 'kagit' }], sorgu2: [{ t: 1.2, k: 'kagit' }, { t: 3.6, k: 'kagit' }],
}[info.v] || []);

const H = 1.75, A = {}, crowd = [], stacks = [];
const place = (m, p) => m.position.set(p[0], (p[1] ?? 0) + H / 2 - .35 * H / 7.2, p[2]);
let tableGrp = [];

export async function setup(ctx, G) {
  // sky and the far city: low roofs, hills, cypress and olive trees (no temples: neutral silhouettes)
  card(G, 26, 12, (g, w, h) => skyTex(g, w, h, { top: '#7fa9d2', bottom: '#f6e6c4', clouds: 7, seed: 4, sun: [.78, .32] }), { pos: [0, 6, -18], px: 30, order: 0 });
  card(G, 22, 5, (g, w, h) => {
    const R = rng(9);
    g.fillStyle = '#b9a98a'; g.beginPath(); g.moveTo(0, h); for (let x = 0; x <= w; x += w / 30) g.lineTo(x, h * (.35 + .15 * Math.sin(x / w * 7) + .05 * R())); g.lineTo(w, h); g.fill();
    g.fillStyle = '#a89878'; g.beginPath(); g.moveTo(0, h); for (let x = 0; x <= w; x += w / 40) g.lineTo(x, h * (.55 + .1 * Math.sin(x / w * 11 + 1))); g.lineTo(w, h); g.fill();
    for (let i = 0; i < 26; i++) { const x = R() * w, bw = w * (.02 + R() * .03), bh = h * (.12 + R() * .12), y = h * (.72 + R() * .12);
      g.fillStyle = mix('#e8dcc2', '#c8b898', R()); g.fillRect(x, y - bh, bw, bh + h); g.fillStyle = '#a8583a'; g.beginPath(); g.moveTo(x - bw * .1, y - bh); g.lineTo(x + bw / 2, y - bh - bh * .35); g.lineTo(x + bw * 1.1, y - bh); g.fill();
      g.strokeStyle = 'rgba(40,25,15,.35)'; g.lineWidth = 2; g.strokeRect(x, y - bh, bw, bh + h); }
    for (let i = 0; i < 9; i++) { const x = R() * w, y = h * (.75 + R() * .1), s = h * (.18 + R() * .1); g.fillStyle = R() > .5 ? '#5a6a3a' : '#4a5a34';
      if (R() > .5) { g.beginPath(); g.ellipse(x, y - s, s * .18, s, 0, 0, 7); g.fill(); } else { g.beginPath(); g.ellipse(x, y - s * .5, s * .6, s * .4, 0, 0, 7); g.fill(); } }
  }, { pos: [0, 2.3, -12], px: 40, order: 1 });
  // the stoa: a long colonnade with a shaded hall behind
  card(G, 14, 4.4, (g, w, h) => {
    g.fillStyle = '#4a3a2c'; g.fillRect(0, h * .2, w, h * .8); pool(g, w, h, w * .7, h * .9, w * .4, .12, SUN);
    for (let i = 0; i < 12; i++) { g.fillStyle = 'rgba(30,20,12,.35)'; g.fillRect(w * (i / 12 + .04), h * .25, w * .03, h * .7); }
    g.fillStyle = '#e6d8bc'; g.fillRect(0, 0, w, h * .14); g.fillStyle = '#c8b494'; g.fillRect(0, h * .14, w, h * .07);
    g.strokeStyle = PAL.ink; g.lineWidth = 4; g.strokeRect(0, 0, w, h * .21);
    g.fillStyle = 'rgba(60,40,25,.35)'; for (let i = 0; i < 40; i++) g.fillRect(i * w / 40 + w * .008, h * .02, w * .01, h * .1);
    for (let i = 0; i <= 12; i++) column(g, w * (i + .5) / 13, h * .21, h * .97, w * .028, { col: '#eadfc8' });
    g.fillStyle = '#d8c8a8'; g.fillRect(0, h * .96, w, h * .04);
  }, { pos: [0, 2.2, -6.5], px: 70, order: 2 });
  // pavement
  card(G, 16, 12, (g, w, h) => { stoneTex(g, w, h, { seed: 21, base: '#cdbb98', rows: 14, cols: 12, joint: 'rgba(90,70,45,.35)', vary: .08 }); pool(g, w, h, w * .65, h * .5, w * .4, .12, SUN); },
    { pos: [0, 0, -3], rot: [-Math.PI / 2, 0, 0], px: 45, order: 3 });
  // market stalls (left and right): awning, counter, goods
  const stall = (x, z, seed, awn) => {
    card(G, 2.2, 2.2, (g, w, h) => {
      const R = rng(seed);
      g.fillStyle = '#5a3a24'; g.fillRect(w * .06, h * .2, w * .05, h * .8); g.fillRect(w * .89, h * .2, w * .05, h * .8);
      g.beginPath(); g.moveTo(0, h * .26); g.lineTo(w * .1, h * .08); g.lineTo(w * .9, h * .08); g.lineTo(w, h * .26); g.closePath();
      g.fillStyle = awn; g.fill(); g.lineWidth = 5; g.strokeStyle = PAL.ink; g.stroke();
      g.fillStyle = 'rgba(255,255,255,.35)'; for (let i = 0; i < 6; i++) { g.beginPath(); g.moveTo(w * (.1 + i * .16), h * .08); g.lineTo(w * (.18 + i * .16), h * .08); g.lineTo(w * (.16 + i * .17), h * .26); g.lineTo(w * (.04 + i * .17), h * .26); g.fill(); }
      g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(w * .1, h * .26, w * .8, h * .3);
      g.fillStyle = '#6a4a2c'; g.fillRect(w * .04, h * .6, w * .92, h * .4); g.strokeRect(w * .04, h * .6, w * .92, h * .4);
      for (let i = 0; i < 4; i++) amfora(g, w * (.18 + i * .2), h * .5, h * .11, ['#b05a2c', '#c87a40', '#8a4a2a', '#a8683a'][i]);
      for (let i = 0; i < 9; i++) { g.beginPath(); g.arc(w * (.15 + R() * .7), h * (.58 + R() * .03), w * .025, 0, 7); g.fillStyle = ['#d8a030', '#c8402a', '#7a8a3a'][i % 3]; g.fill(); g.lineWidth = 2; g.stroke(); }
    }, { pos: [x, 1.1, z], px: 150, order: 6 });
  };
  stall(-2.3, -3.0, 3, '#c8603a'); stall(2.4, -3.4, 5, '#3a6a8a'); stall(-.2, -4.6, 7, '#c8a040');
  // crowd: Greek extras in the back, bobbing (mesh only, no repaint)
  const spots = [[-3.2, -4.2], [-1.6, -4.0], [-.9, -5.2], [.6, -5.0], [1.3, -4.3], [3.3, -4.4], [-2.6, -5.6], [2.2, -5.7], [-.3, -3.6], [1.0, -2.9]];
  spots.forEach(([x, z], i) => { const m = kuklaCard(G, yunan(i + 3), { h: H, pos: [x, 0, z], order: 8 + (z > -4 ? 2 : 0), px: 200 }); m.setPose({ look: [(i % 3 - 1) * .4, 0], light: lit(1, SUN, .5, .2), handR: i % 4 === 0 ? [1.0, -3.0] : undefined, mouth: i % 5 === 0 ? .4 : 0 }); m.userData.base = m.position.y; m.userData.ph = i * 1.7; crowd.push(m); });
  // foreground: an amphora pair (out of focus) for depth
  card(G, .8, 1.0, (g, w, h) => { amfora(g, w * .32, h * .52, h * .42, '#a8583a'); amfora(g, w * .72, h * .6, h * .34, '#c87a40'); }, { pos: [1.35, .5, .6], px: 220, order: 40 });
  // the sophist's table, coins on it
  const tz = -1.5;
  tableGrp.push(card(G, 1.4, .6, (g, w, h) => { g.fillStyle = '#7a5434'; g.fillRect(0, 0, w, h); pool(g, w, h, w * .6, h * .4, w * .5, .2, SUN); g.lineWidth = 3; g.strokeStyle = 'rgba(30,15,5,.5)'; g.strokeRect(0, 0, w, h); },
    { pos: [-.75, .5, tz], rot: [-Math.PI / 2, 0, 0], px: 220, order: 22 }));
  tableGrp.push(card(G, 1.4, .5, (g, w, h) => { g.fillStyle = '#5a3a22'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(0,0,0,.3)'; g.fillRect(0, h * .8, w, h * .2); g.strokeStyle = '#d8b860'; g.lineWidth = 5; g.beginPath(); for (let i = 0; i < 12; i++) { const x = w * (.05 + i * .075); g.moveTo(x, h * .18); g.lineTo(x + w * .035, h * .18); g.lineTo(x + w * .035, h * .3); g.lineTo(x + w * .07, h * .3); } g.stroke(); g.lineWidth = 3; g.strokeStyle = PAL.ink; g.strokeRect(0, 0, w, h); },
    { pos: [-.75, .25, tz + .3], px: 220, order: 23 }));
  tableGrp.push(card(G, .9, .3, (g, w, h) => { yigin(g, w * .2, h * .9, w * .07, 6, 1); yigin(g, w * .38, h * .92, w * .07, 9, 2); kese(g, w * .7, h * .55, h * .5); sikke(g, w * .9, h * .8, w * .05); },
    { pos: [-.55, .62, tz + .1], px: 400, order: 24 }));
  // five stacks for 'kese' (5 mina): each appears with a tick
  for (let i = 0; i < 5; i++) stacks.push(card(G, .2, .34, (g, w, h) => yigin(g, w * .5, h * .92, w * .32, 9, i + 7), { pos: [-1.2 + i * .2, .67, tz + .12], px: 500, order: 25 }));
  // the cast
  for (const [k, spec] of [['S', KADRO.sokrates], ['F', KADRO.sofist], ['G', KADRO.genc], ['Y1', { ...KADRO.genc, coat: '#8a6a40', hair: { style: 'short', col: '#3a2618' } }], ['Y2', { ...KADRO.genc, coat: '#6a3a4a', hair: { style: 'curly', col: '#1e1612' } }],
    ['U', KADRO.usta], ['P', KADRO.politik], ['Q', KADRO.sair]]) A[k] = kuklaCard(G, spec, { h: H, pos: [0, 0, -1], order: 20, wide: 1.25 });
}

// per variant: who stands where (x, z) and the camera from -> to
const LAY = {
  soru: { S: [-.42, -1.2], G: [.52, -1.25] },
  para: { F: [-.75, -1.8], S: [.62, -1.25] },
  pazar: { F: [-.75, -1.8], Y1: [.15, -1.0], Y2: [.6, -1.3], S: [2.0, -2.4] },
  sofist: { F: [-.75, -1.8], Y1: [.2, -1.0], Y2: [.75, -1.25] },
  kese: { F: [-.75, -1.8] },
  skec: { F: [-.62, -1.8], G: [.52, -1.15] },
  skec2: { F: [-.62, -1.8], G: [.62, -1.15], S: [1.25, -3.6] },
  yalinayak: { S: [0, -1.0] },
  soru2: { S: [-.48, -1.2], U: [.5, -1.3] },
  sorgu: { S: [.15, -.75], P: [-.78, -1.9], Q: [.05, -2.5], U: [.82, -1.9] },
  sorgu2: { S: [0, -1.0], P: [-.9, -2.3], Q: [.1, -3.0], U: [.95, -2.3] },
};
const CAM = {
  soru: [{ pos: [0, 1.28, 3.3], look: [0, 1.0, -1.2], fov: 50 }, { pos: [.08, 1.25, 2.85], look: [.02, 1.0, -1.2], fov: 50 }],
  para: [{ pos: [-.1, 1.35, 3.6], look: [-.05, .95, -1.5], fov: 50 }, { pos: [-.05, 1.3, 3.05], look: [-.05, .95, -1.5], fov: 50 }],
  pazar: [{ pos: [.2, 3.4, 7.6], look: [0, 1.2, -3], fov: 54 }, { pos: [0, 2.7, 6.2], look: [0, 1.15, -3], fov: 54 }],
  sofist: [{ pos: [-.15, 1.3, 3.3], look: [-.4, 1.05, -1.6], fov: 50 }, { pos: [-.45, 1.25, 2.6], look: [-.55, 1.05, -1.6], fov: 50 }],
  kese: [{ pos: [-.78, 1.1, .35], look: [-.8, .58, -1.45], fov: 40 }, { pos: [-.8, .98, -.2], look: [-.8, .62, -1.45], fov: 40 }],
  skec: [{ pos: [-.05, 1.25, 3.1], look: [-.02, 1.0, -1.4], fov: 50 }, { pos: [.05, 1.22, 2.8], look: [0, 1.0, -1.4], fov: 50 }],
  skec2: [{ pos: [-.32, 1.2, 2.25], look: [-.2, 1.05, -1.6], fov: 48 }, { pos: [-.22, 1.2, 2.05], look: [-.15, 1.05, -1.6], fov: 48 }],
  soru2: [{ pos: [.12, 1.3, 3.0], look: [0, 1.0, -1.25], fov: 50 }, { pos: [0, 1.25, 2.6], look: [0, 1.0, -1.25], fov: 50 }],
  sorgu: [{ pos: [0, 1.55, 4.1], look: [0, 1.1, -1.7], fov: 52 }, { pos: [0, 1.42, 3.35], look: [0, 1.1, -1.7], fov: 52 }],
  sorgu2: [{ pos: [0, 1.3, 3.4], look: [0, 1.05, -1.5], fov: 50 }, { pos: [0, 1.25, 2.9], look: [0, 1.05, -1.5], fov: 50 }],
};
const DL = (side = 1, k = .55) => lit(side, SUN, k, .2);

export function frame(tl, ctx, G, info) {
  const t = info.t, v = info.v, L = LAY[v], t0 = info.t0, k = clamp01(tl / info.dur);
  for (const key in A) { A[key].visible = !!L[key]; if (L[key]) place(A[key], [L[key][0], 0, L[key][1]]); }
  for (const m of crowd) m.position.y = m.userData.base + .012 * Math.sin(t * 1.6 + m.userData.ph);
  stacks.forEach((m, i) => { m.visible = v === 'kese' ? tl > .35 + i * .38 : false; });
  let look = { ...DAY }, focusOn = null;
  if (v === 'yalinayak') {
    const x = lerp(-1.3, 1.1, glide(k)); place(A.S, [x, 0, -1.0]);
    setCam(ctx.cam, { pos: [x * .75 - .1, lerp(1.0, .95, k), 2.7], look: [x * .85, .85, -1.0], fov: 50 });
    A.S.setPose({ walk: tl * 6.5, look: [.4, 0], smile: .35, blink: blink(t, 3), light: DL(), bob: .03 * Math.abs(Math.sin(tl * 6.5)), handL: [-.8 - .2 * Math.sin(tl * 6.5), -1.3], handR: [.8 + .2 * Math.sin(tl * 6.5), -1.3] });
    focusOn = A.S;
  } else {
    const [a, b] = CAM[v]; move(ctx, info, tl, a, b);
  }
  if (v === 'soru') {
    A.S.setPose({ mouth: talk(t, t0 + .1, t0 + 1.9, 1), handR: [1.15, -3.3], look: [.4, 0], brow: .3, blink: blink(t, 3), light: DL() });
    A.G.setPose({ look: [-.4, 0], brow: lerp(0, .8, ramp(tl, .6, 1.2)), blink: blink(t, 5), light: DL(-1), tilt: .06 * Math.sin(tl * 2) });
    focusOn = A.S;
  }
  if (v === 'para') {
    const open = smoother(ramp(tl, .9, 1.4));
    A.F.setPose({ handR: [1.05, -2.0], handL: [-.7, -2.2], holdL: (g, x, y) => kese(g, x, y, .55), look: [.3, 0], smile: .5, blink: blink(t, 2), light: DL(), mouth: 0 });
    A.S.setPose({ handL: [lerp(-.9, -1.4, open), lerp(-1.2, -2.6, open)], handR: [lerp(.9, 1.4, open), lerp(-1.2, -2.6, open)], look: [-.35, 0], smile: .45, eyes: open > .5 ? 'happy' : undefined, blink: blink(t, 3), light: DL() });
    focusOn = A.S;
  }
  if (v === 'pazar') {
    A.F.setPose({ handR: [1.1, -3.3], mouth: talk(t, t0, t0 + 3.2, 3), smile: .4, look: [.3, 0], light: DL() });
    A.Y1.setPose({ look: [-.4, 0], light: DL(-1) }); A.Y2.setPose({ look: [-.5, 0], light: DL(-1) });
    A.S.setPose({ look: [-.4, 0], light: DL(), blink: blink(t, 3) });
  }
  if (v === 'sofist') {
    A.F.setPose({ handR: [lerp(1.0, 1.2, .5 + .5 * Math.sin(tl * 2.2)), -3.4], handL: [-.95, -2.2], mouth: talk(t, t0 + .1, t0 + 3.9, 3), smile: .45, brow: -.2, look: [.35, 0], blink: blink(t, 2), light: DL() });
    A.Y1.setPose({ look: [-.45, 0], brow: .5, mouth: 0, light: DL(-1), blink: blink(t, 6) }); A.Y2.setPose({ look: [-.5, 0], smile: .3, light: DL(-1), blink: blink(t, 8) });
    focusOn = A.F;
  }
  if (v === 'kese') {
    A.F.setPose({ handR: [.7, -2.0], handL: [-.6, -2.0], look: [0, .6], smile: .6, light: DL(), blink: blink(t, 2) });
    focusOn = stacks[2]; look.coc = 9; look.range = 1.6;
  }
  if (v === 'skec' || v === 'skec2') {
    A.F.setPose({ handR: v === 'skec' ? [1.15, -3.0] : [.95, lerp(-3.4, -3.0, .5 + .5 * Math.sin(tl * 3))], handL: [-.8, -2.2], holdL: v === 'skec' ? (g, x, y) => kese(g, x, y, .5) : undefined,
      mouth: talk(t, info.sk.F[0], info.sk.F[1], 3), smile: v === 'skec' ? .55 : .3, brow: v === 'skec2' ? -.4 : -.1, look: [.4, 0], blink: blink(t, 2), light: DL() });
    A.G.setPose({ mouth: talk(t, info.sk.G[0], info.sk.G[1], 5), look: [-.45, 0], brow: v === 'skec' ? .6 : .9, blink: blink(t, 5), light: DL(-1), tilt: v === 'skec2' ? -.08 : 0 });
    if (v === 'skec2') A.S.setPose({ handR: [1.05, -3.6 + .15 * Math.sin(tl * 7)], look: [-.4, 0], smile: .6, eyes: 'happy', light: DL() });
    focusOn = A.F;
  }
  if (v === 'soru2') {
    const scratch = smoother(ramp(tl, 2.4, 2.9));
    A.S.setPose({ mouth: talk(t, t0 + .5, t0 + 3.9, 1), handR: [1.15, -3.2], look: [.4, 0], brow: .4, blink: blink(t, 3), light: DL() });
    A.U.setPose({ handR: [lerp(.95, .55, scratch), lerp(-1.2, -4.9, scratch)], look: [-.4, -.1], brow: lerp(0, .9, scratch), mouth: 0, blink: blink(t, 4), light: DL(-1), tilt: .08 * scratch });
    focusOn = A.S;
  }
  if (v === 'sorgu') {
    A.S.setPose({ mouth: talk(t, t0 + .3, t0 + 4.9, 1), handR: [1.1, -3.1 - .2 * Math.sin(tl * 2)], look: [0, -.2], brow: .3, blink: blink(t, 3), light: DL() });
    const sw = (i) => smoother(ramp(tl, 1.6 + i * .7, 2.1 + i * .7));
    A.P.setPose({ look: [.4, 0], brow: lerp(-.3, .7, sw(0)), smile: lerp(.3, -.2, sw(0)), light: DL(), handL: [-.95, -2.6] });
    A.Q.setPose({ look: [.1, 0], brow: lerp(-.2, .8, sw(1)), light: DL(), handR: [.95, -2.8] });
    A.U.setPose({ look: [-.4, 0], brow: lerp(0, .9, sw(2)), light: DL(-1), handR: [lerp(.95, .55, sw(2)), lerp(-1.2, -4.9, sw(2))] });
    focusOn = A.S;
  }
  if (v === 'sorgu2') {
    const go = smoother(ramp(tl, .2, 2.4));
    place(A.P, [lerp(-.9, -2.4, go), 0, -2.3]); place(A.Q, [lerp(.1, -.6, go), 0, lerp(-3.0, -4.2, go)]); place(A.U, [lerp(.95, 2.4, go), 0, -2.3]);
    for (const key of ['P', 'Q', 'U']) A[key].setPose({ walk: tl * 6, look: [key === 'U' ? .4 : -.4, 0], brow: .8, light: DL(key === 'U' ? -1 : 1, .5) });
    A.S.setPose({ smile: lerp(.2, .65, smoother(ramp(tl, 3.4, 4.2))), eyes: tl > 3.8 ? 'happy' : undefined, mouth: 0, look: [0, 0], blink: blink(t, 3), handL: [-.5, -2.2], handR: [.5, -2.2], light: lit(1, '255,190,120', .7, .3) });
    look.gain = [1.08, 1.0, .88]; look.lift = [.01, 0, -.01]; focusOn = A.S;
  }
  look.focus = focusOn ? ctx.cam.position.distanceTo(focusOn.position) : 6;
  if (v === 'pazar') { look.coc = 3; look.range = 6; }
  return look;
}

export function overlay(g, tl, ctx, info) {
  const v = info.v;
  if (v === 'para') { if (tl > .3) hangTag(g, 'SOFİST: 5 MİNA', 300, 330, { w: 470, h: 130, ax: 300, ay: -10, rot: -.05 }); if (tl > 1.1) hangTag(g, 'SOKRATES: 0', 790, 430, { w: 430, h: 130, ax: 800, ay: -10, rot: .05 }); }
  if (v === 'pazar') hangTag(g, 'ATİNA AGORASI', 540, 300, { w: 520, h: 140, ax: 540, ay: -10, rot: -.03 });
  if (v === 'sofist') nameLabel(g, 'Sofist', 'PARA KARŞILIĞI DERS', 90, 1440, tl - .4, { side: 'left' });
  if (v === 'kese') { if (tl > .3) hangTag(g, '5 MİNA = 500 DRAHMİ', 540, 320, { w: 680, h: 140, ax: 540, ay: -10, rot: -.03 }); if (tl > 2.3) hangTag(g, '≈ 1,5 YILLIK USTA KAZANCI', 540, 520, { w: 820, h: 140, ax: 540, ay: 390, rot: .03, size: 54 }); }
  if (v === 'yalinayak') nameLabel(g, 'Sokrates', 'ATİNA · MÖ 470 – 399', 90, 1440, tl - .5, { side: 'left' });
  if (v === 'sorgu') { const tags = [['POLİTİKACI', 250, 420, -.06], ['ŞAİR', 560, 300, .03], ['ZANAATKÂR', 830, 440, .06]];
    tags.forEach(([s, x, y, r], i) => { if (tl > 1.6 + i * .7) hangTag(g, s, x, y, { w: 360, h: 110, ax: x, ay: -10, rot: r, size: 44 }); }); }
  if (v === 'sorgu2') { if (tl > 1.2) hangTag(g, 'ONLAR: BİLDİĞİNİ SANIYOR', 540, 330, { w: 820, h: 130, ax: 540, ay: -10, rot: -.03, size: 50 });
    if (tl > 3.6) hangTag(g, 'O: BİLMEDİĞİNİ BİLİYOR', 540, 520, { w: 760, h: 130, ax: 540, ay: 395, rot: .03, size: 50, col: '#d8b070' }); }
}
