import cairo, math, json, random
W, H = 1080, 1920
FPS = 30
INK = (0.17, 0.10, 0.23)

def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255, a)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lin(t, t0, t1): return clamp((t - t0) / max(1e-6, (t1 - t0)))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return 3*x*x - 2*x*x*x
def back(x):
    x = clamp(x); c1 = 1.9; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def pop(t, t0, d=0.38):
    if t < t0: return 1e-4
    return max(1e-4, back((t - t0) / d))
def wob(t, f=2.0, a=1.0, ph=0.0): return a * math.sin(t * f * 2 * math.pi + ph)

def setc(ctx, c):
    if len(c) == 3: ctx.set_source_rgb(*c)
    else: ctx.set_source_rgba(*c)

def fill_stroke(ctx, fill, stroke=INK, lw=6):
    if fill is not None:
        setc(ctx, fill)
        if stroke is not None: ctx.fill_preserve()
        else: ctx.fill()
    if stroke is not None:
        setc(ctx, stroke); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def rrect(ctx, x, y, w, h, r):
    r = min(r, w/2, h/2)
    ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    ctx.close_path()

# ---------- backgrounds
def grad_bg(ctx, c1, c2):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *c1[:3]); g.add_color_stop_rgb(1, *c2[:3])
    ctx.set_source(g); ctx.paint()

def rays(ctx, cx, cy, t, col, n=18, speed=0.04, alpha=0.18):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(t * speed * 2 * math.pi)
    setc(ctx, (*col[:3], alpha))
    for i in range(n):
        a0 = i * 2*math.pi/n; a1 = a0 + math.pi/n
        ctx.move_to(0, 0); ctx.line_to(3000*math.cos(a0), 3000*math.sin(a0)); ctx.line_to(3000*math.cos(a1), 3000*math.sin(a1)); ctx.close_path()
    ctx.fill(); ctx.restore()

_rng = random.Random(7)
DOTS = [(_rng.uniform(0, W), _rng.uniform(0, H), _rng.uniform(3, 9), _rng.uniform(0, 6.28), _rng.uniform(0.2, 0.6)) for _ in range(46)]
def dots(ctx, t, col=(1,1,1), alpha=0.35):
    for x, y, r, ph, sp in DOTS:
        yy = (y - t * 40 * sp) % H
        setc(ctx, (*col[:3], alpha * (0.5 + 0.5*math.sin(t*2+ph))))
        ctx.arc(x + 12*math.sin(t*sp+ph), yy, r, 0, 2*math.pi); ctx.fill()

def stars(ctx, t):
    for x, y, r, ph, sp in DOTS:
        a = 0.4 + 0.6 * abs(math.sin(t * 1.5 * sp + ph))
        setc(ctx, (1, 1, 0.85, a)); star(ctx, x, y * 0.75, r * 1.4, 4, 0.35); ctx.fill()

def star(ctx, x, y, r, n=5, inner=0.45, rot=-math.pi/2):
    for i in range(n*2):
        rr = r if i % 2 == 0 else r*inner
        a = rot + i * math.pi / n
        (ctx.move_to if i == 0 else ctx.line_to)(x + rr*math.cos(a), y + rr*math.sin(a))
    ctx.close_path()

def sparkle(ctx, x, y, r, t, col=(1, 0.95, 0.5)):
    s = 0.6 + 0.4*math.sin(t*6 + x)
    setc(ctx, col); star(ctx, x, y, r*s, 4, 0.25); ctx.fill()

# ---------- text
FONT_T = "Archivo Black"
FONT_B = "Poppins"
def text(ctx, s, x, y, size, col=(1,1,1), font=FONT_T, bold=False, stroke=INK, sw=None, sc=1.0, rot=0.0, anchor='c', alpha=1.0):
    if sc <= 0.001 or alpha <= 0.001: return 0
    ctx.save()
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    xb, yb, tw, th, xa, ya = ctx.text_extents(s)
    ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ox = -xb - tw/2 if anchor == 'c' else (-xb if anchor == 'l' else -xb - tw)
    oy = -yb - th/2
    ctx.move_to(ox, oy); ctx.text_path(s)
    if stroke is not None:
        setc(ctx, (*stroke[:3], alpha)); ctx.set_line_width(sw or size*0.16); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    setc(ctx, (*col[:3], alpha)); ctx.fill()
    ctx.restore()
    return xa

