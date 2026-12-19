// sokrates : a vertical (1080 x 1920) biography of Socrates in the paper-puppet money-story style, 132 s.
// Built from stories/_sablon. Frame size comes from W, H below (engine/src/main.js reads them).
import * as THREE from 'three';
import { typeCard, chapterCard, typeTimes, loadFonts, ramp } from '/engine/src/kit.js';
import { fonts } from './shots/_ortak.js';

export const W = 1080, H = 1920;
export const NAME = 'sokrates'; export const FPS = 30;
export const SHOTS = [
  { id: 'a01', mod: 'hucre', t0: 0.00, t1: 4.96, v: 'kase' },
  { id: 'k01', mod: 'kart', t0: 4.96, t1: 6.26, text: 'Bir kâse zehir.', start: .05, yaz: 0.75, size: 124 },
  { id: 'a02', mod: 'hucre', t0: 6.26, t1: 8.34, v: 'genis' },
  { id: 'a03', mod: 'agora', t0: 8.34, t1: 10.58, v: 'soru' },
  { id: 'a04', mod: 'agora', t0: 10.58, t1: 13.11, v: 'para', in: 'whip' },
  { id: 'a05', mod: 'atolye', t0: 13.11, t1: 17.34, v: 'aile' },
  { id: 'a06', mod: 'agora', t0: 17.34, t1: 21.01, v: 'pazar', in: 'dive' },
  { id: 'a07', mod: 'agora', t0: 21.01, t1: 25.57, v: 'sofist' },
  { id: 'k02', mod: 'kart', t0: 25.57, t1: 26.87, text: 'Beş mina.', start: .05, yaz: 0.45, size: 140 },
  { id: 'a08', mod: 'agora', t0: 26.87, t1: 31.09, v: 'kese' },
  { id: 'a09', mod: 'agora', t0: 31.09, t1: 36.39, v: 'skec', calm: 0.2, sk: { F: [31.24, 34.23], G: [34.68, 36.12] } },
  { id: 'a10', mod: 'agora', t0: 36.39, t1: 41.50, v: 'skec2', calm: 0.25, sk: { F: [36.52, 40.95], G: [34.68, 36.12] } },
  { id: 'a11', mod: 'agora', t0: 41.50, t1: 45.94, v: 'yalinayak', in: 'whip' },
  { id: 'a12', mod: 'agora', t0: 45.94, t1: 50.33, v: 'soru2' },
  { id: 'a13', mod: 'delfi', t0: 50.33, t1: 57.57, v: 'genis', in: 'dive' },
  { id: 'k03', mod: 'kart', t0: 57.57, t1: 58.87, text: 'Daha bilgesi:\nyok.', start: .05, yaz: 0.75, size: 124 },
  { id: 'a14', mod: 'agora', t0: 58.87, t1: 64.32, v: 'sorgu' },
  { id: 'a15', mod: 'agora', t0: 64.32, t1: 70.50, v: 'sorgu2', calm: 0.5 },
  { id: 'b01', mod: 'bolum', t0: 70.50, t1: 72.10, num: '1. BÖLÜM', title: 'Dava' },
  { id: 'a16', mod: 'mahkeme', t0: 72.10, t1: 77.43, v: 'genis' },
  { id: 'a17', mod: 'mahkeme', t0: 77.43, t1: 83.34, v: 'suclayan' },
  { id: 'a18', mod: 'mahkeme', t0: 83.34, t1: 91.47, v: 'oy' },
  { id: 'a19', mod: 'mahkeme', t0: 91.47, t1: 97.35, v: 'ceza' },
  { id: 'k04', mod: 'kart', t0: 97.35, t1: 98.65, text: 'Ömür boyu\nbedava yemek.', start: .05, yaz: 0.75, size: 118 },
  { id: 'a20', mod: 'mahkeme', t0: 98.65, t1: 103.13, v: 'kefil' },
  { id: 'a21', mod: 'mahkeme', t0: 103.13, t1: 105.79, v: 'olum', in: 'whip' },
  { id: 'b02', mod: 'bolum', t0: 105.79, t1: 107.39, num: '2. BÖLÜM', title: 'Kâse' },
  { id: 'a22', mod: 'hucre', t0: 107.39, t1: 113.77, v: 'kriton' },
  { id: 'a23', mod: 'hucre', t0: 113.77, t1: 118.28, v: 'icme' },
  { id: 'a24', mod: 'hucre', t0: 118.28, t1: 121.53, v: 'son' },
  { id: 'a25', mod: 'yazi', t0: 121.53, t1: 127.79, v: 'platon', in: 'dive' },
  { id: 'a26', mod: 'hucre', t0: 127.79, t1: 130.15, v: 'bos' },
  { id: 'k05', mod: 'kart', t0: 130.15, t1: 132.35, text: 'Gerçekten\nbiliyor muyuz?', start: .05, yaz: 0.75, size: 118 },
];
export const DUR = 132.35;
// voice: [line id, start (s)]; who speaks is in voice/satirlar.json, the skit pitches in voice/ses.json
export const LINES = [['L01', 0.30], ['L02', 8.44], ['L03', 13.21], ['L04', 17.44], ['S01', 31.24], ['S02', 34.68], ['S03', 36.52], ['L05', 41.64], ['L06', 50.45], ['L07', 59.06], ['L08', 72.26], ['L09', 83.53], ['L10', 91.66], ['L11', 98.88], ['L12', 107.55], ['L13', 113.92], ['L14', 121.64]];
export const CUES = [];
export const QUIET = [[70.30, 72.10, -8], [105.59, 107.39, -8]];
// dev only: ?only=hucre,agora keeps the shots of those modules (to look at stills before every set exists)
const ONLY = new URLSearchParams(location.search).get('only');
if (ONLY) { const keep = ONLY.split(','); for (let i = SHOTS.length - 1; i >= 0; i--) if (!keep.includes(SHOTS[i].mod) && SHOTS[i].mod !== 'kart' && SHOTS[i].mod !== 'bolum') SHOTS[i].mod = 'kart', SHOTS[i].text = '(' + SHOTS[i].id + ')'; }

