"""ORNEK PROJE: Egghead History — Cleopatra (2:25, 9:16). Yeni proje = bu dosyanin kopyasi.
Gerekenler (proje klasorunde): words.json (transcribe.py), st_yana.png / st_sana.png (Drive imza sticker'lari).
"""
from core import *
ST_YANA = load_png('st_yana.png')
ST_SANA = load_png('st_sana.png')

# ====================================== SCENES
def s_hook(ctx, t, lt):
    grad_bg(ctx, hexc('#120B3D'), hexc('#5B2A86')); stars(ctx, t)
    p = pop(t, 0.05, 0.5)
    text(ctx, "CLEOPATRA", 540, 330, 130, hexc('#FFD93D'), sc=p, rot=wob(t, 0.4, 0.02))
    text(ctx, "lived closer to...", 540, 450, 54, (1, 1, 1), font=FONT_B, bold=True, sc=pop(t, 0.6))
    y = 1060; x0, x1 = 120, 960
    prog = eo(lin(t, 0.3, 1.6))
    setc(ctx, (1, 1, 1)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y); ctx.line_to(x0 + (x1 - x0)*prog, y); ctx.stroke()
    for xx in range(x0, int(x0 + (x1 - x0)*prog), 60):
        ctx.move_to(xx, y - 12); ctx.line_to(xx, y + 12); ctx.set_line_width(4); ctx.stroke()
    xc = 582
    # moon (1.72)
    pm = pop(t, 1.75)
    if pm > 0:
        ctx.save(); ctx.translate(x1 - 40, y - 150); ctx.scale(pm, pm); moon(ctx, 0, 0, 80, t); ctx.restore()
        label(ctx, "1969", x1 - 40, y + 70, 44, hexc('#4DA8FF'), sc=pm)
    pp = pop(t, 3.65)
    if pp > 0:
        ctx.save(); ctx.translate(x0 + 40, y - 8); ctx.scale(pp, pp); pyramid(ctx, 0, 0, 150); ctx.restore()
        label(ctx, "2560 BC", x0 + 60, y + 70, 44, hexc('#F4B942'), sc=pp)
    pc = pop(t, 0.15, 0.5)
    crack = lin(t, 5.36, 5.9)
    shake = wob(t, 9, 0.06) * (1 if 5.3 < t < 6.4 else 0)
    egg(ctx, xc, y - 200, 250, t, sc=pc, hat='cleo', lashes=True, expr='shock' if t > 5.36 else 'smile', crack=crack, rot=shake, look=(0.6 if t < 3.6 else -0.6, 0))
    label(ctx, "30 BC", xc, y + 70, 44, hexc('#FF4D7D'), sc=pc)
    # gap arcs
    for (a, b, s_, t0, col) in ((x0 + 40, xc, "≈2,500 YEARS", 4.2, '#F4B942'), (xc, x1 - 40, "≈2,000 YEARS", 4.5, '#4DA8FF')):
        pr = eo(lin(t, t0, t0 + 0.6))
        if pr <= 0: continue
        ctx.set_line_width(8); setc(ctx, hexc(col)); ctx.set_dash([18, 14])
        cx = (a + b) / 2; r = (b - a) / 2
        ctx.arc(cx, y + 150, r, 0, math.pi*pr); ctx.stroke(); ctx.set_dash([])
        text(ctx, s_, cx, y + 150 + r*0.55 + 30, 44, hexc(col), sc=pop(t, t0 + 0.3))
    if t > 5.36:
        stamp(ctx, "CRACK!", 540, 610, 84, hexc('#E63946'), sc=pop(t, 5.4), rot=-0.12)

def s_intro(ctx, t, lt):
    grad_bg(ctx, hexc('#FF8A3D'), hexc('#FFD93D')); rays(ctx, 540, 900, t, (1, 1, 1), alpha=0.22); dots(ctx, t)
    text(ctx, "EGGHEAD", 540, 300, 130, hexc('#FFFFFF'), sc=pop(t, 7.3), rot=-0.04)
    text(ctx, "HISTORY", 540, 430, 130, hexc('#2F6FD6'), sc=pop(t, 7.5), rot=0.03)
    # host
    hx = 300 + 0 * t; hy = 1000
    ent = eo(lin(t, 7.25, 7.75))
    move = eio(lin(t, 11.2, 11.8))
    cartouche_host(ctx, ST_YANA, -300 + 600*ent - 60*move, hy + 40*move, 560 - 80*move, t, sc=1.0, rot=-0.06 + wob(t, 0.5, 0.02))
    label(ctx, "THE LAST PHARAOH", 540, 1340, 56, hexc('#E63946'), sc=pop(t, 8.6) * (1 - lin(t, 11.1, 11.3)))
    pc = pop(t, 11.3, 0.45)
    egg(ctx, 790, 960, 380, t, sc=pc, hat='cleo', lashes=True, expr='smug' if t < 12.4 else 'grin', look=(-0.6, 0))
    stamp(ctx, "NOT EGYPTIAN?!", 600, 1330, 70, hexc('#E63946'), sc=pop(t, 12.5), rot=-0.08 + wob(t, 4, 0.02))
    if t > 11.3: label(ctx, "PLOT TWIST", 790, 700, 46, hexc('#B07CFF'), sc=pop(t, 11.5), rot=0.08)

def map_land(ctx, pts, col):
    ctx.move_to(*pts[0])
    for i in range(1, len(pts) - 2, 3): ctx.curve_to(*pts[i], *pts[i+1], *pts[i+2])
    ctx.close_path(); fill_stroke(ctx, col, INK, 6)

def s_ptolemy(ctx, t, lt):
    grad_bg(ctx, hexc('#1FA2D6'), hexc('#0B5FA5')); dots(ctx, t, alpha=0.25)
    # Greece/Macedonia (top)
    map_land(ctx, [(330, 260), (420, 200), (620, 210), (760, 280), (820, 340), (700, 430), (640, 520), (590, 600), (520, 560), (470, 470), (400, 400), (330, 260), (330, 260)], hexc('#8BD17C'))
    # Egypt (bottom)
    map_land(ctx, [(120, 1080), (400, 1040), (700, 1060), (980, 1050), (1000, 1250), (1000, 1430), (980, 1440), (600, 1440), (300, 1440), (120, 1440), (110, 1250), (120, 1080), (120, 1080)], hexc('#F4C16B'))
    # Nile
    ctx.set_line_width(16); setc(ctx, hexc('#2F6FD6')); ctx.move_to(620, 1440); ctx.curve_to(600, 1300, 650, 1200, 600, 1090); ctx.stroke()
    pyramid(ctx, 360, 1300, 90); pyramid(ctx, 470, 1320, 60); palm(ctx, 780, 1360, 150, t)
    label(ctx, "MACEDONIA", 560, 380, 44, hexc('#2FA84F'), sc=pop(t, 18.9))
    label(ctx, "EGYPT", 820, 1390, 50, hexc('#E9A84C'), sc=pop(t, 14.4))
    arrow(ctx, [(560, 450), (700, 700), (620, 1000)], eo(lin(t, 19.2, 20.4)), hexc('#FFD93D'), 16, dash=[30, 20])
    # ptolemy egg traveling
    k = eio(lin(t, 19.2, 20.6))
    ex = 450 + (300 - 450) * k; ey = 560 + (1150 - 560) * k
    egg(ctx, 250 if k > 0.99 else 220 + 30*k, ey - 40, 200, t, sc=pop(t, 17.9), hat='nemes', expr='grin')
    badge(ctx, "69 BC", 860, 640, 110, hexc('#FF4D7D'), sc=pop(t, 16.2), size=50)
    label(ctx, "PTOLEMY DYNASTY", 540, 830, 52, hexc('#B07CFF'), sc=pop(t, 18.0)*(1-lin(t,21.6,21.8)), rot=-0.04)
    if t > 21.8:
        n = int(300 * eo(lin(t, 21.85, 22.8)))
        text(ctx, f"{n} YEARS", 540, 830, 120, hexc('#FFD93D'), sc=pop(t, 21.85))