def text_w(ctx, s, size, font=FONT_T, bold=False):
    ctx.save(); ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size); e = ctx.text_extents(s); ctx.restore(); return e[4]

def label(ctx, s, x, y, size, bg, fg=(1,1,1), sc=1.0, rot=0.0, pad=0.5):
    if sc <= 0.001: return
    w = text_w(ctx, s, size) + size*pad*2; h = size * 1.55
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    setc(ctx, (0,0,0,0.25)); rrect(ctx, -w/2+8, -h/2+10, w, h, h*0.35); ctx.fill()
    rrect(ctx, -w/2, -h/2, w, h, h*0.35); fill_stroke(ctx, bg, INK, 6)
    text(ctx, s, 0, 0, size, fg, stroke=None)
    ctx.restore()

def stamp(ctx, s, x, y, size, col, sc=1.0, rot=-0.18):
    if sc <= 0.001: return
    w = text_w(ctx, s, size) + size*0.9; h = size*1.6
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    setc(ctx, (1,1,1,0.85)); rrect(ctx, -w/2, -h/2, w, h, 14); ctx.fill()
    setc(ctx, col); ctx.set_line_width(9); rrect(ctx, -w/2+8, -h/2+8, w-16, h-16, 10); ctx.stroke()
    text(ctx, s, 0, 2, size, col, stroke=None)
    ctx.restore()

def bubble(ctx, x, y, w, h, tail=(0, 1), sc=1.0, fill=(1,1,1)):
    if sc <= 0.001: return False
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -w/2, -h/2, w, h, h*0.4)
    tx, ty = tail
    fill_stroke(ctx, fill, INK, 5)
    ctx.move_to(-w*0.12 + tx*w*0.2, h/2 - 3); ctx.line_to(tx*w*0.35, h/2 + h*0.45*ty + 4); ctx.line_to(w*0.08 + tx*w*0.2, h/2 - 3)
    fill_stroke(ctx, fill, INK, 5)
    setc(ctx, fill); ctx.rectangle(-w*0.13 + tx*w*0.2, h/2 - 9, w*0.23, 8); ctx.fill()
    ctx.restore(); return True

# ---------- egg characters
def egg_path(ctx, x, y, h, wr=0.78):
    w = h * wr
    ctx.move_to(x, y - h/2)
    ctx.curve_to(x + w*0.34, y - h/2, x + w/2, y - h*0.18, x + w/2, y + h*0.08)
    ctx.curve_to(x + w/2, y + h*0.33, x + w*0.29, y + h/2, x, y + h/2)
    ctx.curve_to(x - w*0.29, y + h/2, x - w/2, y + h*0.33, x - w/2, y + h*0.08)
    ctx.curve_to(x - w/2, y - h*0.18, x - w*0.34, y - h/2, x, y - h/2)
    ctx.close_path()

