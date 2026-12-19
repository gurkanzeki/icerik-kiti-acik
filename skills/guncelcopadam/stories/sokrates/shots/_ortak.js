// _ortak.js : shared pieces of the Socrates film (vertical 1080 x 1920). Cast specs, Greek props, painted light, cameras.
// The hero glow of this film is a pale gold (the cup, the lamp, the Delphi smoke): HERO. No green glow anywhere.
import { card, quad, lerp, smoother, clamp01, ramp, rng, mix } from '/engine/src/layer.js';
import { PAL, FONTS, setCam, camLerp, glowTex } from '/engine/src/kit.js';
export { card, quad, lerp, smoother, clamp01, ramp, rng, mix, PAL, FONTS, setCam, glowTex };

export const HERO = '255,206,120';
export const SUN = '255,226,170';
export const MOON = '150,175,230';

// ---------------------------------------------------------------- fonts (Linux has no Segoe: Caveat + Kalam carry ğ ş ı İ)
let fontsDone = false;
export async function fonts() {
  if (fontsDone) return; fontsDone = true;
  const LAT = 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+2074, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD';
  const EXT = 'U+0100-0130, U+0132-02AF, U+0304, U+0308, U+0329, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF';
  const faces = [];
  for (const [fam, file] of [['Caveat', 'caveat'], ['Kalam', 'kalam']]) for (const w of [400, 700]) for (const [sub, range] of [['latin', LAT], ['latin-ext', EXT]])
    faces.push(new FontFace(fam, `url(/engine/node_modules/@fontsource/${file}/files/${file}-${sub}-${w}-normal.woff2)`, { weight: String(w), unicodeRange: range }));
  for (const f of faces) { await f.load(); document.fonts.add(f); }
  FONTS.card = "'Caveat'"; FONTS.script = "'Caveat'"; FONTS.ink = "'Kalam'"; FONTS.ui = "'Inter'"; FONTS.serif = "'DejaVu Serif'"; FONTS.book = "'Caladea'";
  await document.fonts.load("700 64px 'Inter'", 'ĞğŞşİı');
}