def s_nolearn(ctx, t, lt):
    grad_bg(ctx, hexc('#6A3093'), hexc('#A044FF')); rays(ctx, 540, 1100, t, (1, 1, 1), alpha=0.10)
    text(ctx, "3 CENTURIES", 540, 290, 96, hexc('#FFD93D'), sc=pop(t, 23.55))
    grey = lin(t, 27.2, 27.6)
    xs = [140, 340, 540, 740, 940]
    for i, x in enumerate(xs):
        hop = abs(wob(t + i*0.2, 1.6, 30)) if 25.6 < t < 26.6 else 0
        egg(ctx, x, 800 - hop, 190, t, sc=pop(t, 23.6 + i*0.12), hat='nemes', expr='smug' if t < 26.3 else 'worried',
            alpha=1 - 0.6*grey, look=(0.3, 0))
        if t < 27.3 and bubble(ctx, x, 560, 150, 80, (0, 1), sc=pop(t, 24.9 + i*0.08) * (1 - grey)):
            text(ctx, "ΓΕΙΑ!", x, 560, 40, INK, font="DejaVu Sans", bold=True, stroke=None, sc=pop(t, 24.9 + i*0.08))
    stamp(ctx, "EGYPTIAN: 0", 540, 1060, 76, hexc('#E63946'), sc=pop(t, 26.25) * (1 - grey), rot=-0.1)
    if t > 27.2:
        ctx.save(); setc(ctx, (1, 1, 0.8, 0.25 * lin(t, 27.2, 27.5)))
        ctx.move_to(440, 0); ctx.line_to(640, 0); ctx.line_to(820, 1500); ctx.line_to(260, 1500); ctx.close_path(); ctx.fill(); ctx.restore()
        dy = (1 - eo(lin(t, 27.2, 27.6))) * -900
        egg(ctx, 540, 1150 + dy, 300, t, hat='cleo', lashes=True, expr='grin')
        if bubble(ctx, 780, 900, 300, 150, (-1, 1), sc=pop(t, 27.6)):
            hieroglyphs(ctx, 760, 900, 70)

LANGS = ["Greek", "Egyptian", "Latin", "Hebrew", "Aramaic", "Ethiopian", "Median", "Parthian", "Syrian", "Arabic", "Troglodyte", "+1"]
def s_langs(ctx, t, lt):
    grad_bg(ctx, hexc('#11998E'), hexc('#7B2FF7')); dots(ctx, t)
    rays(ctx, 540, 900, t, (1, 1, 1), alpha=0.08)
    cx, cy = 540, 930
    brain = t > 36.5
    egg(ctx, cx, cy, 380, t, hat='cleo', lashes=True, expr='happy' if brain else 'smile', sc=pop(t, 28.3))
    phase2 = lin(t, 31.2, 31.6)
    for i, L in enumerate(LANGS):
        t0 = 28.6 + i * 0.17
        a = -math.pi/2 + i * 2*math.pi/12 + t*0.25
        r = 380
        x = cx + r*math.cos(a); y = cy - 40 + r*0.95*math.sin(a)
        sc = pop(t, t0) * (1 - phase2)
        if sc > 0:
            ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
            col = ['#FF4D7D', '#FFD93D', '#3DDC97', '#4DA8FF', '#FF8A3D', '#B07CFF'][i % 6]
            w = text_w(ctx, L, 36) + 40
            rrect(ctx, -w/2, -30, w, 60, 28); fill_stroke(ctx, hexc(col), INK, 5)
            text(ctx, L, 0, 0, 36, INK, font=FONT_B, bold=True, stroke=None)
            ctx.restore()
    badge(ctx, "12", 920, 470, 110, hexc('#FF4D7D'), sc=pop(t, 30.1) * (1 - phase2), size=90)
    if t < 31.4: text(ctx, "LANGUAGES", 540, 310, 84, hexc('#FFD93D'), sc=pop(t, 30.15) * (1 - phase2))
    # subjects
    subs = [("π  MATH", 31.35, '#FFD93D'), ("PHILOSOPHY", 32.0, '#FF8A3D'), ("ASTRONOMY", 32.75, '#4DA8FF')]
    for i, (s_, t0, col) in enumerate(subs):
        label(ctx, s_, 540, 300 + i*110, 52, hexc(col), fg=INK, sc=pop(t, t0) * (1 - lin(t, 33.7, 34.0)), rot=(-1)**i*0.04)
    if 34.2 < t:
        text(ctx, "SUPERPOWER:", 540, 330, 90, hexc('#FFFFFF'), sc=pop(t, 34.3))
        f = pop(t, 35.3) * (1 - lin(t, 36.1, 36.3))
        if f > 0:
            label(ctx, "FACE", 540, 470, 64, hexc('#FF4D7D'), sc=f)
            setc(ctx, hexc('#E63946')); ctx.set_line_width(16)
            ctx.move_to(400, 420); ctx.line_to(680, 520); ctx.stroke()
        if brain:
            pb = pop(t, 36.6)
            ctx.save(); ctx.translate(540, 560); ctx.scale(pb, pb)
            for dx, dy, r in ((-70, 0, 70), (0, -30, 80), (70, 0, 70), (-30, 40, 60), (40, 40, 60)):
                ctx.arc(dx, dy, r, 0, 2*math.pi); fill_stroke(ctx, hexc('#FF8FB1'), INK, 6)
            setc(ctx, INK); ctx.set_line_width(5)
            ctx.move_to(0, -90); ctx.curve_to(-20, -40, 20, 0, 0, 80); ctx.stroke()
            ctx.restore()
            for i in range(6):
                a = i*math.pi/3 + t; sparkle(ctx, 540 + 220*math.cos(a), 560 + 160*math.sin(a), 30, t)
            label(ctx, "BRAIN", 540, 760, 60, hexc('#FFD93D'), fg=INK, sc=pb)

def throne(ctx, x, y, s, col='#F2C14E'):
    rrect(ctx, x - s*0.4, y - s*1.1, s*0.8, s*1.0, s*0.15); fill_stroke(ctx, hexc(col), INK, 6)
    rrect(ctx, x - s*0.5, y - s*0.15, s, s*0.22, s*0.06); fill_stroke(ctx, hexc('#E63946'), INK, 6)
    ctx.rectangle(x - s*0.45, y + s*0.07, s*0.1, s*0.35); fill_stroke(ctx, hexc(col), INK, 6)
    ctx.rectangle(x + s*0.35, y + s*0.07, s*0.1, s*0.35); fill_stroke(ctx, hexc(col), INK, 6)