SKIN = hexc('#F6D2A8'); SKIN2 = hexc('#E9B98A')
def egg(ctx, x, y, h, t=0, sc=1.0, rot=0.0, hat=None, expr='smile', look=(0, 0), body=hexc('#FFFFFF'),
        skin=SKIN, lashes=False, blush=True, alpha=1.0, crack=0.0, bob=True, xeyes=False, sweat=False, tint=None):
    if sc <= 0.001: return
    ctx.save()
    by = wob(t, 0.9, h*0.012) if bob else 0
    ctx.translate(x, y + by); ctx.rotate(rot); ctx.scale(sc, sc)
    if alpha < 1: ctx.push_group()
    lw = max(4, h*0.022)
    # body (small robe) + feet
    setc(ctx, INK); ctx.arc(-h*0.13, h*0.86, h*0.075, 0, 2*math.pi); ctx.fill(); ctx.arc(h*0.13, h*0.86, h*0.075, 0, 2*math.pi); ctx.fill()
    ctx.move_to(-h*0.2, h*0.38); ctx.line_to(h*0.2, h*0.38); ctx.line_to(h*0.27, h*0.84); ctx.line_to(-h*0.27, h*0.84); ctx.close_path()
    fill_stroke(ctx, body, INK, lw)
    if hat == 'cleo':
        setc(ctx, hexc('#F2C14E')); ctx.rectangle(-h*0.22, h*0.42, h*0.44, h*0.07); ctx.fill()
    # back layers
    if hat in ('nemes', 'baby'):
        k = 0.8 if hat == 'baby' else 1.0
        ctx.move_to(-h*0.30, -h*0.25); ctx.line_to(h*0.30, -h*0.25); ctx.line_to(h*0.50, h*0.48); ctx.line_to(-h*0.50, h*0.48); ctx.close_path()
        fill_stroke(ctx, hexc('#2F6FD6'), INK, lw)
        ctx.save(); ctx.move_to(-h*0.30, -h*0.25); ctx.line_to(h*0.30, -h*0.25); ctx.line_to(h*0.50, h*0.48); ctx.line_to(-h*0.50, h*0.48); ctx.close_path(); ctx.clip()
        setc(ctx, hexc('#F2C14E'))
        for i in range(-6, 8):
            ctx.rectangle(-h, -h*0.25 + i*h*0.11, 2*h, h*0.05); ctx.fill()
        ctx.restore()
    if hat == 'cleo':
        ctx.move_to(-h*0.44, -h*0.05); ctx.curve_to(-h*0.5, -h*0.6, h*0.5, -h*0.6, h*0.44, -h*0.05)
        ctx.line_to(h*0.47, h*0.42); ctx.line_to(-h*0.47, h*0.42); ctx.close_path()
        fill_stroke(ctx, hexc('#1B1530'), INK, lw)
    # head
    egg_path(ctx, 0, 0, h)
    g = cairo.RadialGradient(-h*0.12, -h*0.18, h*0.05, 0, 0, h*0.62)
    sk = tint or skin
    g.add_color_stop_rgb(0, min(1, sk[0]+0.06), min(1, sk[1]+0.06), min(1, sk[2]+0.06)); g.add_color_stop_rgb(1, sk[0]*0.9, sk[1]*0.88, sk[2]*0.86)
    ctx.set_source(g); ctx.fill_preserve(); setc(ctx, INK); ctx.set_line_width(lw); ctx.stroke()
    # shine
    setc(ctx, (1, 1, 1, 0.45)); ctx.save(); ctx.translate(-h*0.17, -h*0.27); ctx.rotate(-0.5); ctx.scale(1, 1.7); ctx.arc(0, 0, h*0.04, 0, 2*math.pi); ctx.restore(); ctx.fill()
    # hats front
    if hat == 'cleo':
        ctx.move_to(-h*0.40, -h*0.12)
        ctx.curve_to(-h*0.42, -h*0.56, h*0.42, -h*0.56, h*0.40, -h*0.12)
        ctx.line_to(-h*0.40, -h*0.12); ctx.close_path(); fill_stroke(ctx, hexc('#1B1530'), INK, lw)
        # side locks
        ctx.rectangle(-h*0.43, -h*0.14, h*0.10, h*0.52); fill_stroke(ctx, hexc('#1B1530'), INK, lw)
        ctx.rectangle(h*0.33, -h*0.14, h*0.10, h*0.52); fill_stroke(ctx, hexc('#1B1530'), INK, lw)
        # gold band + cobra
        ctx.set_line_width(h*0.045); setc(ctx, hexc('#F2C14E'))
        ctx.arc(0, h*0.05, h*0.42, math.pi*1.18, math.pi*1.82); ctx.stroke()
        setc(ctx, hexc('#F2C14E')); ctx.move_to(0, -h*0.33); ctx.curve_to(-h*0.07, -h*0.42, h*0.07, -h*0.50, 0, -h*0.52)
        ctx.set_line_width(h*0.035); ctx.stroke()
        setc(ctx, hexc('#E63946')); ctx.arc(0, -h*0.36, h*0.035, 0, 2*math.pi); ctx.fill()
    if hat in ('nemes', 'baby'):
        ctx.save(); egg_path(ctx, 0, 0, h); ctx.clip(); ctx.rectangle(-h, -h, 2*h, h*0.73); ctx.clip()
        ctx.rectangle(-h, -h, 2*h, h*0.73); setc(ctx, hexc('#2F6FD6')); ctx.fill()
        setc(ctx, hexc('#F2C14E'))
        for i in range(-6, 6): ctx.rectangle(-h, -h*0.27 - i*h*0.09 - h*0.05, 2*h, h*0.045); ctx.fill()
        ctx.restore()
        ctx.move_to(-h*0.39, -h*0.27); ctx.curve_to(-h*0.1, -h*0.31, h*0.1, -h*0.31, h*0.39, -h*0.27); setc(ctx, INK); ctx.set_line_width(lw); ctx.stroke()
        egg_path(ctx, 0, 0, h); setc(ctx, INK); ctx.set_line_width(lw); ctx.stroke()
        setc(ctx, hexc('#F2C14E')); ctx.arc(0, -h*0.36, h*0.05, 0, 2*math.pi); fill_stroke(ctx, hexc('#F2C14E'), INK, lw*0.7)
    if hat in ('laurel', 'octa'):
        col = hexc('#4CAF50') if hat == 'laurel' else hexc('#7CC242')
        for side in (-1, 1):
            for i in range(6):
                a = math.pi*1.5 + side*(0.25 + i*0.21)
                px, py = h*0.40*math.cos(a), h*0.40*math.sin(a) + h*0.02
                ctx.save(); ctx.translate(px, py); ctx.rotate(a + side*0.9); ctx.scale(1, 0.5)
                ctx.arc(0, 0, h*0.07, 0, 2*math.pi); ctx.restore(); fill_stroke(ctx, col, INK, lw*0.6)
    if hat == 'helmet':
        ctx.move_to(-h*0.40, -h*0.24); ctx.curve_to(-h*0.42, -h*0.66, h*0.42, -h*0.66, h*0.40, -h*0.24); ctx.close_path()
        fill_stroke(ctx, hexc('#C9CED6'), INK, lw)
        ctx.rectangle(-h*0.42, -h*0.29, h*0.84, h*0.07); fill_stroke(ctx, hexc('#F2C14E'), INK, lw*0.8)
        ctx.move_to(-h*0.28, -h*0.52); ctx.curve_to(-h*0.2, -h*0.86, h*0.2, -h*0.86, h*0.28, -h*0.52); ctx.close_path()
        fill_stroke(ctx, hexc('#E63946'), INK, lw)
    if hat == 'crown':
        ctx.move_to(-h*0.22, -h*0.36); ctx.line_to(-h*0.22, -h*0.58); ctx.line_to(-h*0.11, -h*0.46); ctx.line_to(0, -h*0.62)
        ctx.line_to(h*0.11, -h*0.46); ctx.line_to(h*0.22, -h*0.58); ctx.line_to(h*0.22, -h*0.36); ctx.close_path()
        fill_stroke(ctx, hexc('#F2C14E'), INK, lw)
        setc(ctx, hexc('#E63946')); ctx.arc(0, -h*0.43, h*0.03, 0, 2*math.pi); ctx.fill()
    if hat == 'hood':
        ctx.move_to(-h*0.45, h*0.2); ctx.curve_to(-h*0.55, -h*0.75, h*0.55, -h*0.75, h*0.45, h*0.2); ctx.line_to(h*0.34, h*0.2)
        ctx.curve_to(h*0.40, -h*0.48, -h*0.40, -h*0.48, -h*0.34, h*0.2); ctx.close_path()
        fill_stroke(ctx, hexc('#5B3A86'), INK, lw)
    # face
    ex = h*0.14; ey = -h*0.02
    lx, ly = look[0]*h*0.035, look[1]*h*0.03
    blink = ((t + x*0.0071 + y*0.0013) % 3.7) < 0.11
    if expr == 'shock': er = h*0.10
    else: er = h*0.085
    for s in (-1, 1):
        cx = s*ex
        if xeyes:
            setc(ctx, INK); ctx.set_line_width(lw)
            d = h*0.05; ctx.move_to(cx-d, ey-d); ctx.line_to(cx+d, ey+d); ctx.move_to(cx+d, ey-d); ctx.line_to(cx-d, ey+d); ctx.stroke(); continue
        if blink or expr in ('happy',):
            setc(ctx, INK); ctx.set_line_width(lw)
            ctx.arc(cx, ey + (h*0.02 if expr == 'happy' else 0), h*0.06, math.pi*1.1 if expr == 'happy' else 0.1, math.pi*1.9 if expr == 'happy' else math.pi-0.1)
            ctx.stroke(); continue
        ctx.save(); ctx.translate(cx, ey); ctx.scale(0.85, 1.05); ctx.arc(0, 0, er, 0, 2*math.pi); ctx.restore()
        fill_stroke(ctx, (1, 1, 1), INK, lw*0.8)
        setc(ctx, INK); ctx.arc(cx + lx, ey + ly + h*0.01, er*0.52, 0, 2*math.pi); ctx.fill()
        setc(ctx, (1, 1, 1)); ctx.arc(cx + lx + er*0.18, ey + ly - er*0.1, er*0.16, 0, 2*math.pi); ctx.fill()
        if lashes:
            setc(ctx, INK); ctx.set_line_width(lw*1.1)
            ctx.move_to(cx + s*er*0.75, ey - er*0.25); ctx.line_to(cx + s*er*1.55, ey - er*0.75); ctx.stroke()
            ctx.move_to(cx - er*0.8, ey - er*0.9); ctx.curve_to(cx - er*0.3, ey - er*1.35, cx + er*0.3, ey - er*1.35, cx + er*0.85, ey - er*0.85); ctx.stroke()
    # brows
    setc(ctx, INK); ctx.set_line_width(lw*1.2); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if expr == 'angry':
        for s in (-1, 1):
            ctx.move_to(s*h*0.22, ey - h*0.14); ctx.line_to(s*h*0.06, ey - h*0.08); ctx.stroke()
    elif expr in ('sad', 'worried'):
        for s in (-1, 1):
            ctx.move_to(s*h*0.22, ey - h*0.10); ctx.line_to(s*h*0.07, ey - h*0.15); ctx.stroke()
    elif expr == 'smug':
        ctx.move_to(-h*0.22, ey - h*0.13); ctx.line_to(-h*0.07, ey - h*0.12); ctx.stroke()
        ctx.move_to(h*0.07, ey - h*0.15); ctx.line_to(h*0.22, ey - h*0.18); ctx.stroke()
    # blush
    if blush:
        setc(ctx, (1, 0.45, 0.5, 0.35))
        for s in (-1, 1):
            ctx.save(); ctx.translate(s*h*0.24, h*0.1); ctx.scale(1, 0.6); ctx.arc(0, 0, h*0.055, 0, 2*math.pi); ctx.restore(); ctx.fill()
    # mouth
    my = h*0.16
    lip = hexc('#D62F5A') if lashes else INK
    if expr in ('smile', 'happy', 'smug'):
        setc(ctx, lip); ctx.set_line_width(lw*1.1)
        if expr == 'smug': ctx.move_to(-h*0.07, my); ctx.curve_to(-h*0.02, my + h*0.03, h*0.06, my + h*0.02, h*0.1, my - h*0.04); ctx.stroke()
        else: ctx.arc(0, my - h*0.04, h*0.085, 0.35, math.pi - 0.35); ctx.stroke()
    elif expr == 'grin':
        ctx.move_to(-h*0.11, my - h*0.02); ctx.curve_to(-h*0.08, my + h*0.12, h*0.08, my + h*0.12, h*0.11, my - h*0.02); ctx.close_path()
        fill_stroke(ctx, hexc('#7A1F3D'), INK, lw*0.8)
        setc(ctx, (1, 1, 1)); ctx.rectangle(-h*0.08, my - h*0.015, h*0.16, h*0.03); ctx.fill()
    elif expr == 'shock':
        ctx.save(); ctx.translate(0, my + h*0.02); ctx.scale(0.8, 1.15); ctx.arc(0, 0, h*0.055, 0, 2*math.pi); ctx.restore()
        fill_stroke(ctx, hexc('#7A1F3D'), INK, lw*0.8)
    elif expr in ('sad', 'worried', 'angry'):
        setc(ctx, lip); ctx.set_line_width(lw*1.1)
        if expr == 'worried':
            ctx.move_to(-h*0.08, my + h*0.02)
            for i in range(1, 5): ctx.line_to(-h*0.08 + i*h*0.04, my + (h*0.0 if i % 2 else h*0.03))
            ctx.stroke()
        else:
            ctx.arc(0, my + h*0.07, h*0.075, math.pi + 0.45, 2*math.pi - 0.45); ctx.stroke()
    if sweat:
        setc(ctx, hexc('#6EC6FF')); sy = (t*1.2 % 1)
        ctx.move_to(h*0.34, -h*0.18 + sy*h*0.1); ctx.curve_to(h*0.40, -h*0.06 + sy*h*0.1, h*0.30, -h*0.04 + sy*h*0.1, h*0.32, -h*0.12 + sy*h*0.1)
        ctx.close_path(); fill_stroke(ctx, hexc('#6EC6FF'), INK, lw*0.6)
    if crack > 0:
        setc(ctx, INK); ctx.set_line_width(lw*0.9)
        pts = [(0, -h*0.5), (-h*0.05, -h*0.38), (h*0.04, -h*0.30), (-h*0.06, -h*0.2), (h*0.03, -h*0.12)]
        n = max(2, int(len(pts) * clamp(crack)))
        ctx.move_to(*pts[0])
        for p in pts[1:n]: ctx.line_to(*p)
        ctx.stroke()
        if crack > 0.6:
            ctx.move_to(h*0.04, -h*0.30); ctx.line_to(h*0.15, -h*0.33); ctx.line_to(h*0.20, -h*0.27); ctx.stroke()
    if alpha < 1:
        ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.restore()