const GRADE = { sat: .84, contrast: 1.04, lift: [.016, .010, .004], gain: [1.02, 1.0, .95], tint: [1, 1, 1], vignette: .2, vigSize: 1, grain: .009 };
const BAL = { mahkeme: [.87, 1.07], 'mahkeme:olum': [.78, 1.12], yazi: [1.0, .9], hucre: [1.06, 1.0], delfi: [1.05, .97] };
const WHIP = .13;               // half length of a whip / dive (s): the reference's flowing transitions last .3-.4 s
const MODS = {}, GROUPS = {};
const DEFAULT_LOOK = { bg: '#000000', bloom: .6, bloomAt: .95, vignette: .5, vigSize: 1, grain: .02, coc: 0, sat: 1, contrast: 1 };

export async function setup(ctx) {
  await fonts();
  for (let i = 0; i < SHOTS.length; i++) { SHOTS[i].dur = SHOTS[i].t1 - SHOTS[i].t0; SHOTS[i].prev = SHOTS[i - 1]?.id; SHOTS[i].next = SHOTS[i + 1]?.id; }
  for (const s of SHOTS) {
    if (s.mod === 'kart' || s.mod === 'bolum' || MODS[s.mod]) continue;
    const m = await import(`./shots/${s.mod}.js`);
    const G = new THREE.Group(); G.visible = false; ctx.scene.add(G);
    await m.setup(ctx, G);
    MODS[s.mod] = m; GROUPS[s.mod] = G;
  }
  // sound cues: module cues (relative to each of its shots) + typing ticks + transition swooshes
  for (const s of SHOTS) {
    const m = MODS[s.mod];
    if (m?.CUES) for (const c of (typeof m.CUES === 'function' ? m.CUES(s) : m.CUES)) if ((c.v == null || c.v === s.v) && c.t < s.dur - .05) CUES.push({ ...c, t: +(s.t0 + c.t).toFixed(3), shot: s.id });
    if (s.mod === 'kart') for (const tt of typeTimes(s.text, { start: s.start, dur: s.yaz })) CUES.push({ t: +(s.t0 + tt).toFixed(3), k: 'yazi', shot: s.id });
    if (s.mod === 'kart' || s.mod === 'bolum') CUES.push({ t: s.t0, k: s.mod === 'bolum' ? 'bolum' : 'kart', shot: s.id });
    if (s.in) CUES.push({ t: +(s.t0 - WHIP).toFixed(3), k: s.in, shot: s.id });
  }
  CUES.sort((a, b) => a.t - b.t);
}