def s_throne(ctx, t, lt):
    grad_bg(ctx, hexc('#7F2A8A'), hexc('#F0616D')); rays(ctx, 540, 900, t, (1, 1, 1), alpha=0.10); dots(ctx, t)
    ctx.save(); ctx.translate(0, 200)
    throne(ctx, 330, 1000, 340); throne(ctx, 760, 1000, 300)
    egg(ctx, 330, 860, 280, t, hat='cleo', lashes=True, expr='worried' if t > 43.4 else ('shock' if t > 42.2 else 'smile'), look=(0.7, 0), sweat=t > 43.4)
    egg(ctx, 760, 900, 200, t, sc=pop(t, 39.4), hat='crown', expr='grin' if t < 43.4 else 'worried', look=(-0.7, 0), sweat=t > 43.4, body=hexc('#4DA8FF'))
    ctx.restore()
    badge(ctx, "18", 170, 520, 100, hexc('#3DDC97'), sc=pop(t, 37.7) * (1 - lin(t, 41.9, 42.1)), size=80)
    label(ctx, "LITTLE BROTHER", 770, 700, 44, hexc('#4DA8FF'), sc=pop(t, 39.6) * (1 - lin(t, 43.2, 43.4)))
    if 40.4 < t < 43.4:
        ph = pop(t, 40.5); heart(ctx, 545, 1000, 70*ph)
        ctx.arc(545, 890, 34*ph, 0, 2*math.pi); setc(ctx, hexc('#F2C14E')); ctx.set_line_width(12*ph); ctx.stroke()
        stamp(ctx, "HUSBAND?!", 540, 330, 92, hexc('#E63946'), sc=pop(t, 42.25), rot=-0.06)
    if t > 43.3:
        pt = eo(lin(t, 43.3, 43.7))
        y = 1500 - 0*pt
        ctx.save(); ctx.translate(0, (1 - pt)*500 + 200)
        rrect(ctx, 120, 1170, 840, 60, 20); fill_stroke(ctx, hexc('#A0522D'), INK, 6)
        for x in (330, 760):
            ctx.save(); ctx.translate(x, 1160); ctx.scale(1, 0.35); ctx.arc(0, 0, 90, 0, 2*math.pi); ctx.restore(); fill_stroke(ctx, (1, 1, 1), INK, 5)
        ctx.restore()
        text(ctx, "AWKWARD...", 540, 340, 100, hexc('#FFD93D'), sc=pop(t, 43.45), rot=wob(t, 1.5, 0.04))
        # crickets text
        text(ctx, "*cricket* *cricket*", 540, 470, 40, (1, 1, 1), font=FONT_B, bold=True, sc=pop(t, 44.0), alpha=0.85)

def lighthouse(ctx, x, y, s, t):
    ctx.move_to(x - s*0.25, y); ctx.line_to(x + s*0.25, y); ctx.line_to(x + s*0.15, y - s*1.4); ctx.line_to(x - s*0.15, y - s*1.4); ctx.close_path()
    fill_stroke(ctx, hexc('#F7E7C6'), INK, 6)
    rrect(ctx, x - s*0.2, y - s*1.65, s*0.4, s*0.25, 8); fill_stroke(ctx, hexc('#FFD93D'), INK, 6)
    ctx.save(); ctx.translate(x, y - s*1.53); ctx.rotate(t*1.5)
    setc(ctx, (1, 1, 0.6, 0.35)); ctx.move_to(0, 0); ctx.line_to(700, -80); ctx.line_to(700, 80); ctx.close_path(); ctx.fill(); ctx.restore()

def s_kicked(ctx, t, lt):
    grad_bg(ctx, hexc('#2C3E91'), hexc('#41C6D9')); dots(ctx, t, alpha=0.25)
    if t < 48.5:
        rays(ctx, 540, 900, t, (1, 1, 1), alpha=0.1)
        for i, x in enumerate((790, 940)):
            egg(ctx, x, 950, 210, t, sc=pop(t, 45.15 + i*0.15), hat='hood', expr='angry', body=hexc('#5B3A86'), look=(-1, 0))
        k = eo(lin(t, 46.05, 46.7))
        egg(ctx, 380 - 900*k, 930 - 350*math.sin(k*math.pi), 300, t, hat='cleo', lashes=True, expr='shock' if t > 46 else 'smile', rot=-k*6)
        if 46.0 < t < 47.2:
            ctx.save(); ctx.translate(380, 900); ctx.scale(pop(t, 46.05), pop(t, 46.05)); star(ctx, 0, 0, 160, 10, 0.55); fill_stroke(ctx, hexc('#FFD93D'), INK, 6)
            text(ctx, "BOOT!", 0, 0, 60, hexc('#E63946'), stroke=None); ctx.restore()
        label(ctx, "ADVISERS", 860, 680, 48, hexc('#5B3A86'), sc=pop(t, 45.4))
        text(ctx, "PROBLEM.", 540, 340, 110, hexc('#FFD93D'), sc=pop(t, 47.65))
    else:
        lighthouse(ctx, 870, 1120, 380, t)
        ctx.rectangle(0, 1120, W, 400); setc(ctx, hexc('#E9C98A')); ctx.fill()
        waves(ctx, 1330, t, hexc('#1F7DC4'), amp=14)
        egg(ctx, 400, 870, 330, t, sc=pop(t, 48.55), hat='laurel', expr='smug', body=hexc('#D7263D'))
        label(ctx, "JULIUS CAESAR", 400, 600, 54, hexc('#D7263D'), sc=pop(t, 48.7))
        label(ctx, "ALEXANDRIA", 800, 380, 50, hexc('#2F6FD6'), sc=pop(t, 49.5))
        for i in range(4):
            k = eo(lin(t, 51.1 + i*0.12, 51.5 + i*0.12))
            gx = 120 + i*280
            ctx.save(); ctx.translate((1 - k)*(1200 if i % 2 else -1200), 0)
            ctx.set_line_width(10); setc(ctx, hexc('#8B5A2B')); ctx.move_to(gx + 90, 1450); ctx.line_to(gx + 90, 1050); ctx.stroke()
            ctx.move_to(gx + 90, 1010); ctx.line_to(gx + 110, 1060); ctx.line_to(gx + 70, 1060); ctx.close_path(); fill_stroke(ctx, hexc('#C9CED6'), INK, 4)
            egg(ctx, gx, 1250, 200, t, hat='helmet', expr='angry', body=hexc('#8E2C48'), look=(0, 0.5))
            ctx.restore()
        stamp(ctx, "BLOCKED", 540, 1470, 100, hexc('#E63946'), sc=pop(t, 52.35), rot=-0.15)

def carpet_roll(ctx, x, y, r, L, ang, eyes=True, t=0):
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -L/2, -r, L, 2*r, 10); fill_stroke(ctx, hexc('#C0392B'), INK, 6)
    for i in range(6):
        xx = -L/2 + 30 + i*(L - 60)/5
        setc(ctx, hexc('#F2C14E')); ctx.rectangle(xx - 6, -r, 12, 2*r); ctx.fill()
    ctx.save(); ctx.translate(L/2, 0); ctx.scale(0.45, 1); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.restore(); fill_stroke(ctx, hexc('#E74C3C'), INK, 6)
    setc(ctx, INK); ctx.set_line_width(4)
    for k in range(1, 4):
        ctx.save(); ctx.translate(L/2, 0); ctx.rotate(ang); ctx.scale(0.45, 1); ctx.arc(0, 0, r*k/4, 0.5, 5.5); ctx.restore(); ctx.stroke()
    if eyes:
        for s in (-1, 1):
            ctx.arc(L/2 + 2, s*r*0.32 - 5, r*0.16, 0, 2*math.pi); fill_stroke(ctx, (1, 1, 1), INK, 3)
            setc(ctx, INK); ctx.arc(L/2 + 6, s*r*0.32 - 5, r*0.08, 0, 2*math.pi); ctx.fill()
    ctx.restore()

