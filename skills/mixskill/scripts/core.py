"""mixskill core: PNG loading, host sticker frames, karaoke captions, channel chrome, frame composer."""
from engine import *
import json
from PIL import Image
import numpy as np

def load_png(path, flip=False):
    im = Image.open(path).convert('RGBA')
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    a = np.array(im).astype(np.float32)
    al = a[..., 3:4] / 255.0
    a[..., :3] *= al  # premultiply
    bgra = np.dstack([a[..., 2], a[..., 1], a[..., 0], a[..., 3]]).astype(np.uint8)
    h, w = bgra.shape[:2]
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    buf = np.zeros((h, stride // 4, 4), np.uint8); buf[:, :w] = bgra
    surf = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_ARGB32, w, h, stride)
    return surf

def draw_img(ctx, surf, cx, cy, height, sc=1.0, rot=0.0):
    if sc <= 0.001: return
    w, h = surf.get_width(), surf.get_height(); k = height / h * sc
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(k, k)
    ctx.set_source_surface(surf, -w/2, -h/2); ctx.get_source().set_filter(cairo.FILTER_BEST); ctx.paint(); ctx.restore()

def cartouche_host(ctx, surf, cx, cy, hgt, t, sc=1.0, rot=0.0):
    """Host sticker collaged inside a golden Egyptian cartouche with winged sun disk."""
    if sc <= 0.001: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(sc, sc)
    w = hgt * 0.78; h = hgt
    # wings
    for s in (-1, 1):
        for i in range(5):
            ctx.save(); ctx.scale(s, 1)
            ctx.move_to(w*0.35, -h*0.42 + i*16)
            ctx.curve_to(w*0.7, -h*0.62 + i*22 + wob(t, 0.8, 8), w*0.95 - i*30, -h*0.50 + i*24, w*1.0 - i*40, -h*0.40 + i*22)
            ctx.line_to(w*0.35, -h*0.30 + i*14); ctx.close_path()
            ctx.restore(); fill_stroke(ctx, hexc(['#2F6FD6', '#3DDC97', '#F2C14E', '#E63946', '#2F6FD6'][i]), INK, 5)
    rrect(ctx, -w/2, -h/2, w, h, w*0.48); fill_stroke(ctx, hexc('#F2C14E'), INK, 9)
    rrect(ctx, -w/2 + 22, -h/2 + 22, w - 44, h - 44, w*0.42)
    g = cairo.LinearGradient(0, -h/2, 0, h/2); g.add_color_stop_rgb(0, *hexc('#4DC3FF')[:3]); g.add_color_stop_rgb(1, *hexc('#1D3FA8')[:3])
    ctx.set_source(g); ctx.fill_preserve(); setc(ctx, INK); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); rrect(ctx, -w/2 + 22, -h/2 + 22, w - 44, h - 44, w*0.42); ctx.clip()
    pyramid(ctx, -w*0.22, h*0.42, h*0.32); pyramid(ctx, w*0.25, h*0.45, h*0.24)
    draw_img(ctx, surf, 0, h*0.06, h*0.86)
    ctx.restore()
    # sun disk on top
    ctx.arc(0, -h*0.52, h*0.08, 0, 2*math.pi); fill_stroke(ctx, hexc('#E63946'), INK, 6)
    ctx.restore()

def hieroglyphs(ctx, x, y, s):
    setc(ctx, INK); ctx.set_line_width(5)
    # eye
    ctx.save(); ctx.translate(x - s, y); ctx.scale(1, 0.55); ctx.arc(0, 0, s*0.35, 0, 2*math.pi); ctx.restore(); ctx.stroke()
    ctx.arc(x - s, y, s*0.12, 0, 2*math.pi); ctx.fill()
    # ankh
    ctx.save(); ctx.translate(x, y - s*0.15); ctx.scale(0.8, 1); ctx.arc(0, -s*0.18, s*0.17, 0, 2*math.pi); ctx.restore(); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(x, y + s*0.45); ctx.move_to(x - s*0.25, y + s*0.05); ctx.line_to(x + s*0.25, y + s*0.05); ctx.stroke()
    # bird
    ctx.move_to(x + s*0.65, y + s*0.3); ctx.curve_to(x + s*0.7, y - s*0.2, x + s*1.1, y - s*0.3, x + s*1.2, y - s*0.1)
    ctx.curve_to(x + s*1.4, y, x + s*1.2, y + s*0.3, x + s*0.65, y + s*0.3); ctx.stroke()

def bg_desert(ctx, t, sky1='#FF9A3D', sky2='#FFE08A'):
    grad_bg(ctx, hexc(sky1), hexc(sky2))
    rays(ctx, 540, 700, t, (1, 1, 1), alpha=0.16)
    ctx.arc(540, 700, 170, 0, 2*math.pi); setc(ctx, (1, 0.96, 0.7, 0.9)); ctx.fill()
    ctx.move_to(0, 1250); ctx.curve_to(300, 1150, 700, 1330, 1080, 1200); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    setc(ctx, hexc('#F4C16B')); ctx.fill()
    ctx.move_to(0, 1380); ctx.curve_to(400, 1300, 800, 1420, 1080, 1340); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    setc(ctx, hexc('#E9A84C')); ctx.fill()