// ---------------------------------------------------------------- cast (identity = hair/beard + robe colour + build)
export const KADRO = {
  sokrates: { skin: '#f4e6d4', hair: { style: 'fringe', col: '#b9b2a6' }, hat: null, collar: null, coat: '#ddd2bb', pants: '#b5a585',
    beard: 'full', beardCol: '#d2cbbf', brows: 'flat', bodyW: 1.14, cheeks: .1 },
  sofist: { skin: '#f6eadc', hair: { style: 'curly', col: '#2a1c14' }, hat: null, collar: null, coat: '#7a2e3a', trim: '#d8b860', pants: '#5a1e28',
    moustache: '#2a1c14', beard: 'goatee', brows: 'sly' },
  genc: { skin: '#f8ece0', hair: { style: 'curly', col: '#7a4a28' }, hat: null, collar: null, coat: '#5f7a8a', pants: '#44586a', cheeks: .18, brows: 'up', bodyW: .92 },
  kriton: { skin: '#f2e2d0', hair: { style: 'short', col: '#8e877d' }, hat: null, collar: null, coat: '#5a4a3a', trim: '#a88a5a', pants: '#3e3328', beard: 'full', beardCol: '#7d766c', brows: 'flat' },
  khairephon: { skin: '#f0dcc8', hair: { style: 'long', col: '#1e1612' }, hat: null, collar: null, coat: '#6a5a3a', pants: '#4a3e28', moustache: '#1e1612', brows: 'up', bodyW: .86 },
  baba: { skin: '#ecd4bc', hair: { style: 'short', col: '#5a3a22' }, hat: null, collar: null, coat: '#7a5a3a', apron: '#a89878', pants: '#4a3a2a', beard: 'full', beardCol: '#5a3a22', brows: 'flat', bodyW: 1.1 },
  anne: { skin: '#f6e6d6', hair: { style: 'long', col: '#3a2618' }, hat: null, collar: null, coat: '#8a4a3a', pants: '#6a3428', cheeks: .14, brows: 'flat' },
  pythia: { skin: '#f8f0e6', hair: { style: 'long', col: '#e8e2d6' }, hat: null, collar: null, coat: '#efe6d2', pants: '#d6cab0', brows: 'flat' },
  platon: { skin: '#f3e2cf', hair: { style: 'short', col: '#3a2a1e' }, hat: null, collar: null, coat: '#3a4a6a', trim: '#c8b080', pants: '#2a3650', beard: 'full', beardCol: '#3a2a1e', brows: 'flat', bodyW: 1.22 },
  meletos: { skin: '#f6eadc', hair: { style: 'long', col: '#2a1e18' }, hat: null, collar: null, coat: '#4a3a5a', pants: '#2e2438', moustache: '#2a1e18', beard: 'goatee', brows: 'sly', bodyW: .9 },
  anytos: { skin: '#efdcc6', hair: { style: 'short', col: '#6a6258' }, hat: null, collar: null, coat: '#6a2a24', trim: '#c8a050', pants: '#3e1814', beard: 'full', beardCol: '#6a6258', brows: 'sly', bodyW: 1.15 },
  lykon: { skin: '#f4e4d2', hair: { style: 'curly', col: '#4a3020' }, hat: null, collar: null, coat: '#3a5a4a', pants: '#24382e', moustache: '#4a3020', brows: 'up' },
  politik: { skin: '#f3e3d1', hair: { style: 'side', col: '#2a2220' }, hat: null, collar: null, coat: '#5a3a6a', trim: '#d8b860', pants: '#38244a', beard: 'goatee', moustache: '#2a2220', brows: 'up', bodyW: 1.08 },
  sair: { skin: '#f7ebde', hair: { style: 'curly', col: '#b07a40' }, hat: null, collar: null, coat: '#2e5a6a', pants: '#1e3a46', brows: 'up', bodyW: .9 },
  usta: { skin: '#e8cdb2', hair: { style: 'fringe', col: '#3a2818' }, hat: null, collar: null, coat: '#8a6a40', apron: '#b8a07a', pants: '#4a3a28', moustache: '#3a2818', brows: 'flat' },
};
// Greek crowd extras: robes in earth colours, bare heads, beards on most men
export function yunan(seed) {
  const R = rng(seed * 7919 + 13), pick = a => a[Math.floor(R() * a.length)];
  const coats = ['#ddd2bb', '#8a6a40', '#5a4a3a', '#6a2a24', '#3a5a4a', '#4a3a5a', '#7a5a3a', '#a89070', '#5f7a8a', '#c8b898'];
  const skins = ['#f7efe6', '#f6e8d8', '#f3dcc6', '#ead0b4', '#d8b090', '#c09070'];
  const hairs = ['#2a1c14', '#5a3a22', '#7a4a28', '#9a948c', '#1e1612', '#b9b2a6'];
  const coat = pick(coats), hc = pick(hairs), beard = R() < .55 ? 'full' : R() < .4 ? 'goatee' : null;
  return { skin: pick(skins), hair: { style: pick(['short', 'curly', 'fringe', 'long', 'short']), col: hc }, hat: null, collar: null, coat,
    pants: mix(coat, '#000000', .25), beard, beardCol: hc, moustache: beard === 'goatee' ? hc : null, brows: 'flat', cheeks: R() * .12, bodyW: .9 + R() * .25 };
}

// ---------------------------------------------------------------- painted light
export function pool(g, w, h, cx, cy, r, a, rgb = HERO) {
  const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${rgb},${a})`); gr.addColorStop(1, `rgba(${rgb},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
}
export function shadow(g, cx, cy, rx, ry, a = .35) {
  const gr = g.createRadialGradient(cx, cy, 0, cx, cy, rx); gr.addColorStop(0, `rgba(10,6,4,${a})`); gr.addColorStop(1, 'rgba(10,6,4,0)');
  g.save(); g.translate(cx, cy); g.scale(1, ry / rx); g.translate(-cx, -cy); g.fillStyle = gr; g.fillRect(cx - rx, cy - rx, rx * 2, rx * 2); g.restore();
}
export const lit = (side, col = HERO, k = .85, wash) => ({ side, col, k, wash });