def palace_bg(ctx, t):
    grad_bg(ctx, hexc('#F7B267'), hexc('#F25C54'))
    for i in range(5):
        x = 60 + i*240
        ctx.rectangle(x, 300, 90, 1000); fill_stroke(ctx, hexc('#FFF1D0'), INK, 6)
        rrect(ctx, x - 20, 270, 130, 50, 10); fill_stroke(ctx, hexc('#F2C14E'), INK, 6)
        for k in range(3):
            setc(ctx, hexc('#2F6FD6')); ctx.rectangle(x + 10 + k*25, 360, 12, 900); ctx.fill()
    ctx.rectangle(0, 1300, W, 620); setc(ctx, hexc('#8C3B2B')); ctx.fill()
    for i in range(12):
        setc(ctx, hexc('#A0482F')); ctx.rectangle(i*100 - (t*40 % 100), 1300, 50, 620); ctx.fill()

def s_carpet(ctx, t, lt):
    palace_bg(ctx, t)
    text(ctx, "LEGENDARY", 540, 280, 110, hexc('#FFD93D'), sc=pop(t, 54.25), rot=-0.03)
    text(ctx, "MOVE", 540, 400, 110, hexc('#FFFFFF'), sc=pop(t, 54.8), rot=0.03)
    for i in range(5): sparkle(ctx, 200 + i*170, 200 + (i % 2)*280, 26, t)
    # guards confused
    for i, x in enumerate((200, 880)):
        egg(ctx, x, 1100, 220, t, sc=pop(t, 53.2 + i*0.2), hat='helmet', expr='worried', body=hexc('#8E2C48'), look=(0.6 if i == 0 else -0.6, 0.4))
        if t > 58.5: text(ctx, "?", x + 60, 900, 110, hexc('#FFD93D'), sc=pop(t, 58.6 + i*0.2))
    k = lin(t, 57.1, 62.4)
    cx = -300 + 1500*k
    carpet_roll(ctx, cx, 1370, 95, 440, k*30, eyes=True, t=t)
    if 58.6 < t:
        if bubble(ctx, 540, 640, 420, 120, (0, 1), sc=pop(t, 58.6)):
            text(ctx, "or a LINEN SACK?", 540, 640, 46, INK, font=FONT_B, bold=True, stroke=None)
        label(ctx, "SOURCES ARGUE", 540, 800, 44, hexc('#B07CFF'), sc=pop(t, 59.65))

def s_surprise(ctx, t, lt):
    grad_bg(ctx, hexc('#FF4D7D'), hexc('#FFB347')); rays(ctx, 540, 1000, t, (1, 1, 1), alpha=0.22, speed=0.08)
    confetti(ctx, t, 63.0, 540, 950, 60, seed=3)
    ctx.rectangle(0, 1300, W, 620); setc(ctx, hexc('#8C3B2B')); ctx.fill()
    un = eo(lin(t, 62.9, 63.3))
    rrect(ctx, 140, 1300, 340 + 500*un, 60, 10); fill_stroke(ctx, hexc('#C0392B'), INK, 6)
    ce = pop(t, 63.0, 0.45)
    egg(ctx, 360, 1020 + (1 - ce)*200, 340, t, sc=ce, hat='cleo', lashes=True, expr='grin', rot=wob(t, 1, 0.05))
    text(ctx, "SURPRISE", 540, 300, 120, hexc('#FFFFFF'), sc=pop(t, 63.05), rot=-0.05)
    text(ctx, "DELIVERY!", 540, 430, 110, hexc('#FFD93D'), sc=pop(t, 63.35), rot=0.04)
    egg(ctx, 790, 1000, 300, t, sc=pop(t, 63.2), hat='laurel', expr='shock' if t < 64.4 else 'happy', body=hexc('#D7263D'), look=(-0.7, 0))
    if t > 64.4:
        for i in range(3):
            heart(ctx, 860 + i*50 - 40, 780 - ((t - 64.4)*120 + i*60) % 260, 40)
        label(ctx, "IMPRESSED", 790, 700, 46, hexc('#3DDC97'), fg=INK, sc=pop(t, 64.9)*(1-lin(t,66.3,66.5)))
    if t > 66.0:
        badge(ctx, "WAR WON", 540, 640, 150, hexc('#F2C14E'), sc=pop(t, 66.6), size=44)
    if t > 67.7:
        pb = pop(t, 67.8)
        ctx.save(); ctx.translate(560, 1300); ctx.scale(pb, pb)
        rrect(ctx, -110, -40, 220, 90, 30); fill_stroke(ctx, hexc('#D9A55B'), INK, 6)
        ctx.restore()
        egg(ctx, 560, 1210, 150, t, sc=pb, hat='baby', expr='happy', body=hexc('#FFFFFF'))
        label(ctx, "CAESARION", 560, 1470, 50, hexc('#2F6FD6'), sc=pop(t, 68.95))

def s_ides(ctx, t, lt):
    flash = 1 - lin(t, 73.75, 74.2) if t > 73.7 else 0
    grad_bg(ctx, hexc('#2B1055'), hexc('#7597DE')); dots(ctx, t, alpha=0.2)
    if t < 76.7:
        # calendar
        pc = pop(t, 70.6)
        ctx.save(); ctx.translate(540, 520); ctx.rotate(-0.05); ctx.scale(pc, pc)
        rrect(ctx, -230, -200, 460, 400, 30); fill_stroke(ctx, (1, 1, 1), INK, 8)
        rrect(ctx, -230, -200, 460, 110, 30); fill_stroke(ctx, hexc('#E63946'), INK, 8)
        text(ctx, "MARCH", 0, -145, 64, (1, 1, 1), stroke=None)
        text(ctx, "15", 0, 30, 170, INK, stroke=None)
        text(ctx, "44 BC", 0, 150, 52, hexc('#E63946'), stroke=None)
        ctx.restore()
        cr = lin(t, 73.8, 74.3)
        egg(ctx, 540, 1110, 330, t, sc=pop(t, 70.2), hat='laurel', expr='shock' if t > 73.75 else 'smug', body=hexc('#D7263D'), crack=cr, rot=wob(t, 8, 0.05) if 73.8 < t < 74.6 else 0)
        if t > 73.5:
            k = eo(lin(t, 73.5, 73.8))
            ctx.save(); ctx.translate(1100 - 380*k, 980 - 60*k); ctx.rotate(-2.6)
            ctx.move_to(0, -12); ctx.line_to(180, 0); ctx.line_to(0, 12); ctx.close_path(); fill_stroke(ctx, hexc('#DDE3EA'), INK, 5)
            rrect(ctx, -70, -14, 70, 28, 8); fill_stroke(ctx, hexc('#8B5A2B'), INK, 5)
            rrect(ctx, -10, -34, 20, 68, 6); fill_stroke(ctx, hexc('#F2C14E'), INK, 5)
            ctx.restore()
            stamp(ctx, "SENATE", 270, 1420, 64, hexc('#E63946'), sc=pop(t, 74.4), rot=0.1)
    else:
        k = lin(t, 76.8, 78.1)
        text(ctx, "RUN HOME!", 540, 330, 110, hexc('#FFD93D'), sc=pop(t, 76.85))
        label(ctx, "ROME", 180, 560, 54, hexc('#D7263D'), sc=pop(t, 76.9))
        label(ctx, "EGYPT", 880, 560, 54, hexc('#E9A84C'), sc=pop(t, 77.1))
        arrow(ctx, [(260, 640), (540, 760), (820, 640)], eo(lin(t, 76.9, 77.6)), (1, 1, 1), 12, dash=[26, 18])
        x = 150 + 800*eo(k)
        egg(ctx, x, 1100 + abs(wob(t, 3, 40)), 300, t, hat='cleo', lashes=True, expr='worried', rot=0.15)
        for i in range(4):
            setc(ctx, (1, 1, 1, 0.6)); ctx.set_line_width(10); ctx.move_to(x - 200 - i*30, 1000 + i*60); ctx.line_to(x - 330 - i*30, 1000 + i*60); ctx.stroke()
    if flash > 0: setc(ctx, (1, 0.1, 0.1, 0.55*flash)); ctx.paint()