# ---------- misc props
def pyramid(ctx, x, y, s):
    ctx.move_to(x, y - s); ctx.line_to(x + s*0.95, y); ctx.line_to(x - s*0.95, y); ctx.close_path()
    fill_stroke(ctx, hexc('#F4B942'), INK, 6)
    ctx.move_to(x, y - s); ctx.line_to(x + s*0.95, y); ctx.line_to(x + s*0.2, y); ctx.close_path(); setc(ctx, hexc('#D9902B')); ctx.fill()
    ctx.move_to(x, y - s); ctx.line_to(x + s*0.95, y); ctx.line_to(x - s*0.95, y); ctx.close_path(); setc(ctx, INK); ctx.set_line_width(6); ctx.stroke()

def moon(ctx, x, y, r, t):
    ctx.arc(x, y, r, 0, 2*math.pi); fill_stroke(ctx, hexc('#ECEFF4'), INK, 6)
    for dx, dy, rr in ((-0.3, -0.2, 0.2), (0.3, 0.25, 0.15), (0.1, -0.4, 0.1)):
        ctx.arc(x + dx*r, y + dy*r, rr*r, 0, 2*math.pi); fill_stroke(ctx, hexc('#C7CED9'), INK, 3)
    # flag
    ctx.set_line_width(5); setc(ctx, INK); ctx.move_to(x + r*0.1, y - r*0.95); ctx.line_to(x + r*0.1, y - r*1.6); ctx.stroke()
    ctx.move_to(x + r*0.1, y - r*1.6); ctx.line_to(x + r*0.6 + wob(t, 2, 6), y - r*1.45); ctx.line_to(x + r*0.1, y - r*1.3); ctx.close_path()
    fill_stroke(ctx, hexc('#E63946'), INK, 4)