// ---------------------------------------------------------------- textures
// dressed stone blocks (walls, floors): staggered rows, soft value noise, dark joints
export function stoneTex(g, w, h, { seed = 1, base = '#8a7a66', rows = 8, cols = 5, joint = 'rgba(20,12,8,.55)', vary = .12 } = {}) {
  const R = rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
  const rh = h / rows;
  for (let r = 0; r < rows; r++) {
    const cw = w / cols, off = (r % 2) * cw * .5;
    for (let c = -1; c <= cols; c++) {
      const x = c * cw + off + (R() - .5) * cw * .1;
      g.fillStyle = mix(base, R() > .5 ? '#ffffff' : '#000000', R() * vary); g.fillRect(x + 2, r * rh + 2, cw - 4, rh - 4);
      const gr = g.createLinearGradient(0, r * rh, 0, (r + 1) * rh); gr.addColorStop(0, 'rgba(255,255,255,.06)'); gr.addColorStop(1, 'rgba(0,0,0,.12)'); g.fillStyle = gr; g.fillRect(x + 2, r * rh + 2, cw - 4, rh - 4);
      g.strokeStyle = joint; g.lineWidth = Math.max(2, h / 300); g.strokeRect(x, r * rh, cw, rh);
    }
  }
  for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(30,20,10,${R() * .06})`; g.beginPath(); g.ellipse(R() * w, R() * h, w * .08 * R(), h * .04 * R(), R(), 0, 7); g.fill(); }
}
export function plasterTex(g, w, h, { seed = 2, base = '#d8c9a8', top = null } = {}) {
  const R = rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
  if (top) { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, top); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }
  for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(${R() > .5 ? '255,250,235' : '90,60,30'},${R() * .07})`; g.beginPath(); g.ellipse(R() * w, R() * h, w * .12 * R(), h * .06 * R(), R(), 0, 7); g.fill(); }
  g.fillStyle = 'rgba(80,50,25,.18)'; g.fillRect(0, h * .86, w, h * .14);
}
// sky: vertical gradient + soft clouds
export function skyTex(g, w, h, { top = '#8fb6d8', bottom = '#f4e2bc', clouds = 6, seed = 3, sun = null } = {}) {
  const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, top); gr.addColorStop(1, bottom); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  if (sun) pool(g, w, h, sun[0] * w, sun[1] * h, w * .35, .55, SUN);
  const R = rng(seed);
  for (let i = 0; i < clouds; i++) {
    const cx = R() * w, cy = h * (.1 + R() * .45), s = w * (.06 + R() * .07);
    g.fillStyle = 'rgba(255,250,240,.55)';
    for (let k = 0; k < 5; k++) { g.beginPath(); g.ellipse(cx + (k - 2) * s * .55, cy + Math.sin(k * 2.1) * s * .15, s * (.5 + R() * .3), s * .32, 0, 0, 7); g.fill(); }
  }
}