def barge(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(wob(t, 0.5, 0.03))
    ctx.move_to(-s, -s*0.1); ctx.curve_to(-s*0.8, s*0.35, s*0.8, s*0.35, s, -s*0.1); ctx.line_to(s*1.15, -s*0.35); ctx.line_to(s*0.9, -s*0.12)
    ctx.line_to(-s*0.9, -s*0.12); ctx.line_to(-s*1.15, -s*0.35); ctx.close_path(); fill_stroke(ctx, hexc('#F2C14E'), INK, 7)
    setc(ctx, hexc('#C98E1A')); ctx.rectangle(-s*0.8, -s*0.02, s*1.6, s*0.06); ctx.fill()
    ctx.set_line_width(10); setc(ctx, hexc('#8B5A2B')); ctx.move_to(s*0.1, -s*0.12); ctx.line_to(s*0.1, -s*1.25); ctx.stroke()
    ctx.move_to(s*0.1, -s*1.2); ctx.curve_to(s*0.75 + wob(t, 0.6, 10), -s*1.0, s*0.75 + wob(t, 0.6, 10), -s*0.5, s*0.1, -s*0.3); ctx.close_path()
    fill_stroke(ctx, hexc('#9B4DCA'), INK, 6)
    ctx.restore()

def s_antony(ctx, t, lt):
    grad_bg(ctx, hexc('#00B4DB'), hexc('#0083B0')); dots(ctx, t, alpha=0.25)
    if t < 82.2:
        rays(ctx, 540, 950, t, (1, 1, 1), alpha=0.12)
        # clapperboard ACT II
        pc = pop(t, 78.25) * (1 - lin(t, 79.1, 79.3))
        if pc > 0:
            ctx.save(); ctx.translate(540, 800); ctx.scale(pc, pc)
            rrect(ctx, -260, -120, 520, 300, 20); fill_stroke(ctx, INK, INK, 6)
            ctx.save(); ctx.translate(-260, -120); ctx.rotate(-0.25 * (1 - lin(t, 78.3, 78.6)))
            ctx.rectangle(0, -70, 520, 70); fill_stroke(ctx, (1, 1, 1), INK, 6)
            setc(ctx, INK)
            for i in range(5): ctx.move_to(20 + i*110, -70); ctx.line_to(80 + i*110, -70); ctx.line_to(50 + i*110, 0); ctx.line_to(-10 + i*110, 0); ctx.close_path(); ctx.fill()
            ctx.restore()
            text(ctx, "ACT II", 0, 40, 110, (1, 1, 1), stroke=None)
            ctx.restore()
        if t > 79.15:
            egg(ctx, 540, 930, 380, t, sc=pop(t, 79.2), hat='helmet', expr='smug', body=hexc('#8E2C48'))
            label(ctx, "MARK ANTONY", 540, 560, 66, hexc('#E63946'), sc=pop(t, 79.35))
            badge(ctx, "41 BC", 860, 1250, 110, hexc('#FF8A3D'), sc=pop(t, 80.4), size=46)
    else:
        if t < 84.5:
            map_land(ctx, [(0, 300), (300, 250), (700, 280), (1080, 260), (1080, 500), (1080, 700), (900, 720), (600, 760), (300, 700), (0, 720), (0, 500), (0, 300), (0, 300)], hexc('#8BD17C'))
            label(ctx, "TODAY'S TURKEY", 540, 450, 54, hexc('#2FA84F'), sc=pop(t, 83.1))
            pp = pop(t, 82.3)
            ctx.save(); ctx.translate(560, 760); ctx.scale(pp, pp)
            ctx.move_to(0, 0); ctx.curve_to(-60, -80, -60, -140, 0, -150); ctx.curve_to(60, -140, 60, -80, 0, 0); fill_stroke(ctx, hexc('#E63946'), INK, 6)
            ctx.arc(0, -105, 22, 0, 2*math.pi); fill_stroke(ctx, (1, 1, 1), INK, 4); ctx.restore()
            label(ctx, "TARSUS", 560, 880, 60, hexc('#E63946'), sc=pp)
            egg(ctx, 860, 1150, 260, t, hat='helmet', expr='smile', body=hexc('#8E2C48'), look=(-0.5, -0.5))
        else:
            grad_bg(ctx, hexc('#FFB347'), hexc('#FF5E62')); rays(ctx, 540, 800, t, (1, 0.95, 0.6), alpha=0.22)
            ctx.arc(540, 800, 200, 0, 2*math.pi); setc(ctx, (1, 0.9, 0.5, 0.8)); ctx.fill()
            k = eo(lin(t, 84.55, 86.0))
            bx = -400 + 900*k
            egg(ctx, bx - 170, 1030, 230, t, hat='cleo', lashes=True, expr='smug', body=hexc('#FFFFFF'))
            barge(ctx, bx, 1220, 300, t)
            for i in range(8): sparkle(ctx, bx - 250 + i*70, 1000 + (i % 3)*90, 24, t)
            waves(ctx, 1300, t, hexc('#1F7DC4'), amp=20)
            label(ctx, "GOLDEN BARGE", 540, 330, 66, hexc('#F2C14E'), fg=INK, sc=pop(t, 85.95))
            text(ctx, "GODDESS MODE", 540, 470, 84, (1, 1, 1), sc=pop(t, 87.0), rot=-0.03)

def s_love(ctx, t, lt):
    angry = t > 92.3
    if not angry:
        grad_bg(ctx, hexc('#FF6CAB'), hexc('#7366FF')); rays(ctx, 540, 900, t, (1, 1, 1), alpha=0.15)
        for i in range(10):
            hx = 100 + i*95; hy = 1500 - ((t - 88)*160 + i*137) % 1400
            heart(ctx, hx, hy, 30 + (i % 3)*10, hexc('#FF4D7D'))
        egg(ctx, 340, 980, 300, t, hat='helmet', expr='happy', body=hexc('#8E2C48'), sc=pop(t, 88.2))
        egg(ctx, 740, 980, 300, t, hat='cleo', lashes=True, expr='smug', sc=pop(t, 88.3))
        if t > 88.5:
            heart(ctx, 540, 800, 90*pop(t, 88.6) * (1 + 0.08*math.sin(t*10)))
        text(ctx, "FELL HARD", 540, 320, 120, (1, 1, 1), sc=pop(t, 88.85), rot=-0.04)
        items = [("TWINS", 90.1, '#3DDC97'), ("PARTIES", 90.45, '#FFD93D'), ("ALLIANCES", 91.0, '#4DA8FF')]
        for i, (s_, t0, col) in enumerate(items):
            label(ctx, s_, 220 + i*320, 1380, 48, hexc(col), fg=INK, sc=pop(t, t0), rot=(-1)**i*0.06)
        if t > 90.1:
            egg(ctx, 540, 1180, 120, t, sc=pop(t, 90.15), hat='baby', expr='happy'); egg(ctx, 640, 1180, 120, t, sc=pop(t, 90.3), hat='baby', expr='grin')
    else:
        grad_bg(ctx, hexc('#8E0E00'), hexc('#1F1C18')); rays(ctx, 540, 950, t, (1, 0.3, 0.2), alpha=0.18, speed=0.15)
        g = pop(t, 92.35, 0.5)
        shake = wob(t, 7, 6)
        egg(ctx, 540 + shake, 1000, 520, t, sc=g, hat='octa', expr='angry', tint=hexc('#FF8B7B'), body=hexc('#6C3483'))
        for i, s in enumerate((-1, 1)):
            for k in range(3):
                ph = (t*1.5 + k*0.33) % 1
                setc(ctx, (1, 1, 1, 0.7*(1 - ph))); ctx.arc(540 + s*(170 + ph*60), 700 - ph*180, 30 + ph*40, 0, 2*math.pi); ctx.fill()
        text(ctx, "VERY ANGRY", 540, 320, 110, hexc('#FF4D4D'), sc=pop(t, 92.8), rot=wob(t, 3, 0.03))
        label(ctx, "OCTAVIAN", 540, 470, 72, hexc('#6C3483'), sc=pop(t, 94.45))
        label(ctx, "CAESAR'S HEIR", 540, 1460, 50, hexc('#F2C14E'), fg=INK, sc=pop(t, 95.4))

def ship(ctx, x, y, s, t, col, flame=0.0, sink=0.0):
    ctx.save(); ctx.translate(x, y + sink*200); ctx.rotate(wob(t, 0.6, 0.05, x) + sink*0.4)
    ctx.move_to(-s, -s*0.1); ctx.curve_to(-s*0.7, s*0.4, s*0.7, s*0.4, s, -s*0.1); ctx.close_path(); fill_stroke(ctx, hexc('#8B5A2B'), INK, 6)
    for i in range(5):
        setc(ctx, INK); ctx.set_line_width(5); ctx.move_to(-s*0.6 + i*s*0.3, s*0.1); ctx.line_to(-s*0.7 + i*s*0.3 + wob(t, 1, 10, i), s*0.45); ctx.stroke()
    ctx.set_line_width(8); setc(ctx, INK); ctx.move_to(0, -s*0.1); ctx.line_to(0, -s*1.1); ctx.stroke()
    ctx.rectangle(-s*0.45, -s*1.0, s*0.9, s*0.6); fill_stroke(ctx, hexc(col), INK, 6)
    if flame > 0:
        for i in range(3):
            fx = -s*0.3 + i*s*0.3; fh = s*0.5*flame*(0.8 + 0.3*math.sin(t*12 + i))
            ctx.move_to(fx - s*0.12, -s*0.1); ctx.curve_to(fx - s*0.1, -s*0.1 - fh*0.6, fx, -s*0.1 - fh*0.8, fx, -s*0.1 - fh)
            ctx.curve_to(fx + s*0.05, -s*0.1 - fh*0.6, fx + s*0.12, -s*0.3, fx + s*0.12, -s*0.1); ctx.close_path()
            fill_stroke(ctx, hexc('#FF8A3D'), hexc('#E63946'), 4)
    ctx.restore()

def s_actium(ctx, t, lt):
    grad_bg(ctx, hexc('#3A1C71'), hexc('#FF7E5F')); dots(ctx, t, col=(1, 0.7, 0.4), alpha=0.35)
    badge(ctx, "31 BC", 860, 300, 120, hexc('#E63946'), sc=pop(t, 96.4), size=50)
    text(ctx, "BATTLE OF", 420, 290, 80, (1, 1, 1), sc=pop(t, 98.0))
    text(ctx, "ACTIUM", 420, 400, 110, hexc('#FFD93D'), sc=pop(t, 98.4))
    lose = lin(t, 100.6, 101.7)
    ship(ctx, 260, 1080, 170, t, '#9B4DCA', flame=lin(t, 99.6, 100.6), sink=lose)
    ship(ctx, 420, 1190, 130, t, '#9B4DCA', flame=lin(t, 99.9, 100.9), sink=lose*0.8)
    ship(ctx, 820, 1060, 180, t, '#D7263D')
    ship(ctx, 690, 1200, 130, t, '#D7263D')
    # arrows volley
    for i in range(8):
        ph = ((t*0.9 + i*0.13) % 1)
        ax = 760 - ph*450; ay = 850 - math.sin(ph*math.pi)*260 + i*12
        ctx.save(); ctx.translate(ax, ay); ctx.rotate(math.pi + (ph - 0.5)*1.2)
        setc(ctx, INK); ctx.set_line_width(4); ctx.move_to(-30, 0); ctx.line_to(30, 0); ctx.stroke(); ctx.restore()
    waves(ctx, 1250, t, hexc('#1B4F72'), amp=22, sp=1.5)
    waves(ctx, 1320, t + 1, hexc('#2471A3'), amp=16, sp=2.0)
    label(ctx, "ANTONY + CLEO", 300, 700, 42, hexc('#9B4DCA'), sc=pop(t, 99.6))
    label(ctx, "OCTAVIAN", 800, 700, 42, hexc('#D7263D'), sc=pop(t, 99.9))
    stamp(ctx, "LOST AT SEA", 540, 1480, 80, hexc('#E63946'), sc=pop(t, 100.95), rot=-0.07)

def s_fall(ctx, t, lt):
    if t < 107.2:
        grad_bg(ctx, hexc('#5D4157'), hexc('#A8CABA'))
        map_land(ctx, [(80, 500), (500, 460), (1000, 480), (1000, 900), (1000, 1350), (600, 1380), (80, 1350), (60, 900), (80, 500), (80, 500)], hexc('#E9C98A'))
        label(ctx, "EGYPT", 540, 580, 60, hexc('#E9A84C'), sc=pop(t, 101.9))
        for i in range(5):
            k = eo(lin(t, 102.6 + i*0.1, 104.3 + i*0.1))
            x = -150 + 430*k + i*90; y = 900 + (i % 2)*80 + abs(wob(t, 2.5, 15, i))
            egg(ctx, x, y, 150, t, hat='helmet' if i else 'octa', expr='angry', body=hexc('#D7263D') if i else hexc('#6C3483'), bob=False)
        arrow(ctx, [(120, 760), (420, 760), (600, 860)], eo(lin(t, 102.7, 103.8)), hexc('#E63946'), 14)
        if t > 104.85:
            p = pop(t, 104.9)
            ctx.save(); ctx.translate(760, 1120); ctx.scale(p, p)
            ctx.rectangle(-10, -160, 20, 200); fill_stroke(ctx, hexc('#DDE3EA'), INK, 5)
            ctx.rectangle(-55, 30, 110, 20); fill_stroke(ctx, hexc('#F2C14E'), INK, 5)
            ctx.restore()
            tip = eo(lin(t, 105.3, 106.2))
            egg(ctx, 880, 1210, 200, t, hat='helmet', expr='sad', xeyes=tip > 0.9, body=hexc('#8E2C48'), rot=tip*1.4, bob=False)
            label(ctx, "ANTONY", 880, 1440, 46, hexc('#8E2C48'), sc=p)
    else:
        grad_bg(ctx, hexc('#141E30'), hexc('#4B3B6B')); stars(ctx, t)
        badge(ctx, "AUG 30 BC", 540, 400, 160, hexc('#6C5B9E'), sc=pop(t, 107.3), size=46)
        g = lin(t, 109.4, 110.4)
        egg(ctx, 540, 1000, 360, t, sc=pop(t, 107.25), hat='cleo', lashes=True, expr='sad', alpha=1 - 0.55*g)
        # candle
        ctx.rectangle(240, 1150, 60, 160); fill_stroke(ctx, (1, 1, 0.92), INK, 5)
        fl = 1 + 0.12*math.sin(t*14)
        ctx.save(); ctx.translate(270, 1140); ctx.scale(1, fl)
        ctx.move_to(0, 0); ctx.curve_to(-25, -20, -10, -60, 0, -80); ctx.curve_to(10, -60, 25, -20, 0, 0); ctx.restore(); fill_stroke(ctx, hexc('#FFC94D'), hexc('#FF8A3D'), 4)
        g2 = cairo.RadialGradient(270, 1100, 10, 270, 1100, 260); g2.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.35); g2.add_color_stop_rgba(1, 1, 0.85, 0.4, 0)
        ctx.set_source(g2); ctx.paint()

