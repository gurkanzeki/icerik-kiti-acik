# rebuilds SHOTS / LINES / QUIET of stories/sokrates/story.js from the real line lengths (voice/sureler.json)
import json, re, sys
ST = sys.argv[1]; D = json.load(open(ST + '/voice/sureler.json'))
CARD, BOLUM = 1.3, 1.6
K = {'k01': ("Bir kâse zehir.", 124), 'k02': ("Beş mina.", 140), 'k03': ("Daha bilgesi:\\nyok.", 124), 'k04': ("Ömür boyu\\nbedava yemek.", 118), 'k05': ("Gerçekten\\nbiliyor muyuz?", 118)}
# groups: (line, lead, [shots: (id, mod, v, weight, extra) or ('card', id) ], tail)
S = lambda i, m, v, w, **x: (i, m, v, w, x)
G = [
  ('L01', .30, [S('a01', 'hucre', 'kase', 4.3), ('card', 'k01'), S('a02', 'hucre', 'genis', 1.8)], .35),
  ('L02', .10, [S('a03', 'agora', 'soru', 2.0), S('a04', 'agora', 'para', 2.25, **{'in': 'whip'})], .30),
  ('L03', .10, [S('a05', 'atolye', 'aile', 1)], .30),
  ('L04', .10, [S('a06', 'agora', 'pazar', 3.3, **{'in': 'dive'}), S('a07', 'agora', 'sofist', 4.1), ('card', 'k02'), S('a08', 'agora', 'kese', 3.8)], .30),
  'SKEC',
  ('L05', .14, [S('a11', 'agora', 'yalinayak', 4.25, **{'in': 'whip'}), S('a12', 'agora', 'soru2', 4.2)], .30),
  ('L06', .12, [S('a13', 'delfi', 'genis', 1, **{'in': 'dive'}), ('cardend', 'k03')], .35),
  ('L07', .19, [S('a14', 'agora', 'sorgu', 5.3), S('a15', 'agora', 'sorgu2', 6.0, calm=.5)], .35),
  ('BOLUM', 'b01', '1. BÖLÜM', 'Dava'),
  ('L08', .16, [S('a16', 'mahkeme', 'genis', 5.05), S('a17', 'mahkeme', 'suclayan', 5.6)], .30),
  ('L09', .19, [S('a18', 'mahkeme', 'oy', 1)], .30),
  ('L10', .19, [S('a19', 'mahkeme', 'ceza', 1), ('cardend', 'k04')], .30),
  ('L11', .23, [S('a20', 'mahkeme', 'kefil', 4.3), S('a21', 'mahkeme', 'olum', 2.55, **{'in': 'whip'})], .30),
  ('BOLUM', 'b02', '2. BÖLÜM', 'Kâse'),
  ('L12', .16, [S('a22', 'hucre', 'kriton', 1)], .30),
  ('L13', .15, [S('a23', 'hucre', 'icme', 4.3), S('a24', 'hucre', 'son', 3.1)], .30),
  ('L14', .11, [S('a25', 'yazi', 'platon', 6.1, **{'in': 'dive'}), S('a26', 'hucre', 'bos', 2.3), ('cardend', 'k05')], .0),
]
shots, lines, quiet, t = [], [], [], 0.0
def card(i, t0, dur):
    txt, size = K[i]; n = len(txt.replace('\\n', ''))
    shots.append(f"  {{ id: '{i}', mod: 'kart', t0: {t0:.2f}, t1: {t0 + dur:.2f}, text: '{txt}', start: .05, yaz: {min(.75, .05 * n):.2f}, size: {size} }},")
def scene(s, t0, t1, extra=''):
    i, m, v, w, x = s; xs = ''.join(f", {k}: {json.dumps(val) if isinstance(val, str) else val}" for k, val in x.items()).replace('"', "'")
    shots.append(f"  {{ id: '{i}', mod: '{m}', t0: {t0:.2f}, t1: {t1:.2f}, v: '{v}'{xs}{extra} }},")
for g in G:
    if g == 'SKEC':
        a = round(t + .15, 2); lines.append(('S01', a)); b = round(a + D['S01'] + .25, 2); lines.append(('S02', b)); c = round(b + D['S02'] + .25, 2); lines.append(('S03', c))
        cut = round(b + D['S02'] + .12, 2); end = round(c + D['S03'] + .35, 2)
        sk1 = f", sk: {{ F: [{a:.2f}, {a + D['S01'] - .2:.2f}], G: [{b:.2f}, {b + D['S02'] - .15:.2f}] }}"
        sk2 = f", sk: {{ F: [{c:.2f}, {c + D['S03'] - .2:.2f}], G: [{b:.2f}, {b + D['S02'] - .15:.2f}] }}"
        scene(('a09', 'agora', 'skec', 1, {'calm': .2}), t, cut, sk1); scene(('a10', 'agora', 'skec2', 1, {'calm': .25}), cut, end, sk2); t = end; continue
    if g[0] == 'BOLUM':
        shots.append(f"  {{ id: '{g[1]}', mod: 'bolum', t0: {t:.2f}, t1: {t + BOLUM:.2f}, num: '{g[2]}', title: '{g[3]}' }},"); quiet.append((t - .2, t + BOLUM, -8)); t = round(t + BOLUM, 2); continue
    lid, lead, parts, tail = g
    total = lead + D[lid] + tail
    if lid == 'L14': total += .9                     # the last card holds after the question
    cards = [p for p in parts if p[0] in ('card', 'cardend')]
    free = total - CARD * len(cards); W = sum(p[3] for p in parts if p[0] not in ('card', 'cardend'))
    lines.append((lid, t + lead)); tt = t
    for p in parts:
        if p[0] in ('card', 'cardend'):
            dur = CARD + (.9 if lid == 'L14' else 0) if p[0] == 'cardend' and lid == 'L14' else CARD
            if lid == 'L14': free_adj = 0
            card(p[1], tt, dur); tt = round(tt + dur, 2)
        else:
            d = free * p[3] / W - (.9 / (W / p[3]) if lid == 'L14' else 0); d = round(d, 2); scene(p, tt, tt + d); tt = round(tt + d, 2)
    t = round(t + total, 2)
    shots[-1] = re.sub(r't1: [\d.]+', f't1: {t:.2f}', shots[-1], count=1)
out = 'export const SHOTS = [\n' + '\n'.join(shots) + '\n];\n' + f'export const DUR = {t:.2f};\n'
out += '// voice: [line id, start (s)]; who speaks is in voice/satirlar.json, the skit pitches in voice/ses.json\n'
out += 'export const LINES = [' + ', '.join(f"['{a}', {b:.2f}]" for a, b in lines) + '];\n'
src = open(ST + '/story.js').read()
src = re.sub(r"export const SHOTS = \[.*?\n\];\nexport const DUR = [\d.]+;\n// voice:.*?\nexport const LINES = \[.*?\];\n", lambda m: out, src, flags=re.S)
src = re.sub(r"export const QUIET = \[.*?\];", 'export const QUIET = [' + ', '.join(f'[{a:.2f}, {b:.2f}, {c}]' for a, b, c in quiet) + '];', src)
open(ST + '/story.js', 'w').write(src); print(out); print('QUIET', quiet)
# overlap check
L = sorted((b, b + D[a], a) for a, b in lines)
for x, y in zip(L, L[1:]): assert y[0] > x[1] + .15, (x, y)
print('ok, no overlaps')