// ---------------------------------------------------------------- Greek props
// doric column: shaft with flutes and taper, echinus + abacus capital, base step. (x, y0 top, y1 bottom, w width at foot)
export function column(g, x, y0, y1, w, { col = '#e6dcc6', shade = .28, light = 1 } = {}) {
  const top = y0 + w * .55, wt = w * .82;
  g.beginPath(); g.moveTo(x - w / 2, y1); g.lineTo(x - wt / 2, top); g.lineTo(x + wt / 2, top); g.lineTo(x + w / 2, y1); g.closePath();
  const gr = g.createLinearGradient(x - w / 2, 0, x + w / 2, 0);
  gr.addColorStop(0, mix(col, '#000000', shade * (light < 0 ? .3 : 1))); gr.addColorStop(.35, mix(col, '#ffffff', .12)); gr.addColorStop(1, mix(col, '#000000', shade * (light < 0 ? 1 : .5)));
  g.fillStyle = gr; g.fill(); g.lineWidth = Math.max(2, w * .03); g.strokeStyle = PAL.ink; g.stroke();
  g.strokeStyle = 'rgba(40,28,18,.25)'; g.lineWidth = Math.max(1, w * .015);
  for (let i = 1; i < 6; i++) { const k = i / 6 - .5; g.beginPath(); g.moveTo(x + k * w, y1); g.lineTo(x + k * wt, top); g.stroke(); }
  g.fillStyle = mix(col, '#000000', .08); g.beginPath(); g.moveTo(x - wt * .5, top); g.quadraticCurveTo(x - w * .7, top - w * .12, x - w * .66, y0 + w * .3); g.lineTo(x + w * .66, y0 + w * .3); g.quadraticCurveTo(x + w * .7, top - w * .12, x + wt * .5, top); g.closePath(); g.fill(); g.lineWidth = Math.max(2, w * .03); g.strokeStyle = PAL.ink; g.stroke();
  g.fillStyle = mix(col, '#ffffff', .05); g.fillRect(x - w * .72, y0, w * 1.44, w * .3); g.strokeRect(x - w * .72, y0, w * 1.44, w * .3);
}
// kylix-like drinking cup on a stem (the hero). glow 0..1 lights the liquid
export function kupa(g, cx, cy, s, glow = 1) {
  glow = Math.max(0, Math.min(1, glow));
  if (glow > 0) { g.save(); g.globalCompositeOperation = 'lighter'; pool(g, cx * 4, cy * 4, cx, cy - s * .2, s * 1.6, .5 * glow); g.restore(); }
  g.lineWidth = s * .07; g.strokeStyle = PAL.ink; g.lineJoin = 'round';
  // foot + stem
  g.fillStyle = '#7a3a1e'; g.beginPath(); g.ellipse(cx, cy + s * .62, s * .42, s * .1, 0, 0, 7); g.fill(); g.stroke();
  g.beginPath(); g.moveTo(cx - s * .08, cy + s * .58); g.lineTo(cx - s * .06, cy + s * .12); g.lineTo(cx + s * .06, cy + s * .12); g.lineTo(cx + s * .08, cy + s * .58); g.closePath(); g.fill(); g.stroke();
  // bowl
  g.beginPath(); g.moveTo(cx - s, cy - s * .25); g.quadraticCurveTo(cx - s * .9, cy + s * .2, cx, cy + s * .2); g.quadraticCurveTo(cx + s * .9, cy + s * .2, cx + s, cy - s * .25); g.closePath();
  const bg = g.createLinearGradient(cx - s, 0, cx + s, 0); bg.addColorStop(0, '#5a2612'); bg.addColorStop(.4, '#b05a2c'); bg.addColorStop(1, '#4a1e0e'); g.fillStyle = bg; g.fill(); g.stroke();
  g.strokeStyle = '#1b1411'; g.lineWidth = s * .035; g.beginPath(); g.moveTo(cx - s * .75, cy - s * .02); g.quadraticCurveTo(cx, cy + s * .14, cx + s * .75, cy - s * .02); g.stroke();
  // handles
  g.lineWidth = s * .07; for (const d of [-1, 1]) { g.beginPath(); g.arc(cx + d * s * 1.05, cy - s * .2, s * .14, 0, 7); g.stroke(); }
  // liquid surface
  g.beginPath(); g.ellipse(cx, cy - s * .25, s * .96, s * .17, 0, 0, 7);
  const lg = g.createRadialGradient(cx, cy - s * .25, 0, cx, cy - s * .25, s); lg.addColorStop(0, mix('#8a8a5a', '#fff3cf', glow)); lg.addColorStop(1, mix('#4a4a2a', '#ffc860', glow)); g.fillStyle = lg; g.fill();
  g.lineWidth = s * .06; g.strokeStyle = PAL.ink; g.stroke();
}
export function kupaPaint(g, w, h, glow = 1) { kupa(g, w / 2, h * .55, Math.min(w, h) * .34, glow); }
// silver drachma
export function sikke(g, cx, cy, r, { shine = .3 } = {}) {
  g.beginPath(); g.arc(cx, cy, r, 0, 7);
  const gr = g.createRadialGradient(cx - r * .3, cy - r * .3, r * .1, cx, cy, r); gr.addColorStop(0, mix('#e6e6e0', '#ffffff', shine)); gr.addColorStop(1, '#8e8c84');
  g.fillStyle = gr; g.fill(); g.lineWidth = r * .14; g.strokeStyle = PAL.ink; g.stroke();
  g.strokeStyle = 'rgba(60,60,55,.55)'; g.lineWidth = r * .08; g.beginPath(); g.arc(cx, cy, r * .68, 0, 7); g.stroke();
  g.fillStyle = 'rgba(60,60,55,.75)'; g.font = `700 ${r * .62}px ${FONTS.serif}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('ΑΘΕ', cx, cy + r * .04);
}
// a stack of coins seen from the front (n coins), x centre, y bottom
export function yigin(g, x, y, r, n, seed = 1) {
  const R = rng(seed), t = r * .22;
  for (let i = 0; i < n; i++) {
    const yy = y - i * t, xx = x + (R() - .5) * r * .12;
    g.beginPath(); g.ellipse(xx, yy, r, r * .3, 0, 0, Math.PI); g.lineTo(xx - r, yy - t); g.ellipse(xx, yy - t, r, r * .3, 0, Math.PI, 0, true); g.closePath();
    g.fillStyle = i % 2 ? '#b8b6ae' : '#a6a49c'; g.fill(); g.lineWidth = r * .07; g.strokeStyle = PAL.ink; g.stroke();
  }
  g.beginPath(); g.ellipse(x, y - n * t, r, r * .3, 0, 0, 7); g.fillStyle = '#d8d6ce'; g.fill(); g.lineWidth = r * .07; g.stroke();
}
// a leather purse with a drawstring (held or on a table)
export function kese(g, cx, cy, s, col = '#8a5a30') {
  g.beginPath(); g.moveTo(cx - s * .35, cy - s * .5); g.quadraticCurveTo(cx - s * .95, cy + s * .1, cx - s * .6, cy + s * .55); g.quadraticCurveTo(cx, cy + s * .8, cx + s * .6, cy + s * .55); g.quadraticCurveTo(cx + s * .95, cy + s * .1, cx + s * .35, cy - s * .5); g.closePath();
  const gr = g.createLinearGradient(cx - s, cy - s, cx + s, cy + s); gr.addColorStop(0, mix(col, '#ffffff', .15)); gr.addColorStop(1, mix(col, '#000000', .35)); g.fillStyle = gr; g.fill();
  g.lineWidth = s * .08; g.strokeStyle = PAL.ink; g.stroke();
  g.beginPath(); g.moveTo(cx - s * .4, cy - s * .48); g.lineTo(cx - s * .3, cy - s * .75); g.lineTo(cx + s * .3, cy - s * .75); g.lineTo(cx + s * .4, cy - s * .48); g.fillStyle = mix(col, '#000000', .2); g.fill(); g.stroke();
  g.strokeStyle = '#d8c090'; g.lineWidth = s * .06; g.beginPath(); g.moveTo(cx - s * .38, cy - s * .55); g.quadraticCurveTo(cx, cy - s * .45, cx + s * .38, cy - s * .55); g.stroke();
}
// amphora / voting urn
export function amfora(g, cx, cy, s, col = '#b05a2c', band = '#1b1411') {
  g.beginPath(); g.moveTo(cx - s * .22, cy - s); g.lineTo(cx - s * .2, cy - s * .78); g.quadraticCurveTo(cx - s * .62, cy - s * .55, cx - s * .5, cy + s * .1); g.quadraticCurveTo(cx - s * .35, cy + s * .7, cx - s * .1, cy + s * .9);
  g.lineTo(cx + s * .1, cy + s * .9); g.quadraticCurveTo(cx + s * .35, cy + s * .7, cx + s * .5, cy + s * .1); g.quadraticCurveTo(cx + s * .62, cy - s * .55, cx + s * .2, cy - s * .78); g.lineTo(cx + s * .22, cy - s); g.closePath();
  const gr = g.createLinearGradient(cx - s * .6, 0, cx + s * .6, 0); gr.addColorStop(0, mix(col, '#000000', .35)); gr.addColorStop(.4, mix(col, '#ffffff', .12)); gr.addColorStop(1, mix(col, '#000000', .45));
  g.fillStyle = gr; g.fill(); g.lineWidth = s * .05; g.strokeStyle = PAL.ink; g.stroke();
  g.fillStyle = band; g.fillRect(cx - s * .52, cy - s * .18, s * 1.04, s * .16);
  g.strokeStyle = 'rgba(230,180,120,.7)'; g.lineWidth = s * .025; g.beginPath(); for (let i = 0; i < 9; i++) { const x = cx - s * .45 + i * s * .11; g.moveTo(x, cy - s * .13); g.lineTo(x + s * .05, cy - s * .05); } g.stroke();
  g.lineWidth = s * .05; g.strokeStyle = PAL.ink; for (const d of [-1, 1]) { g.beginPath(); g.moveTo(cx + d * s * .2, cy - s * .85); g.quadraticCurveTo(cx + d * s * .55, cy - s * .9, cx + d * s * .45, cy - s * .5); g.stroke(); }
}
// a heap of voting pebbles (dark or light), n pebbles, x centre, y bottom
export function cakil(g, x, y, s, n, col = '#3a3430', seed = 3) {
  const R = rng(seed);
  for (let i = 0; i < n; i++) {
    const row = Math.floor(Math.sqrt(i * 2)), w = Math.max(1, 9 - row), px = x + (R() - .5) * s * w * .2, py = y - row * s * .14 - R() * s * .04;
    g.beginPath(); g.ellipse(px, py, s * .09, s * .065, R() * 3, 0, 7); g.fillStyle = mix(col, R() > .5 ? '#ffffff' : '#000000', R() * .25); g.fill(); g.lineWidth = s * .015; g.strokeStyle = PAL.ink; g.stroke();
  }
}
// papyrus scroll, open, with lines of writing (k 0..1 = how much is written)
export function papirus(g, x, y, w, h, k = 1, seed = 5) {
  g.fillStyle = '#e8d8b0'; g.fillRect(x, y, w, h); g.lineWidth = Math.max(2, h * .02); g.strokeStyle = PAL.ink; g.strokeRect(x, y, w, h);
  for (const xx of [x, x + w]) { g.fillStyle = '#c8a870'; g.beginPath(); g.ellipse(xx, y + h / 2, h * .08, h * .52, 0, 0, 7); g.fill(); g.stroke(); }
  const R = rng(seed), rows = 7, tot = rows * 10; let done = Math.floor(k * tot);
  g.strokeStyle = 'rgba(40,25,15,.75)'; g.lineWidth = Math.max(1.5, h * .018);
  for (let r = 0; r < rows && done > 0; r++) for (let c = 0; c < 10 && done > 0; c++, done--) {
    const xx = x + w * .1 + c * w * .08, yy = y + h * (.15 + r * .11);
    g.beginPath(); g.moveTo(xx, yy); g.lineTo(xx + w * (.03 + R() * .04), yy + (R() - .5) * h * .03); g.stroke();
  }
}
// oil lamp (clay) with flame; t drives the flicker
export function kandil(g, cx, cy, s, t = 0) {
  const fl = 1 + .1 * Math.sin(t * 21) + .06 * Math.sin(t * 33 + 1), sw = Math.sin(t * 5.3) * s * .04;
  const fh = s * .75 * fl, fx = cx + s * .7, fy = cy - s * .12;
  const fg = g.createRadialGradient(fx + sw, fy - fh * .4, 0, fx + sw, fy - fh * .4, fh * .75); fg.addColorStop(0, '#fffbe8'); fg.addColorStop(.5, '#ffd27a'); fg.addColorStop(1, 'rgba(255,140,40,0)');
  g.fillStyle = fg; g.beginPath(); g.moveTo(fx - s * .1, fy); g.quadraticCurveTo(fx - s * .3, fy - fh * .4, fx + sw, fy - fh); g.quadraticCurveTo(fx + s * .3, fy - fh * .4, fx + s * .1, fy); g.fill();
  g.beginPath(); g.moveTo(cx - s * .8, cy); g.quadraticCurveTo(cx - s * .8, cy + s * .42, cx, cy + s * .42); g.quadraticCurveTo(cx + s * .6, cy + s * .42, cx + s * .85, cy - s * .08); g.lineTo(cx + s * .55, cy - s * .12); g.quadraticCurveTo(cx, cy - s * .3, cx - s * .8, cy); g.closePath();
  g.fillStyle = '#a0603a'; g.fill(); g.lineWidth = s * .08; g.strokeStyle = PAL.ink; g.stroke();
  g.beginPath(); g.arc(cx - s * .75, cy - s * .05, s * .18, Math.PI * .6, Math.PI * 1.7); g.stroke();
  g.fillStyle = '#6a3a1e'; g.beginPath(); g.ellipse(cx - s * .1, cy - s * .12, s * .22, s * .07, 0, 0, 7); g.fill();
}
// a small rooster (for Asklepios)
export function horoz(g, cx, cy, s) {
  g.lineWidth = s * .06; g.strokeStyle = PAL.ink; g.lineJoin = 'round';
  g.fillStyle = '#3a2a22'; for (const [a, c] of [[-.9, '#2a4a3a'], [-.6, '#5a2a1a'], [-.3, '#2a2a3a']]) { g.fillStyle = c; g.beginPath(); g.moveTo(cx - s * .5, cy - s * .1); g.quadraticCurveTo(cx - s * (1 + a * .2), cy - s * (1 + a * .3), cx - s * (1.1 + a * .3), cy + s * (.1 + a * .2)); g.quadraticCurveTo(cx - s * .8, cy, cx - s * .5, cy + s * .1); g.fill(); g.stroke(); }
  g.fillStyle = '#c86a2a'; g.beginPath(); g.ellipse(cx, cy, s * .62, s * .45, -.15, 0, 7); g.fill(); g.stroke();
  g.fillStyle = '#e8c070'; g.beginPath(); g.ellipse(cx + s * .45, cy - s * .55, s * .24, s * .3, 0, 0, 7); g.fill(); g.stroke();
  g.fillStyle = '#d8382a'; g.beginPath(); for (let i = 0; i < 3; i++) g.arc(cx + s * (.35 + i * .11), cy - s * .86, s * .08, Math.PI, 0); g.fill(); g.stroke();
  g.fillStyle = '#e8b030'; g.beginPath(); g.moveTo(cx + s * .66, cy - s * .58); g.lineTo(cx + s * .86, cy - s * .52); g.lineTo(cx + s * .66, cy - s * .46); g.fill(); g.stroke();
  g.fillStyle = PAL.ink; g.beginPath(); g.arc(cx + s * .52, cy - s * .6, s * .04, 0, 7); g.fill();
  for (const d of [-.15, .15]) { g.beginPath(); g.moveTo(cx + s * d, cy + s * .42); g.lineTo(cx + s * d, cy + s * .8); g.stroke(); }
}
// tripod with a bowl and rising smoke (Delphi)
export function tripod(g, cx, cy, s, t = 0) {
  g.lineWidth = s * .05; g.strokeStyle = PAL.ink;
  for (const d of [-1, 0, 1]) { g.beginPath(); g.moveTo(cx + d * s * .3, cy - s * .6); g.lineTo(cx + d * s * .55, cy + s * .8); g.strokeStyle = '#6a5a3a'; g.lineWidth = s * .07; g.stroke(); g.strokeStyle = PAL.ink; g.lineWidth = s * .02; g.stroke(); }
  g.beginPath(); g.ellipse(cx, cy - s * .62, s * .5, s * .14, 0, 0, Math.PI); g.lineTo(cx - s * .5, cy - s * .62); g.fillStyle = '#9a7a3a'; g.fill(); g.lineWidth = s * .05; g.stroke();
}

// ---------------------------------------------------------------- camera
export const glide = x => .25 * x + .75 * smoother(x);
export function move(ctx, info, tl, a, b) { setCam(ctx.cam, camLerp(a, b, glide(clamp01(tl / info.dur)))); }
// puppet hand in world space: card at feet pos, head radius R = h / 7.2, hand [x, y] in R (y up negative)
export const handAt = (pos, h, hand) => [pos[0] + hand[0] * h / 7.2, pos[1] - hand[1] * h / 7.2, pos[2] + .02];
export const NIGHT = { bg: '#06070d', bloom: .85, bloomAt: .95, vignette: .6, grain: .02, sat: 1.04, contrast: 1.05, coc: 8, range: 2.4, nearK: 1.4 };
export const DAY = { bg: '#cfe0ee', bloom: .45, bloomAt: 1.1, vignette: .32, grain: .015, sat: 1.04, contrast: 1.02, coc: 6, range: 3.5, nearK: 1.2 };
export const DUSK = { bg: '#2a1e2e', bloom: .7, bloomAt: .98, vignette: .45, grain: .018, sat: 1.06, contrast: 1.04, coc: 7, range: 3, nearK: 1.3 };
export const shown = (list, on) => { for (const o of list) o.visible = on; };