def snake(ctx, x, y, s, t, sc=1.0):
    if sc <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    pts = []
    for i in range(60):
        u = i/59; a = u*4*math.pi
        pts.append((math.cos(a)*s*(0.9 - 0.5*u), s*0.5 - u*s*1.2 + math.sin(a)*s*0.25))
    for lw, col in ((s*0.24, INK), (s*0.18, hexc('#3DDC97'))):
        ctx.set_line_width(lw); setc(ctx, col); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.stroke()
    hx, hy = pts[-1]
    ctx.save(); ctx.translate(hx, hy - s*0.12 + wob(t, 1.2, 8)); ctx.scale(1.3, 1)
    ctx.arc(0, 0, s*0.16, 0, 2*math.pi); ctx.restore(); fill_stroke(ctx, hexc('#3DDC97'), INK, 6)
    for sgn in (-1, 1):
        ctx.arc(hx + sgn*s*0.08, hy - s*0.17 + wob(t, 1.2, 8), s*0.045, 0, 2*math.pi); fill_stroke(ctx, (1, 1, 1), INK, 3)
        setc(ctx, INK); ctx.arc(hx + sgn*s*0.08, hy - s*0.17 + wob(t, 1.2, 8), s*0.02, 0, 2*math.pi); ctx.fill()
    setc(ctx, hexc('#E63946')); ctx.set_line_width(5); ty = hy - s*0.05 + wob(t, 1.2, 8)
    ctx.move_to(hx, ty); ctx.line_to(hx, ty + s*0.12 + 10*abs(math.sin(t*8))); ctx.stroke()
    ctx.restore()