const shotAt = t => { let i = 0; while (i + 1 < SHOTS.length && SHOTS[i + 1].t0 <= t) i++; return SHOTS[i]; };

export function frame(t, ctx) {
  const s = shotAt(t), tl = t - s.t0;
  for (const k in GROUPS) GROUPS[k].visible = (k === s.mod);
  let look = { ...DEFAULT_LOOK };
  const m = MODS[s.mod];
  if (m) {
    // calm: scale the shot's camera move about its mid-shot pose (1 = as built, .12-.25 = a slow creep that the
    // measurement counts as "still", like the reference's still camera)
    let ref = null;
    if (s.calm != null) {
      m.frame(s.dur / 2, ctx, GROUPS[s.mod], { ...s, t: s.t0 + s.dur / 2 });
      ref = { p: ctx.cam.position.clone(), q: ctx.cam.quaternion.clone(), f: ctx.cam.fov };
    }
    look = { ...look, ...(m.frame(tl, ctx, GROUPS[s.mod], { ...s, t }) || {}) };
    if (ref) {
      const c = ctx.cam, k = s.calm;
      c.position.lerpVectors(ref.p, c.position.clone(), k);
      c.quaternion.copy(ref.q.clone().slerp(c.quaternion, k));
      c.fov = ref.f + (c.fov - ref.f) * k;
    }
  }
  // flowing transitions into the next shot (out) or from the previous one (in)
  const nx = SHOTS[SHOTS.indexOf(s) + 1];
  const tr = (kind, k, dir) => {
    const e = k * k, px = 1100 * k;
    if (kind === 'whip') { look.shift = [dir * e * .45, 0]; look.smear = [px, 0]; }
    if (kind === 'dive') { look.shift = [0, -dir * e * .45]; look.smear = [0, px]; }
  };
  if (nx?.in && t > nx.t0 - WHIP) tr(nx.in, ramp(t, nx.t0 - WHIP, nx.t0), 1);
  if (s.in && tl < WHIP) tr(s.in, 1 - ramp(tl, 0, WHIP), -1);
  // the measured finish of the sample film, applied over every shot: a third of the built vignette, fine grain,
  // 60 % of the lens blur, 80 % saturation (olcumler/README.md, section 10)
  look.vignette = (look.vignette ?? .5) * .35; look.grain = Math.min(look.grain ?? .009, .009);
  look.coc = (look.coc ?? 0) * .6; look.sat = (look.sat ?? 1) * .8;
  // one grade for the whole film: the scene modules only decide light (bloom, focus); colour, contrast and vignette are shared
  // so day, dusk and night cuts read as the same film (fix: grade jumps between scenes)
  if (m) {
    // per-set balance, measured on stills (mean luma / R:B): day sets ~142 / 1.4, night sets ~85 / 1.5
    const b = BAL[s.mod + ':' + s.v] || BAL[s.mod] || [1, 1], k = b[0], w = b[1];
    Object.assign(look, GRADE, { gain: [GRADE.gain[0] * k * w, GRADE.gain[1] * k, GRADE.gain[2] * k / w],
      bloom: Math.min(.75, Math.max(.5, look.bloom ?? .6)), bloomAt: Math.min(1.0, Math.max(.95, look.bloomAt ?? .95)) });
  }
  return look;
}

export function overlay(g, t, ctx, look) {
  const s = shotAt(t), tl = t - s.t0;
  if (s.mod === 'kart') return typeCard(g, s.text, tl, { start: s.start, dur: s.yaz, size: s.size ?? 112 });
  if (s.mod === 'bolum') return chapterCard(g, s.num, s.title, tl);
  const m = MODS[s.mod];
  if (m?.overlay) m.overlay(g, tl, ctx, { ...s, t });
}