def host_frame(ctx, surf, cx, cy, hgt, t, sc=1.0, rot=0.0, rim='#F2C14E', inner=('#4DC3FF', '#1D3FA8'), deco=None):
    """Generic host-sticker frame (rounded badge). deco(ctx, w, h, t) draws theme accessories behind the sticker."""
    if sc <= 0.001: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(sc, sc)
    w = hgt*0.78; h = hgt
    rrect(ctx, -w/2, -h/2, w, h, w*0.2); fill_stroke(ctx, hexc(rim), INK, 9)
    rrect(ctx, -w/2 + 20, -h/2 + 20, w - 40, h - 40, w*0.16)
    g = cairo.LinearGradient(0, -h/2, 0, h/2); g.add_color_stop_rgb(0, *hexc(inner[0])[:3]); g.add_color_stop_rgb(1, *hexc(inner[1])[:3])
    ctx.set_source(g); ctx.fill_preserve(); setc(ctx, INK); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); rrect(ctx, -w/2 + 20, -h/2 + 20, w - 40, h - 40, w*0.16); ctx.clip()
    if deco: deco(ctx, w, h, t)
    draw_img(ctx, surf, 0, h*0.06, h*0.86)
    ctx.restore(); ctx.restore()

WIPE_COLS = ['#FFD93D', '#FF4D7D', '#3DDC97', '#4DA8FF', '#B07CFF', '#FF8A3D']

def build_chunks(WORDS, max_words=3, max_chars=16, gap_break=0.35):
    chunks = []; cur = []
    for i, w in enumerate(WORDS):
        cur.append(i)
        endp = w[0][-1] in '.,?!:'
        gap = (WORDS[i+1][1] - w[2]) if i + 1 < len(WORDS) else 9
        if endp or len(cur) >= max_words or gap > gap_break or sum(len(WORDS[j][0]) for j in cur) > max_chars:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    out = []
    for k, c in enumerate(chunks):
        st = WORDS[c[0]][1]; en = WORDS[chunks[k+1][0]][1] if k + 1 < len(chunks) else WORDS[c[-1]][2] + 0.4
        en = min(en, WORDS[c[-1]][2] + 0.6)
        out.append((st, en, c))
    return out

def captions(ctx, t, WORDS, CHUNKS, y=1640, size0=82, hl='#FF4D7D', hl_text='#FFD93D', upper=True):
    """Karaoke captions: active word pops in a coloured pill. Keep y inside the bottom safe zone."""
    for st, en, c in CHUNKS:
        if st - 0.05 <= t < en:
            words = [(WORDS[i][0].upper() if upper else WORDS[i][0]).strip() for i in c]
            size = size0
            ws = [text_w(ctx, w, size) for w in words]; sp = 46
            tot = sum(ws) + sp*(len(ws) - 1)
            if tot > 980:
                size = int(size*980/tot); ws = [text_w(ctx, w, size) for w in words]; tot = sum(ws) + sp*(len(ws) - 1)
            x = 540 - tot/2
            ent = pop(t, st - 0.05, 0.25)
            for i, w in enumerate(words):
                ws_, we_ = WORDS[c[i]][1], WORDS[c[i]][2]
                active = ws_ - 0.03 <= t < max(we_, ws_ + 0.15)
                cx = x + ws[i]/2
                if active:
                    sc = 1.0 + 0.14*back(lin(t, ws_ - 0.03, ws_ + 0.12))
                    ctx.save(); ctx.translate(cx, y); ctx.scale(sc, sc)
                    rrect(ctx, -ws[i]/2 - 14, -size*0.72, ws[i] + 28, size*1.38, 18); fill_stroke(ctx, hexc(hl), INK, 6)
                    ctx.restore()
                    text(ctx, w, cx, y, size, hexc(hl_text), sc=sc*ent, sw=size*0.18)
                else:
                    text(ctx, w, cx, y, size, (1, 1, 1), sc=ent, sw=size*0.18, alpha=1.0 if t >= we_ else 0.92)
                x += ws[i] + sp
            break

def chrome(ctx, t, channel, voice_end):
    """Channel tag (egg icon + name) top-left and gold progress bar bottom."""
    if t < voice_end:
        ctx.save(); ctx.translate(90, 110)
        egg_path(ctx, 0, 0, 56); fill_stroke(ctx, (1, 0.97, 0.9), INK, 4)
        text(ctx, channel, 46, 0, 30, (1, 1, 1), anchor='l', sw=6)
        ctx.restore()
        setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, 60, 1880, 960, 12, 6); ctx.fill()
        setc(ctx, hexc('#FFD93D')); rrect(ctx, 60, 1880, 960*clamp(t/voice_end), 12, 6); ctx.fill()

def make_frame(SCENES, WORDS, channel, voice_end, wipe=0.32):
    CHUNKS = build_chunks(WORDS)
    def frame(ctx, t):
        for k, (a, b, f) in enumerate(SCENES):
            if a <= t < b or (k == len(SCENES) - 1 and t >= a):
                ctx.save(); f(ctx, t, t - a); ctx.restore()
                if k > 0 and t - a < wipe:   # diagonal colour wipe at every scene start
                    p = eio((t - a)/wipe)
                    setc(ctx, hexc(WIPE_COLS[k % 6])); off = p * (W + H)
                    ctx.move_to(off, 0); ctx.line_to(W + H, 0); ctx.line_to(W + H, H); ctx.line_to(off - H*0.5, H); ctx.close_path(); ctx.fill()
                    setc(ctx, INK); ctx.set_line_width(10); ctx.move_to(off, 0); ctx.line_to(off - H*0.5, H); ctx.stroke()
                break
        chrome(ctx, t, channel, voice_end)
        if t < voice_end: captions(ctx, t, WORDS, CHUNKS)
    return frame