def s_snake(ctx, t, lt):
    grad_bg(ctx, hexc('#134E5E'), hexc('#71B280')); rays(ctx, 540, 900, t, (1, 1, 1), alpha=0.1); dots(ctx, t)
    snake(ctx, 540, 900, 300, t, sc=pop(t, 110.6))
    text(ctx, "?", 840, 560, 220, hexc('#FFD93D'), sc=pop(t, 111.4), rot=wob(t, 1, 0.1))
    text(ctx, "SNAKE BITE", 540, 320, 100, (1, 1, 1), sc=pop(t, 110.9))
    stamp(ctx, "HISTORIANS: NOT SURE", 540, 1240, 58, hexc('#E63946'), sc=pop(t, 112.75) * (1 - lin(t, 114.1, 114.3)), rot=-0.06)
    if t > 114.2:
        for i, (s_, t0, col) in enumerate((("POISON?", 114.3, '#B07CFF'), ("LEGEND?", 115.6, '#FF8A3D'))):
            p = pop(t, t0)
            x = 300 + i*480
            ctx.save(); ctx.translate(x, 1240); ctx.rotate((-1)**i*0.06); ctx.scale(p, p)
            rrect(ctx, -200, -140, 400, 280, 30); fill_stroke(ctx, (1, 1, 1), INK, 7)
            if i == 0:
                ctx.move_to(-30, -100); ctx.line_to(30, -100); ctx.line_to(30, -60); ctx.curve_to(80, -40, 80, 40, 0, 40); ctx.curve_to(-80, 40, -80, -40, -30, -60); ctx.close_path()
                fill_stroke(ctx, hexc('#B07CFF'), INK, 5)
            else:
                rrect(ctx, -70, -100, 140, 130, 10); fill_stroke(ctx, hexc('#F7E7C6'), INK, 5)
                for k in range(4): setc(ctx, INK); ctx.rectangle(-45, -75 + k*28, 90, 6); ctx.fill()
            text(ctx, s_, 0, 90, 54, hexc(col), stroke=INK, sw=6)
            ctx.restore()

def s_twist(ctx, t, lt):
    grad_bg(ctx, hexc('#F7971E'), hexc('#FFD200')) if t < 123.8 else grad_bg(ctx, hexc('#4568DC'), hexc('#B06AB3'))
    rays(ctx, 540, 900, t, (1, 1, 1), alpha=0.15)
    if t < 123.8:
        text(ctx, "REAL TWIST", 540, 300, 110, hexc('#E63946'), sc=pop(t, 117.4), rot=wob(t, 2, 0.04))
        for i, x in enumerate((240, 540, 840)):
            egg(ctx, x, 960, 230, t, sc=pop(t, 118.45 + i*0.15), hat='laurel', expr='smug', body=hexc('#FFFFFF'), look=(0, 0.8))
            # scroll + quill
            ctx.save(); ctx.translate(x, 1180); rrect(ctx, -100, -40, 200, 80, 20); fill_stroke(ctx, hexc('#F7E7C6'), INK, 5)
            setc(ctx, INK)
            for k in range(3): ctx.rectangle(-70, -22 + k*18, 60 + 70*abs(math.sin(t*3 + i + k)), 5); ctx.fill()
            ctx.save(); ctx.translate(60 + wob(t, 3, 12, i), -50); ctx.rotate(-0.7)
            ctx.move_to(0, 0); ctx.curve_to(20, -60, 40, -120, 10, -160); ctx.curve_to(-10, -110, -10, -50, 0, 0); fill_stroke(ctx, (1, 1, 1), INK, 4)
            ctx.restore(); ctx.restore()
        label(ctx, "WRITTEN BY ROMANS", 540, 640, 58, hexc('#D7263D'), sc=pop(t, 120.2))
        stamp(ctx, "HER ENEMIES", 540, 1400, 80, hexc('#E63946'), sc=pop(t, 121.25), rot=0.06)
        label(ctx, "CENTURIES LATER", 540, 470, 52, hexc('#2F6FD6'), sc=pop(t, 122.3), rot=-0.04)
    else:
        egg(ctx, 540, 980, 420, t, hat='cleo', lashes=True, expr='smug' if t < 127.5 else 'grin', sc=pop(t, 123.85))
        s1 = pop(t, 124.55)
        label(ctx, "SEDUCTRESS", 540, 560, 70, hexc('#FF4D7D'), sc=s1, rot=-0.08)
        if t > 125.4:
            k = eo(lin(t, 125.4, 125.8))
            setc(ctx, hexc('#E63946')); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(300, 600); ctx.line_to(300 + 480*k, 520); ctx.stroke()
        label(ctx, "OUT-THOUGHT ROME", 540, 1400, 64, hexc('#F2C14E'), fg=INK, sc=pop(t, 127.55), rot=0.04)
        badge(ctx, "20 YRS", 860, 330, 120, hexc('#3DDC97'), sc=pop(t, 128.65), size=48)
        if t > 127.5:
            for i in range(6): sparkle(ctx, 540 + 330*math.cos(i + t), 980 + 330*math.sin(i + t), 30, t)