def palm(ctx, x, y, s, t):
    ctx.set_line_width(s*0.09); setc(ctx, hexc('#8B5A2B')); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, y); ctx.curve_to(x + s*0.1, y - s*0.5, x + s*0.05, y - s*0.8, x + s*0.15, y - s); ctx.stroke()
    for i in range(6):
        a = -math.pi/2 + (i - 2.5)*0.55 + wob(t, 0.5, 0.05, i)
        ctx.save(); ctx.translate(x + s*0.15, y - s); ctx.rotate(a)
        ctx.move_to(0, 0); ctx.curve_to(s*0.2, -s*0.12, s*0.4, -s*0.05, s*0.5, s*0.08); ctx.curve_to(s*0.35, s*0.02, s*0.2, s*0.04, 0, 0)
        ctx.restore(); fill_stroke(ctx, hexc('#2FA84F'), INK, 4)

def waves(ctx, y, t, col, amp=18, wl=180, sp=1.0, alpha=1.0):
    ctx.move_to(0, H)
    for x in range(0, W + 21, 20):
        ctx.line_to(x, y + amp*math.sin(x/wl*2*math.pi + t*sp*2))
    ctx.line_to(W, H); ctx.close_path(); setc(ctx, (*col[:3], alpha)); ctx.fill_preserve()
    setc(ctx, (1, 1, 1, 0.5*alpha)); ctx.set_line_width(5); ctx.stroke()