def s_end(ctx, t, lt):
    grad_bg(ctx, hexc('#ED4264'), hexc('#FFEDBC')) if t < 133.4 else grad_bg(ctx, hexc('#8E0E00'), hexc('#F2994A'))
    rays(ctx, 540, 700, t, (1, 1, 1), alpha=0.12)
    if t < 133.4:
        fade = lin(t, 132.7, 133.2)
        for i in range(7):
            d = 6 - i
            s = 120 + i*35; x = 110 + i*128; y = 820 + i*40
            last = i == 6
            egg(ctx, x, y, s, t, sc=pop(t, 130.2 + i*0.08), hat='cleo' if last else 'nemes', lashes=last, expr='smile',
                alpha=1 - (0.75*fade if not last else 0))
        n = int(3000 * eo(lin(t, 130.85, 131.7)))
        text(ctx, f"{n:,} YEARS".replace(',', ','), 540, 320, 110, (1, 1, 1), sc=pop(t, 130.85))
        text(ctx, "OF PHARAOHS", 540, 450, 70, hexc('#FFD93D'), sc=pop(t, 131.9))
        stamp(ctx, "THE END", 540, 1350, 90, hexc('#2B1A3A'), sc=pop(t, 132.85), rot=-0.08)
    else:
        map_land(ctx, [(80, 700), (500, 660), (1000, 680), (1000, 1000), (1000, 1350), (600, 1380), (80, 1350), (60, 1000), (80, 700), (80, 700)], hexc('#E9C98A'))
        pyramid(ctx, 330, 1250, 160); pyramid(ctx, 560, 1270, 110)
        k = eo(lin(t, 133.5, 134.0))
        # roman banner drops
        ctx.save(); ctx.translate(780, -700 + 1500*k)
        ctx.set_line_width(12); setc(ctx, hexc('#8B5A2B')); ctx.move_to(0, -300); ctx.line_to(0, 350); ctx.stroke()
        ctx.move_to(-150, -260); ctx.line_to(150, -260); ctx.line_to(150, 120); ctx.line_to(0, 70); ctx.line_to(-150, 120); ctx.close_path(); fill_stroke(ctx, hexc('#D7263D'), INK, 7)
        text(ctx, "SPQR", 0, -90, 74, hexc('#F2C14E'), stroke=INK, sw=6)
        ctx.arc(0, -300, 28, 0, 2*math.pi); fill_stroke(ctx, hexc('#F2C14E'), INK, 6)
        ctx.restore()
        label(ctx, "ROMAN PROVINCE", 540, 330, 72, hexc('#D7263D'), sc=pop(t, 134.3))

def s_question(ctx, t, lt):
    # split screen
    setc(ctx, hexc('#FF4D7D')); ctx.rectangle(0, 0, W/2, H); ctx.fill()
    setc(ctx, hexc('#1FB5A3')); ctx.rectangle(W/2, 0, W/2, H); ctx.fill()
    rays(ctx, 540, 900, t, (1, 1, 1), alpha=0.1)
    setc(ctx, INK); ctx.set_line_width(10); ctx.move_to(540, 0); ctx.line_to(540, H); ctx.stroke()
    pl = pop(t, 137.3); pr = pop(t, 138.7)
    heart(ctx, 270, 520, 140*pl)
    if pr > 0:
        ctx.save(); ctx.translate(810, 500); ctx.scale(pr, pr)
        for dx, dy, r in ((-55, 0, 55), (0, -25, 65), (55, 0, 55), (-25, 35, 50), (30, 35, 50)):
            ctx.arc(dx, dy, r, 0, 2*math.pi); fill_stroke(ctx, hexc('#FF8FB1'), INK, 6)
        ctx.restore()
    text(ctx, "FEMME", 270, 760, 86, (1, 1, 1), sc=pl); text(ctx, "FATALE?", 270, 860, 86, (1, 1, 1), sc=pl)
    text(ctx, "SMARTEST", 810, 760, 74, (1, 1, 1), sc=pr); text(ctx, "IN THE ROOM?", 810, 860, 60, (1, 1, 1), sc=pr)
    side = 0 if t < 138.3 else 1
    x = 540 + (-1 if side == 0 else 1)*120*eio(lin(t, 137.3, 137.6) if side == 0 else lin(t, 138.3, 138.6))
    egg(ctx, x, 1180, 320, t, sc=pop(t, 135.6), hat='cleo', lashes=True, expr='smug', look=(-1 if side == 0 else 1, 0))
    text(ctx, "VS", 540, 400, 90, hexc('#FFD93D'), sc=pop(t, 136.4), rot=wob(t, 1, 0.08))
    if t > 140.6:
        if bubble(ctx, 540, 1440, 640, 130, (0, 1), sc=pop(t, 140.7)):
            text(ctx, "COMMENT BELOW!", 540, 1440, 60, INK, stroke=None, sc=pop(t, 140.7))

def s_outro(ctx, t, lt):
    grad_bg(ctx, hexc('#FF8A3D'), hexc('#FF4D7D')); rays(ctx, 540, 850, t, (1, 1, 1), alpha=0.2, speed=0.08); dots(ctx, t)
    confetti(ctx, t, 142.5, 540, 700, 50, seed=9)
    cartouche_host(ctx, ST_SANA, 540, 850, 720, t, sc=pop(t, 142.45, 0.5), rot=wob(t, 0.6, 0.03))
    text(ctx, "EGGHEAD HISTORY", 540, 290, 84, (1, 1, 1), sc=pop(t, 142.6))
    p = pop(t, 143.0)
    if p > 0:
        ctx.save(); ctx.translate(540, 1420); ctx.scale(p*(1 + 0.04*math.sin(t*8)), p*(1 + 0.04*math.sin(t*8)))
        rrect(ctx, -330, -75, 660, 150, 75); fill_stroke(ctx, hexc('#E63946'), INK, 8)
        text(ctx, "SUBSCRIBE", 30, 0, 72, (1, 1, 1), stroke=None)
        # bell
        ctx.move_to(-270, 30); ctx.curve_to(-270, -60, -190, -60, -190, 30); ctx.close_path(); fill_stroke(ctx, hexc('#FFD93D'), INK, 5)
        ctx.restore()
    egg(ctx, 170, 1650, 180, t, sc=pop(t, 143.3), hat='cleo', lashes=True, expr='grin', rot=-0.15)
    egg(ctx, 910, 1650, 180, t, sc=pop(t, 143.45), hat='laurel', expr='happy', body=hexc('#D7263D'), rot=0.15)
    text(ctx, "for more cracked history", 540, 1560, 44, (1, 1, 1), font=FONT_B, bold=True, sc=pop(t, 143.6))

SCENES = [
    (0.0, 7.2, s_hook), (7.2, 14.1, s_intro), (14.1, 23.4, s_ptolemy), (23.4, 28.3, s_nolearn),
    (28.3, 37.4, s_langs), (37.4, 45.0, s_throne), (45.0, 53.0, s_kicked), (53.0, 62.85, s_carpet),
    (62.85, 70.0, s_surprise), (70.0, 78.1, s_ides), (78.1, 88.2, s_antony), (88.2, 96.2, s_love),
    (96.2, 101.8, s_actium), (101.8, 110.5, s_fall), (110.5, 116.6, s_snake), (116.6, 130.0, s_twist),
    (130.0, 135.4, s_end), (135.4, 142.45, s_question), (142.45, 145.6, s_outro),
]
TOTAL = 145.6
VOICE_END = 142.4
CHANNEL = 'EGGHEAD HISTORY'
WORDS = json.load(open('words.json'))
frame = make_frame(SCENES, WORDS, CHANNEL, VOICE_END)