def heart(ctx, x, y, s, col=hexc('#FF4D7D')):
    ctx.move_to(x, y + s*0.35)
    ctx.curve_to(x - s*0.9, y - s*0.25, x - s*0.45, y - s*0.95, x, y - s*0.45)
    ctx.curve_to(x + s*0.45, y - s*0.95, x + s*0.9, y - s*0.25, x, y + s*0.35)
    ctx.close_path(); fill_stroke(ctx, col, INK, 5)

def arrow(ctx, pts, prog, col, lw=12, dash=None):
    # pts polyline; draw up to prog
    if prog <= 0: return
    L = [0]
    for i in range(1, len(pts)): L.append(L[-1] + math.dist(pts[i-1], pts[i]))
    tot = L[-1] * clamp(prog)
    ctx.set_line_width(lw); setc(ctx, col); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if dash: ctx.set_dash(dash)
    ctx.move_to(*pts[0]); end = pts[0]; ang = 0
    for i in range(1, len(pts)):
        if L[i] <= tot: ctx.line_to(*pts[i]); end = pts[i]; ang = math.atan2(pts[i][1]-pts[i-1][1], pts[i][0]-pts[i-1][0])
        else:
            f = (tot - L[i-1]) / max(1e-6, L[i] - L[i-1]); end = (pts[i-1][0] + f*(pts[i][0]-pts[i-1][0]), pts[i-1][1] + f*(pts[i][1]-pts[i-1][1]))
            ang = math.atan2(pts[i][1]-pts[i-1][1], pts[i][0]-pts[i-1][0]); ctx.line_to(*end); break
    ctx.stroke(); ctx.set_dash([])
    ctx.save(); ctx.translate(*end); ctx.rotate(ang)
    ctx.move_to(lw*1.6, 0); ctx.line_to(-lw*1.2, -lw*1.4); ctx.line_to(-lw*1.2, lw*1.4); ctx.close_path(); fill_stroke(ctx, col, INK, 4)
    ctx.restore()

def confetti(ctx, t, t0, cx, cy, n=40, seed=1):
    if t < t0: return
    r = random.Random(seed); dt = t - t0
    if dt > 2.5: return
    cols = ['#FF4D7D', '#FFD93D', '#3DDC97', '#4DA8FF', '#B07CFF', '#FF8A3D']
    for i in range(n):
        a = r.uniform(0, 2*math.pi); v = r.uniform(400, 1100)
        x = cx + math.cos(a)*v*dt; y = cy + math.sin(a)*v*dt*0.8 + 900*dt*dt
        ctx.save(); ctx.translate(x, y); ctx.rotate(dt*r.uniform(3, 9))
        setc(ctx, (*hexc(cols[i % 6])[:3], clamp(1.6 - dt*0.6))); ctx.rectangle(-9, -5, 18, 10); ctx.fill(); ctx.restore()

def badge(ctx, s, x, y, r, col, sc=1.0, size=None):
    if sc <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    star(ctx, 0, 0, r, 14, 0.86); fill_stroke(ctx, col, INK, 6)
    text(ctx, s, 0, 0, size or r*0.5, (1, 1, 1), stroke=INK, sw=8)
    ctx.restore()

def swords_x(ctx, x, y, s, col=hexc('#C9CED6')):
    for sgn in (-1, 1):
        ctx.save(); ctx.translate(x, y); ctx.rotate(sgn*0.75)
        ctx.rectangle(-s*0.05, -s*0.6, s*0.1, s*0.8); fill_stroke(ctx, col, INK, 5)
        ctx.rectangle(-s*0.2, s*0.18, s*0.4, s*0.07); fill_stroke(ctx, hexc('#F2C14E'), INK, 5)
        ctx.rectangle(-s*0.04, s*0.25, s*0.08, s*0.2); fill_stroke(ctx, hexc('#8B5A2B'), INK, 5)
        ctx.restore()
