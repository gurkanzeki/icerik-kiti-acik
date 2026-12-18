"""kolaj — çok katmanlı eskimiş kâğıt kolaj modu (vox_engine üstüne).

Görünüm: en altta tam ekran eskimiş gazete sayfası (taban), üstünde yırtık kenarlı
"fotoğraf kartları" içinde oynayan AI klipleri, yeşil perdeden kesilmiş 3D kâğıt
objeler/insanlar, bantlı kâğıt etiketler; yırtılarak açılan pencereler, sayfa yırtma
geçişleri, gren + vinyet. Altyazı: kalın beyaz, siyah kontur, aktif kelime yeşil.

Spec (vox_engine Block'larına ek):
    blocks[i].card = dict(kind="slide_l|slide_r|slide_b|drop|reveal", cx, cy, w, h, rot, seed)
    blocks[i].draw(fr, lt, T)  -> props + etiketler (kartın ÜSTÜNE)
    spec["pages"] = [(başlangıç_blok_idx, "taban.png"), ...]   # bölüm bölüm taban sayfa
    spec["masthead"] = {blok_idx: ("Başlık", "alt satır")}       # tabana basılan gazete adı
Komutlar: python3 spec.py still t...  |  python3 spec.py render out.mp4
"""
import sys, os, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import vox_engine as V
from vox_engine import (W, H, FPS, K, P, clamp, prog, ease_out_back, ease_out_cubic, Times, tr_upper,
                        INK, BLOOD, BONE, WHITE, SEPIA, mix_audio, punch_env, clip_len)

EX = "/usr/share/fonts/truetype/extra/"
ANTON, FRAK, ELITE = EX + "Anton-Regular.ttf", EX + "UnifrakturMaguntia-Book.ttf", EX + "SpecialElite-Regular.ttf"
LIME = (178, 255, 48, 255)
_f = {}
def FX(path, size):
    k = (path, size)
    if k not in _f: _f[k] = ImageFont.truetype(path, P(size))
    return _f[k]

_c = {}
# ---------------------------------------------------------------- kâğıt dokusu
def paper_tex(w, h, base=(232, 219, 190), seed=3):
    k = ("tex", w, h, base, seed)
    if k in _c: return _c[k]
    rng = np.random.default_rng(seed)
    lo = rng.standard_normal((max(2, h // 40), max(2, w // 40))).astype(np.float32)
    lo = np.asarray(Image.fromarray(((lo - lo.min()) / (np.ptp(lo) + 1e-6) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    hi = rng.standard_normal((h, w)).astype(np.float32)
    v = (lo - 0.5) * 26 + hi * 5
    arr = np.clip(np.array(base, np.float32)[None, None] + v[..., None] * np.array([1, 0.95, 0.85]), 0, 255)
    sp = rng.random((h, w)) > 0.9993
    arr[sp] *= 0.55
    im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA"); _c[k] = im
    return im

def torn_mask(w, h, seed=1, amp=9, step=7):
    """Yırtık kenarlı maske (L). amp: diş derinliği (piksel)."""
    k = ("tm", w, h, seed, amp)
    if k in _c: return _c[k]
    rng = random.Random(seed); S = 2
    def edge(n):
        v, out = 0.0, []
        for _ in range(n):
            v = 0.6 * v + rng.uniform(-1, 1); out.append(v * amp * 0.55 + rng.uniform(-amp, amp) * 0.25)
        return out
    pts = []
    nx, ny = max(2, w // step), max(2, h // step)
    for i, o in enumerate(edge(nx)): pts.append((i * w / nx, amp + o))
    for i, o in enumerate(edge(ny)): pts.append((w - amp + o, i * h / ny))
    for i, o in enumerate(edge(nx)): pts.append((w - i * w / nx, h - amp + o))
    for i, o in enumerate(edge(ny)): pts.append((amp + o, h - i * h / ny))
    m = Image.new("L", (w * S, h * S), 0)
    ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in pts], fill=255)
    m = m.resize((w, h), Image.LANCZOS); _c[k] = m
    return m

def shadowed(im, off=(9, 13), blur=11, op=0.5):
    # NOT: id(im) ile önbellekleme YAPMA, çöp toplanan nesnenin id'si yeniden kullanılıp yanlış görüntü döner
    pad = blur * 3
    out = Image.new("RGBA", (im.width + 2 * pad + abs(off[0]), im.height + 2 * pad + abs(off[1])), (0, 0, 0, 0))
    a = im.getchannel("A").point(lambda v: int(v * op))
    sh = Image.new("RGBA", im.size, (20, 12, 6, 255)); sh.putalpha(a)
    out.alpha_composite(sh, (pad + off[0], pad + off[1]))
    out = out.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(im, (pad, pad))
    return out

# ---------------------------------------------------------------- kartlar ve etiketler
def card_frame(w, h, seed):
    """Yırtık kâğıt çerçeve (beyazımsı kenarlı) + iç pencere maskesi."""
    k = ("cf", w, h, seed)
    if k in _c: return _c[k]
    outer = torn_mask(w, h, seed, amp=P(7))
    b = P(13)
    inner = Image.new("L", (w, h), 0); inner.paste(torn_mask(w - 2 * b, h - 2 * b, seed + 50, amp=P(4)), (b, b))
    paper = paper_tex(w, h, (238, 229, 205), seed); fr = paper.copy(); fr.putalpha(outer)
    _c[k] = (fr, inner)
    return fr, inner

def card_image(content, w, h, seed, reveal=1.0):
    """content (RGB/RGBA) -> yırtık çerçeveli kart. reveal<1: yırtık pencere ortadan büyüyerek açılır."""
    fr, inner = card_frame(w, h, seed)
    c = content.convert("RGB"); cw, ch = c.size; s = max(w / cw, h / ch)
    c = c.resize((int(cw * s) + 1, int(ch * s) + 1), Image.BILINEAR)
    c = c.crop(((c.width - w) // 2, (c.height - h) // 2, (c.width - w) // 2 + w, (c.height - h) // 2 + h))
    out = fr.copy()
    m = inner
    if reveal < 1.0:
        rw, rh = max(2, int(w * reveal)), max(2, int(h * reveal))
        mm = Image.new("L", (w, h), 0); mm.paste(torn_mask(rw, rh, seed + 9, amp=P(10)), ((w - rw) // 2, (h - rh) // 2))
        m = ImageChops.multiply(m, mm)
        rim = mm.filter(ImageFilter.MaxFilter(9)); out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        pp = paper_tex(w, h, (240, 232, 210), seed + 1).copy(); pp.putalpha(rim); out.alpha_composite(pp)
    cr = c.convert("RGBA"); cr.putalpha(m); out.alpha_composite(cr)
    return out

def tag(text, size=40, fg=INK, paper=(236, 226, 200), tape=True, font=ANTON, seed=None):
    """Bantlı yırtık kâğıt etiket (referanstaki 'NO PROOF' gibi)."""
    k = ("tag", text, size, fg, paper, tape, font)
    if k in _c: return _c[k]
    f = FX(font, size); bb = f.getbbox(text); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    px, py = P(size * 0.42), P(size * 0.30); w, h = tw + 2 * px, th + 2 * py
    sd = seed if seed is not None else (sum(map(ord, text)) % 97)
    im = paper_tex(w, h, paper[:3], sd).copy(); im.putalpha(torn_mask(w, h, sd, amp=P(4), step=P(5)))
    ImageDraw.Draw(im).text((px - bb[0], py - bb[1]), text, font=f, fill=fg)
    if tape:
        tw2, th2 = int(w * 0.32) + P(30), P(26)
        t = Image.new("RGBA", (tw2, th2), (246, 238, 214, 150))
        t.putalpha(ImageChops.multiply(t.getchannel("A"), torn_mask(tw2, th2, sd + 3, amp=P(3), step=P(4))))
        t = t.rotate(random.Random(sd).uniform(-8, 8), expand=True, resample=Image.BICUBIC)
        big = Image.new("RGBA", (w, h + t.height // 2), (0, 0, 0, 0)); big.alpha_composite(im, (0, t.height // 2))
        big.alpha_composite(t, ((w - t.width) // 2, 0)); im = big
    im = shadowed(im, (P(4), P(6)), P(5), 0.45); im._kind = "tag"; im._text = text; im._font = font; _c[k] = im
    return im

def prop(path, height):
    """Yeşil perdeden kesilmiş obje PNG'si (bkz. chroma_cut), tasarım yüksekliği 'height'e ölçekli + gölge."""
    k = ("prop", path, height)
    if k in _c: return _c[k]
    im = Image.open(path).convert("RGBA"); s = P(height) / im.height
    im = im.resize((max(1, int(im.width * s)), P(height)), Image.LANCZOS)
    im = shadowed(im, (P(10), P(16)), P(12), 0.55); _c[k] = im
    return im

def chroma_cut(src, dst, thr=28, soft=55, keep_top=1.0, crop=True):
    """Yeşil perde (#00FF00) temizleme: alfa + yeşil taşma giderme + sıkı kırpma."""
    a = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
    a = a[: int(a.shape[0] * keep_top)]               # zemin kalmışsa alt kısmı at
    r, g, b = a[..., 0], a[..., 1], a[..., 2]; mx = np.maximum(r, b); d = g - mx
    al = np.clip(1 - (d - thr) / soft, 0, 1)
    a[..., 1] = np.minimum(g, np.maximum(r, b * 1.05))   # yeşil yansımayı sil (sepya: g <= r)
    A = Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    im = Image.fromarray(a.astype(np.uint8)).convert("RGBA"); im.putalpha(A)
    bb = A.point(lambda v: 255 if v > 40 else 0).getbbox()
    if bb and crop: im = im.crop(bb)
    im.save(dst)

# ---------------------------------------------------------------- 3D kâğıt objeler
def _grade(im):
    """Objeyi sahnenin sepya tonuna yaklaştır (fazla doygun/temiz duranı eskit)."""
    a = np.asarray(im).astype(np.float32); rgb = a[..., :3]
    lum = rgb @ np.array([0.299, 0.587, 0.114], np.float32)
    sep = np.stack([lum * 1.07 + 8, lum * 0.95 + 4, lum * 0.78], -1)
    rgb = rgb * 0.8 + sep * 0.2; rgb = (rgb - 128) * 0.94 + 124
    a[..., :3] = np.clip(rgb, 0, 255); return Image.fromarray(a.astype(np.uint8), "RGBA")

class Prop:
    """3D kâğıt obje. src: kesilmiş PNG ya da kare klasörü (chroma_video çıktısı, döngülü video obje).
    Gerçekçilik: renk eşleme, zemin (temas) gölgesi, sürekli hafif salınım/nefes; video objede gerçek hareket."""
    def __init__(self, src, height, fps=15, loop=True, sway=1.0, name=None, walk=False):
        self.src, self.h, self.fps, self.loop, self.sway, self.walk = src, height, fps, loop, sway, walk
        self.name = name or os.path.basename(src.rstrip("/")); self._fr = None; self._sh = {}
    def _load(self):
        if self._fr is not None: return
        files = sorted(os.path.join(self.src, f) for f in os.listdir(self.src) if f.endswith(".png")) if os.path.isdir(self.src) else [self.src]
        out = []
        for f in files:
            im = Image.open(f).convert("RGBA"); s = P(self.h) / im.height
            out.append(_grade(im.resize((max(1, int(im.width * s)), P(self.h)), Image.LANCZOS)))
        self._fr = out
    def frame(self, t):
        self._load(); n = len(self._fr)
        i = int(t * self.fps) % n if self.loop else min(n - 1, int(t * self.fps))
        return i, self._fr[i]
    def ground(self, w):
        k = w // 8
        if k not in self._sh:
            ew, eh = int(w * 0.85), max(6, int(w * 0.13)); m = P(30)
            g = Image.new("RGBA", (ew + 2 * m, eh + 2 * m), (0, 0, 0, 0))
            ImageDraw.Draw(g).ellipse([m, m, m + ew, m + eh], fill=(18, 10, 4, 170))
            self._sh[k] = g.filter(ImageFilter.GaussianBlur(P(12)))
        return self._sh[k]

def prop(path, height, **kw):
    k = ("prop", path, height)
    if k not in _c: _c[k] = Prop(path, height, **kw)
    return _c[k]

def _coeffs(dst, src):
    A = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y])
    return np.linalg.solve(np.array(A, float), np.array(src, float).reshape(8)).tolist()

def persp_y(im, ang, k=0.32):
    """Y ekseni etrafında perspektifli 3D dönüş (ang radyan; 0 = karşıdan)."""
    if abs(ang) < 1e-3: return im
    w, h = im.size; c, s_ = math.cos(ang), math.sin(ang); nw = max(2, int(w * abs(c)))
    hl, hr = h * (1 + k * s_), h * (1 - k * s_); H2 = int(max(hl, hr)) + 1
    dst = [(0, (H2 - hl) / 2), (nw, (H2 - hr) / 2), (nw, (H2 + hr) / 2), (0, (H2 + hl) / 2)]
    src = [(0, 0), (w, 0), (w, h), (0, h)] if c >= 0 else [(w, 0), (0, 0), (0, h), (w, h)]
    out = im.transform((nw, H2), Image.PERSPECTIVE, _coeffs(dst, src), Image.BICUBIC)
    if c < 0:   # arka yüz: kâğıdın arkası, koyu
        out = Image.blend(out, Image.new("RGBA", out.size, (200, 185, 150, 0)), 0.0)
        a = out.getchannel("A"); out = Image.new("RGBA", out.size, (196, 180, 146, 255)); out.putalpha(a)
    # dönerken uzak kenar kararır
    shade = Image.linear_gradient("L").rotate(90 if s_ > 0 else -90).resize(out.size)
    dark = Image.new("RGBA", out.size, (0, 0, 0, 0)); dark.putalpha(ImageChops.multiply(shade.point(lambda v: int(v * 0.45 * abs(s_))), out.getchannel("A")))
    out = out.copy(); out.alpha_composite(dark); return out

def chroma_video(mp4, outdir, fps=15, keep_top=1.0, thr=28, soft=55):
    """Yeşil perde önündeki obje videosunu şeffaf PNG karelerine çevirir (ortak kırpma kutusuyla)."""
    os.makedirs(outdir, exist_ok=True); tmp = outdir + "/_raw"; os.makedirs(tmp, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", f"fps={fps}", tmp + "/%04d.png"], check=True)
    files = sorted(os.listdir(tmp)); ims, box = [], None
    for f in files:
        chroma_cut(os.path.join(tmp, f), os.path.join(tmp, "c_" + f), thr, soft, keep_top, crop=False)
        im = Image.open(os.path.join(tmp, "c_" + f)); ims.append(im)
        bb = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
        if bb: box = bb if box is None else (min(box[0], bb[0]), min(box[1], bb[1]), max(box[2], bb[2]), max(box[3], bb[3]))
    for i, im in enumerate(ims): im.crop(box).save(f"{outdir}/{i:04d}.png")
    subprocess.run(["rm", "-rf", tmp])

# ---------------------------------------------------------------- animasyon (+ otomatik SFX kaydı)
AUDIT = None          # liste olduğunda anim() çizmez, (t0, tür, nesne) kaydeder -> auto_sfx
def anim(fr, im, cx, cy, t, t0, kind="pop", rot=0.0, dur=None, out=None, outdur=0.3, scale=1.0, drift=1.0, seed=0):
    if im is None: return
    if AUDIT is not None: AUDIT.append((t0, kind, im, out)); return
    if t < t0: return
    isprop = isinstance(im, Prop)
    if dur is None: dur = {"fall": 0.75, "flip": 0.6, "rise": 0.6}.get(kind, 0.5)
    p = prog(t, t0, dur); x, y, sx, sy, a, r, ang, lift = cx, cy, scale, scale, 1.0, rot, 0.0, 0.0
    if kind == "pop":
        e = ease_out_back(p); sx *= e; sy *= e
    elif kind == "drop":                         # masaya düşer: büyükten oturur
        e = ease_out_cubic(p); sx *= 1 + 0.35 * (1 - e); sy = sx; a = clamp(p * 3); r += (1 - e) * 6
    elif kind == "fall":                         # yukarıdan düşer, ezilir, seker (yerçekimi)
        if p < 0.55:
            q = p / 0.55; lift = 820 * (1 - q * q); sy *= 1 + 0.10 * q; sx *= 1 - 0.05 * q
        else:
            q = (p - 0.55) / 0.45; b = math.sin(q * math.pi) * math.exp(-q * 2.5)
            sq = math.exp(-q * 6) * math.cos(q * 12) * 0.13
            lift = 55 * max(0.0, b); sy *= 1 - sq; sx *= 1 + sq * 0.8
    elif kind == "rise":                         # aşağıdan esneyerek kalkar
        e = ease_out_back(p, 1.6); y += 600 * (1 - e); sy *= 1 + 0.12 * (1 - p); sx *= 1 - 0.06 * (1 - p)
    elif kind == "flip":                         # Y ekseninde 3D dönerek gelir
        e = ease_out_back(p, 1.5); ang = (1 - e) * math.pi * 0.9; a = clamp(p * 4)
    elif kind.startswith("slide"):
        e = ease_out_back(p, 1.3); d = {"slide_l": (-900, 0), "slide_r": (900, 0), "slide_b": (0, 1100), "slide_t": (0, -900)}[kind]
        x += d[0] * (1 - e); y += d[1] * (1 - e); r += (1 - e) * (-12 if d[0] <= 0 else 12)
        if d[0]: ang = (1 - e) * (0.9 if d[0] > 0 else -0.9)     # kayarken hafif 3D açı
    elif kind == "fade": a = ease_out_cubic(p)
    if out is not None and t >= out:
        q = ease_out_cubic(prog(t, out, outdur)); a *= 1 - q; y += 40 * q
    if drift:
        x += math.sin(t * 0.8 + seed) * 2.5 * drift; y += math.cos(t * 0.6 + seed * 1.7) * 2.5 * drift
        r += math.sin(t * 0.5 + seed) * 0.5 * drift
    if a <= 0.01 or sx <= 0.01: return
    if not isprop:
        img = persp_y(im, ang) if ang else im
        if abs(sx - sy) > 1e-3: img = img.resize((max(1, int(img.width * sx / sy)), img.height), Image.BILINEAR)
        V.paste(fr, img, x, y, sy, r, a); return
    # --- 3D obje: kare + salınım + temas gölgesi
    _, img = im.frame(max(0.0, t - t0))
    sway = math.sin(t * 1.3 + seed) * 1.3 * im.sway; breath = 1 + 0.012 * math.sin(t * 2.1 + seed)
    sy *= breath
    if ang: img = persp_y(img, ang)
    w2, h2 = max(1, int(img.width * sx)), max(1, int(img.height * sy))
    if (w2, h2) != img.size: img = img.resize((w2, h2), Image.BILINEAR)
    base_y = y + img.height / K / 2                                   # objenin tabanı (tasarım koord.)
    gk = 1.0 / (1 + lift / 300.0)                                    # yükseldikçe gölge küçülür/soluklaşır
    g = im.ground(img.width)
    V.paste(fr, g, x + lift * 0.06, base_y - 8, gk, 0, a * gk)
    piv = math.sin(math.radians(sway + r)) * img.height / K / 2          # tabandan dönme
    V.paste(fr, img, x + piv, y - lift, 1.0, r + sway, a)

_SFX_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "sfx")
SFX_LIB = {f[:-4]: os.path.join(_SFX_DIR, f) for f in sorted(os.listdir(_SFX_DIR)) if f.endswith(".mp3")} if os.path.isdir(_SFX_DIR) else {}
def auto_sfx(spec, lib=None, gains=None):
    """Tüm draw fonksiyonlarını 'denetim' modunda çalıştırıp her giriş hareketine ses efekti yerleştirir.
    lib: {"slide","drop","knock","tape","flip","count","pencil","clink"} -> wav yolu."""
    global AUDIT
    lib = lib or SFX_LIB
    G = dict(slide=0.5, drop=0.6, knock=0.45, tape=0.35, flip=0.4, count=0.35, pencil=0.45, clink=0.55, walk=0.5,
             swish=0.45, pop=0.45, sticky=0.5, typewriter=0.4, marker_line=0.55, marker_circle=0.55, map_unfold=0.5,
             page_turn=0.5, impact=0.5, riser=0.4, popup_fold=0.5, fold=0.5, tear_short=0.5, knife_cut=0.5)
    G.update(gains or {})
    dummy = Image.new("RGBA", (8, 8)); orig_ml = V.marker_line
    for b in spec["blocks"]:
        AUDIT = []; ev = AUDIT
        V.marker_line = lambda fr, x0, x1, y, t, t0, *a, **k: ev.append((t0, "pencil", None, None))
        try: b.draw(dummy, b.dur + 60, Times(b))
        finally: V.marker_line = orig_ml; AUDIT = None
        sfx = list(b.sfx)
        def put(t0, key, dt=0.0):
            if key in lib: sfx.append((("t", max(0.0, t0 + dt)), f"file:{lib[key]}@{G[key]}"))
        for t0, kind, im, out in ev:
            if kind == "pencil": put(t0, "marker_line") if "marker_line" in lib else put(t0, "pencil"); continue
            if isinstance(im, Prop) and im.walk and "walk" in lib:     # kâğıt insanlar ekrandayken ayak sesi
                ws = t0 + 0.35; we = (out if out is not None else b.dur) - 0.05
                if we - ws > 0.3: sfx.append((("t", ws), f"file:{lib['walk']}@{G['walk']}#{we - ws:.2f}"))
            if isinstance(im, Prop):
                if kind.startswith("slide") or kind == "rise": put(t0, "swish"); put(t0, "slide", 0.05); put(t0, "knock", 0.42)
                elif kind == "fall": put(t0, "swish"); put(t0, "drop", 0.38); put(t0, "knock", 0.40)
                elif kind == "flip": put(t0, "popup_fold" if "popup_fold" in lib else "flip"); put(t0, "swish", 0.05)
                else: put(t0, "drop", 0.1)
                if "fisek" in im.name: put(t0, "clink", 0.35)
                if "afrika" in im.name or "harita" in im.name: put(t0, "map_unfold", 0.1)
                if any(k in im.name for k in ("rapor", "defter", "kitap")): put(t0, "page_turn", 0.3)
            else:
                txt = getattr(im, "_text", ""); font = getattr(im, "_font", "")
                if font == ELITE: put(t0, "typewriter")                      # daktilo yazısı (kaynak, not)
                elif any(c.isdigit() for c in txt) and kind == "pop": put(t0, "count"); put(t0, "pop")
                elif kind in ("drop", "fall"): put(t0, "sticky", 0.08); put(t0, "tape", 0.12)
                elif kind.startswith("slide"): put(t0, "swish")
                elif kind == "flip": put(t0, "popup_fold" if "popup_fold" in lib else "flip"); put(t0, "swish")
                else: put(t0, "pop")
        b.sfx = sfx

def counter_tag(v, fmt, size=60, fg=BLOOD, seed=5):
    return tag(fmt(v), size, fg, seed=seed, tape=False)

# ---------------------------------------------------------------- taban sayfa
def make_page(path, title, sub, seed=4):
    k = ("page", path, title, sub)
    if k in _c: return _c[k]
    im = Image.open(path).convert("RGB"); m = 0.045
    im = im.crop((int(im.width * m), int(im.height * m * 0.8), int(im.width * (1 - m)), int(im.height * (1 - m * 0.8))))
    s = max(W * 1.08 / im.width, H * 1.08 / im.height)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS).convert("RGBA")
    d = ImageDraw.Draw(im); cx = im.width // 2; y0 = int(im.height * 0.035) + P(30)
    if title:
        ink = (38, 26, 16, 235); f = ImageFont.truetype(FRAK, P(92)); tw = f.getlength(title)
        d.text((cx - tw / 2, y0), title, font=f, fill=ink)
        fs = ImageFont.truetype(ELITE, P(20)); sw = fs.getlength(sub)
        yl = y0 + P(122); d.line([(cx - P(300), yl), (cx + P(300), yl)], fill=ink, width=P(3))
        d.text((cx - sw / 2, yl + P(8)), sub, font=fs, fill=ink)
        d.line([(cx - P(300), yl + P(40)), (cx + P(300), yl + P(40))], fill=ink, width=P(2))
    _c[k] = im
    return im

def page_at(pg, t, t_sec0):
    """Yavaş Ken Burns: 1.0 -> 1.04 yakınlaşma ve hafif kayma."""
    z = 1.0 + 0.04 * clamp((t - t_sec0) / 40.0)
    cw, ch = W / z * (pg.width / (W * 1.08)), H / z * (pg.height / (H * 1.08))
    cw, ch = min(cw, pg.width), min(ch, pg.height)
    x0 = (pg.width - cw) / 2 + math.sin(t * 0.07) * P(10); y0 = (pg.height - ch) / 2
    return pg.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))

_vig = None; _grain = []
def finish_layers():
    global _vig
    if _vig is None:
        yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
        a = np.clip((r - 0.55) * 1.4, 0, 1) ** 1.6 * 200
        _vig = Image.new("RGBA", (W, H), (25, 14, 6, 255)); _vig.putalpha(Image.fromarray(a.astype(np.uint8)))
        rng = np.random.default_rng(1)
        for _ in range(4):
            g = rng.standard_normal((H // 2, W // 2)) * 22 + 128
            gi = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).resize((W, H), Image.NEAREST)
            gr = Image.new("RGBA", (W, H), (128, 128, 128, 0)); gr.putalpha(gi.point(lambda v: abs(v - 128) // 3))
            gr = Image.merge("RGBA", (gi, gi, gi, gr.getchannel("A"))); _grain.append(gr)
    return _vig, _grain

# ---------------------------------------------------------------- altyazı (referans stili)
CAP_Y = 1060
def caption(fr, b, T, lt):
    hit = [(g0, g1) for g0, g1 in b.groups
           if T(g0) - 0.04 <= lt < (T(g1 + 1) if g1 + 1 < len(b.words) else T.end(g1) + 0.5)]
    for g0, g1 in hit[-1:]:                      # geçiş anında yalnızca en yeni grup (üst üste binme olmasın)
        start = T(g0)
        active = g0
        for i in range(g0, g1 + 1):
            if lt >= T(i) - 0.04: active = i
        k = ("cap", g0, g1, active, id(b))
        if k not in _c:
            f = FX(ANTON, 58); ws = b.words[g0:g1 + 1]; sp = f.getlength(" ")
            lines, cur, cw = [], [], 0
            for wi, w_ in enumerate(ws):
                ww = f.getlength(w_)
                if cur and cw + sp + ww > P(600): lines.append(cur); cur, cw = [], 0
                cur.append((g0 + wi, w_)); cw += (sp if len(cur) > 1 else 0) + ww
            lines.append(cur); lh = P(76)
            im = Image.new("RGBA", (W, lh * len(lines) + P(30)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            for li, ln in enumerate(lines):
                tw = sum(f.getlength(w_) for _, w_ in ln) + sp * (len(ln) - 1); x = (W - tw) / 2; y = P(8) + li * lh
                for idx, w_ in ln:
                    d.text((x, y), w_, font=f, fill=LIME if idx == active else WHITE, stroke_width=P(5), stroke_fill=(10, 8, 6, 255))
                    x += f.getlength(w_) + sp
            _c[k] = shadowed(im, (P(3), P(5)), P(6), 0.6)
        V.paste(fr, _c[k], 360, CAP_Y, 0.9 + 0.1 * ease_out_back(prog(lt, start, 0.16)))

# ---------------------------------------------------------------- kare kurgusu
def block_starts(spec):
    acc, st = 0.0, []
    for b in spec["blocks"]: st.append(acc); acc += b.dur
    return st, acc

def page_for(spec, bi):
    cur = spec["pages"][0]
    for pg in spec["pages"]:
        if pg[0] <= bi: cur = pg
    return cur

def compose(spec, t, clip_now, clip_prev_last):
    st, total = block_starts(spec)
    bi = max(i for i, s in enumerate(st) if s <= t) if t >= 0 else 0; b = spec["blocks"][bi]; lt = t - st[bi]
    T = Times(b)
    if spec.get("fullscreen"):           # tam ekran klip modu: taban sayfa yok, geçişte önceki sahne yırtılıp düşer
        fr = (clip_now if clip_now.size == (W, H) else clip_now.resize((W, H), Image.LANCZOS)).convert("RGBA")
        sh_ = getattr(b, "sahne", None)
        if sh_ is not None:                  # kâğıt sahne + sanal kamera: klip canlı arka plan katmanı olur
            for L in sh_.kat:
                if getattr(L.k, "canli", False): L.k.im = fr
            fr = sh_.ciz(lt)
        if bi > 0 and lt < 0.62 and clip_prev_last is not None:
            og = (clip_prev_last if clip_prev_last.size == (W, H) else clip_prev_last.resize((W, H), Image.LANCZOS)).convert("RGBA")
            e = prog(lt, 0.0, 0.6); e = e * e * (3 - 2 * e); y = int((H + P(80)) * e)
            m = torn_mask(W, H + P(70), 77 + bi, amp=P(26), step=P(14)).crop((0, P(70), W, H + P(70)))
            og.putalpha(m); rim = Image.new("RGBA", (W, H), (238, 229, 205, 255)); rim.putalpha(m.filter(ImageFilter.MaxFilter(9)))
            top = Image.new("RGBA", (W, H + P(40)), (0, 0, 0, 0)); top.alpha_composite(rim, (0, 0)); top.alpha_composite(og, (0, P(6)))
            sh = shadowed(top, (0, -P(18)), P(14), 0.7)
            fr.alpha_composite(sh.crop((P(42), P(42) - y, P(42) + W, P(42) - y + H)) if y < H else Image.new("RGBA", (W, H)))
        intro = spec.get("intro")
        if intro and bi == 0 and lt < intro["zoom_at"] + intro["zoom_dur"]:
            fr = _intro_frame(spec, intro, t, lt, clip_now, fr)
        return _finish(spec, fr, b, T, t, lt, total)
    # taban sayfa (+ bölüm değişiminde yırtılarak gelen yeni sayfa)
    pb, ppath, ptitle, psub = page_for(spec, bi)
    pg = make_page(ppath, ptitle, psub)
    fr = page_at(pg, t, st[pb]).convert("RGBA")
    if bi == pb and pb > 0 and lt < 0.7:
        old = page_for(spec, pb - 1); og = page_at(make_page(old[1], old[2], old[3]), t, st[old[0]]).convert("RGBA")
        e = ease_out_cubic(prog(lt, 0.0, 0.65)); y = int(H * e)
        m = torn_mask(W, H + P(60), 77, amp=P(26), step=P(14)).crop((0, 0, W, H))
        og.putalpha(m); top = Image.new("RGBA", (W, H), (0, 0, 0, 0)); top.alpha_composite(og, (0, -y))
        fr = page_at(pg, t, st[pb]).convert("RGBA"); fr.alpha_composite(shadowed(top, (0, P(14)), P(12), 0.6).crop((P(33), P(33), P(33) + W, P(33) + H)))
    # önceki kart: ilk 0.55 sn düşerek çekilir
    if bi > 0 and lt < 0.55 and clip_prev_last is not None and getattr(spec["blocks"][bi - 1], "card", None):
        c = spec["blocks"][bi - 1].card
        im = shadowed(card_image(clip_prev_last, P(c["w"]), P(c["h"]), c.get("seed", bi)), (P(10), P(14)), P(12), 0.5)
        q = ease_out_cubic(prog(lt, 0.15, 0.4))
        V.paste(fr, im, c["cx"] - 60 * q, c["cy"] + 260 * q, 1 - 0.1 * q, c.get("rot", 0) - 8 * q, 1 - q)
    if getattr(b, "under", None): b.under(fr, lt, T)
    c = getattr(b, "card", None)
    if c and clip_now is not None:
        kind = c.get("kind", "slide_r"); seed = c.get("seed", bi + 1)
        rv = ease_out_cubic(prog(lt, 0.0, 0.7)) if kind == "reveal" else 1.0
        im = shadowed(card_image(clip_now, P(c["w"]), P(c["h"]), seed, reveal=max(0.05, rv)), (P(10), P(14)), P(12), 0.5)
        anim(fr, im, c["cx"], c["cy"], lt, 0.0, "fade" if kind == "reveal" else kind, c.get("rot", 0), 0.55, seed=bi)
    return _finish(spec, fr, b, T, t, lt, total)

def _intro_frame(spec, it, t, lt, clip_now, full):
    """Açılış: gazete sayfası + 9:16 çerçeve; zoom_at'ta kamera çerçeveye dalar, tam ekrana dikişsiz geçer.
    spec["intro"] = dict(page=png, title=, sub=, cx=, cy=, w=, h= (9:16 oranı), rot=, zoom_at=sn, zoom_dur=sn)"""
    pg = make_page(it["page"], it.get("title"), it.get("sub", ""))
    base = page_at(pg, t, 0.0).convert("RGBA")
    z = prog(lt, it["zoom_at"], it["zoom_dur"]); z = z * z * (3 - 2 * z)          # yumuşak hızlanıp yavaşlama
    rot = it.get("rot", 0) * (1 - z)
    w, h = P(it["w"]), P(it["h"]); im = shadowed(card_image(clip_now, w, h, 5), (P(10), P(14)), P(12), 0.5)
    anim(base, im, it["cx"], it["cy"], lt, 0.0, "slide_r", rot, 0.6, drift=1 - z, seed=2)
    k = it.get("kosu")                                              # açılışta sayfanın üstünde koşan kâğıt figür + bayrak
    if k: kosucu(base, prop(k["prop"], k.get("h", 420), fps=k.get("fps", 20)), lt, k["t0"], k["t1"], k["x0"], k["x1"], k["y"], k["yazi"], k.get("h", 420))
    def cam_box(tt):                                                # açılış kamerası: koşanı hafifçe takip + yavaş zoom
        cz = it.get("cam_zoom", 0.08); zc = 1 + cz * (lambda u: u * u * (3 - 2 * u))(clamp(tt / max(0.1, it["zoom_at"])))
        fx = 0.0
        if k and it.get("cam_takip", True):
            u = clamp((tt - k["t0"]) / max(1e-6, k["t1"] - k["t0"])); rx = k["x0"] + (k["x1"] - k["x0"]) * u
            fx = clamp((rx - 360) * 0.10, -40, 40) * min(1.0, clamp(tt / 0.6))
        cw, ch = W / zc, H / zc; cx = W / 2 + P(fx); cy = H / 2 + P(10) * (zc - 1) / max(1e-6, cz)
        cx = min(max(cx, cw / 2), W - cw / 2); cy = min(max(cy, ch / 2), H - ch / 2)
        return (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    if z <= 0: return base.resize((W, H), Image.BICUBIC, box=cam_box(lt))
    b = P(13) * 1.15                                               # kart kenarı dışarıda kalsın
    ih = h - 2 * b; iw = ih * 9 / 16; cx, cy = P(it["cx"]), P(it["cy"])
    box1 = (cx - iw / 2, cy - ih / 2, cx + iw / 2, cy + ih / 2); box0 = cam_box(it["zoom_at"])
    zz = 1 - (1 - z) ** 2.2                                         # kutu hızlı daralsın, sonda otursun
    box = tuple(box0[i] + (box1[i] - box0[i]) * zz for i in range(4))
    out = base.resize((W, H), Image.BICUBIC, box=box)
    if z > 0.8: out = Image.blend(out, full, (z - 0.8) / 0.2)       # son %20'de tam ekrana karış
    return out

def _finish(spec, fr, b, T, t, lt, total):
    b.draw(fr, lt, T)
    # darbe: kolajın tamamına zoom/sarsıntı (altyazı hariç)
    z, sx, sy = punch_env(spec, t)
    if z > 1e-3: fr = V.bg_transform(fr.convert("RGB"), z, sx, sy).convert("RGBA")
    vig, grain = finish_layers(); fr.alpha_composite(vig); fr.alpha_composite(grain[int(t * 12) % len(grain)])
    caption(fr, b, T, lt)
    # ilk kare kapak kartı
    hook = spec.get("hook")
    if hook and t < Times(spec["blocks"][0])(0) + 0.3:
        o = prog(t, Times(spec["blocks"][0])(0) - 0.05, 0.3)
        V.paste(fr, tag(hook[0], 74, INK, seed=11), 360, 200, 1 - 0.3 * o, -3, 1 - o)
        if len(hook) > 1: V.paste(fr, tag(hook[1], 60, (250, 240, 220), (150, 24, 28), seed=12), 360, 320, 1 - 0.3 * o, 2, 1 - o)
    d = ImageDraw.Draw(fr); d.rectangle([0, H - P(8), int(W * clamp(t / total)), H], fill=BLOOD)
    return fr

# ---------------------------------------------------------------- klip okuyucu (720x1280)
def csize(spec): return (W, H) if spec.get("fullscreen") else (720, 1280)
def clip_reader(spec):
    CW, CH = csize(spec)
    blocks = spec["blocks"]; args = ["ffmpeg", "-v", "error"]
    for b in blocks: args += ["-i", b.clip]
    fc = ""
    for i, b in enumerate(blocks):
        stt = clamp(b.dur / max(0.1, clip_len(b.clip) - 0.03), 1.0, 1.06)
        fc += (f"[{i}:v]setpts={stt:.4f}*(PTS-STARTPTS),tpad=stop_mode=clone:stop_duration=10,trim=0:{b.dur},"
               f"setpts=PTS-STARTPTS,fps={FPS},scale={CW}:{CH}:flags=lanczos,setsar=1[v{i}];")
    fc += "".join(f"[v{i}]" for i in range(len(blocks))) + f"concat=n={len(blocks)}:v=1:a=0[o]"
    args += ["-filter_complex", fc, "-map", "[o]", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    return subprocess.Popen(args, stdout=subprocess.PIPE)

def grab(path, t, CW=720, CH=1280):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(max(0, t)), "-i", path, "-frames:v", "1", "-vf", f"scale={CW}:{CH}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return Image.frombytes("RGB", (CW, CH), raw) if len(raw) == CW * CH * 3 else None

def render(spec, out_mp4):
    tmp = out_mp4 + ".mix.wav"; mix_audio(spec, tmp)
    st, total = block_starts(spec); nfr = int(round(total * FPS)); rd = clip_reader(spec)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(total), out_mp4], stdin=subprocess.PIPE)
    CW, CH = csize(spec); fb = CW * CH * 3; last = None; prev_last = None; cur_bi = 0
    for f in range(nfr):
        t = f / FPS; bi = max(i for i, s in enumerate(st) if s <= t)
        raw = rd.stdout.read(fb)
        if bi != cur_bi: prev_last = last; cur_bi = bi
        if len(raw) == fb: last = Image.frombytes("RGB", (CW, CH), raw)
        enc.stdin.write(compose(spec, t, last, prev_last).convert("RGB").tobytes())
        if f % 150 == 0: print(f"  kare {f}/{nfr}", file=sys.stderr)
    enc.stdin.close(); enc.wait(); rd.kill(); os.remove(tmp)
    print("bitti:", out_mp4, file=sys.stderr)

def render_range(spec, t_end, out_mp4):
    """Yalnız 0..t_end aralığını (sessiz) render eder; uzun videonun başını değiştirip dikmek için."""
    st, total = block_starts(spec); nfr = int(round(t_end * FPS)); rd = clip_reader(spec)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out_mp4], stdin=subprocess.PIPE)
    CW, CH = csize(spec); fb = CW * CH * 3; last = None; prev_last = None; cur_bi = 0
    for f in range(nfr):
        t = f / FPS; bi = max(i for i, s in enumerate(st) if s <= t)
        raw = rd.stdout.read(fb)
        if bi != cur_bi: prev_last = last; cur_bi = bi
        if len(raw) == fb: last = Image.frombytes("RGB", (CW, CH), raw)
        enc.stdin.write(compose(spec, t, last, prev_last).convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); rd.kill()

def stills(spec, times):
    st, _ = block_starts(spec)
    for ts in times:
        t = float(ts); bi = max(i for i, s in enumerate(st) if s <= t); b = spec["blocks"][bi]
        cs = csize(spec); cur = grab(b.clip, t - st[bi], *cs)
        prev = grab(spec["blocks"][bi - 1].clip, spec["blocks"][bi - 1].dur - 0.1, *cs) if bi else None
        compose(spec, t, cur, prev).convert("RGB").save(f"still_{ts}.png")

def run(spec, argv):
    if len(argv) > 1 and argv[1] == "still": stills(spec, argv[2:])
    elif len(argv) > 1 and argv[1] == "render": render(spec, argv[2] if len(argv) > 2 else "out.mp4")
    elif len(argv) > 1 and argv[1] == "range": render_range(spec, float(argv[2]), argv[3])
    else: print(__doc__)

# ---------------------------------------------------------------- dalgalanan kâğıt bayrak + koşan figür
def bayrak(text, t, w=300, h=96, size=40, fg=INK, paper=(236, 226, 200), amp=10, seed=9):
    """Sapın ucundan arkaya (sola) uzanan, rüzgârda dalgalanan kâğıt bayrak. Sap ucu = görüntünün sağ üst köşesi."""
    k = ("bayrak_d", text, w, h, size)
    if k not in _c:
        W2, H2 = P(w), P(h); im = paper_tex(W2, H2, paper, seed).copy(); im.putalpha(torn_mask(W2, H2, seed, amp=P(3), step=P(5)))
        f = FX(ANTON, size); bb = f.getbbox(text)
        ImageDraw.Draw(im).text(((W2 - (bb[2] - bb[0])) / 2 - bb[0], (H2 - (bb[3] - bb[1])) / 2 - bb[1]), text, font=f, fill=fg)
        _c[k] = np.asarray(im)
    src = _c[k]; H2, W2 = src.shape[:2]; A = P(amp)
    out = np.zeros((H2 + 2 * A, W2, 4), np.uint8); xs = np.arange(W2)
    d = 1 - xs / W2                                                  # sap tarafı (sağ) sabit, uç (sol) serbest
    off = (np.sin(xs / W2 * 7.0 + t * 11.0) * A * (d ** 1.2) + A).astype(int)
    shade = (0.82 + 0.18 * np.cos(xs / W2 * 7.0 + t * 11.0)) ** (d * 1.0 + 0.0)
    for x in range(W2):
        col = src[:, W2 - 1 - x].astype(np.float32); col[:, :3] *= shade[x]
        o = off[x]; out[o:o + H2, W2 - 1 - x] = col.astype(np.uint8)
    return Image.fromarray(out, "RGBA")

def pole_tip(img):
    """Kesilmiş figürde en üstteki opak noktanın x'i (bayrak sapının ucu)."""
    a = np.asarray(img.getchannel("A")); x0 = int(img.width * 0.58)       # sap sağ elde: yalnız sağ tarafta ara
    sub = a[:, x0:]; ys = np.where(sub.max(1) > 120)[0]
    if not len(ys): return img.width // 2, 0
    y0 = ys[0]; xs = np.where(sub[y0:y0 + 6].max(0) > 120)[0]
    return int(xs.mean()) + x0, int(y0)

def kosucu(fr, prop_, t, t0, t1, x0, x1, y_feet, text, h=420, seed=0):
    """Figür t0..t1 arasında x0'dan x1'e koşar (adım zıplaması, öne eğilme), elindeki bayrak dalgalanır."""
    if not (t0 <= t <= t1 + 0.05): return
    u = (t - t0) / max(1e-6, t1 - t0); x = x0 + (x1 - x0) * u
    ph = (t - t0) / 0.18 * math.pi; bob = abs(math.sin(ph)) * (6 if prop_.src.endswith('/') or os.path.isdir(prop_.src) else 22)
    i, img = prop_.frame(t - t0)
    s = P(h) / img.height
    if abs(s - 1) > 1e-3: img = img.resize((max(1, int(img.width * s)), P(h)), Image.BILINEAR)
    tipx, tipy = pole_tip(img)
    # sapın yönü: uçtan 40 px aşağıdaki sap x'i ile eğim; sapı kodla yukarı uzat (bayrak başın üstünde kalsın)
    al = np.asarray(img.getchannel("A")); x0r = int(img.width * 0.58); yy = min(img.height - 1, tipy + P(40))
    xs2 = np.where(al[yy, x0r:] > 120)[0]; lowx = (xs2.mean() + x0r) if len(xs2) else tipx
    dx = (tipx - lowx) / max(1, yy - tipy); ext = P(ext_len) if (ext_len := 150) else 0
    canvas = Image.new("RGBA", (img.width + P(60), img.height + ext), (0, 0, 0, 0)); canvas.alpha_composite(img, (0, ext))
    ImageDraw.Draw(canvas).line([(tipx, tipy + ext + P(4)), (tipx + dx * ext, tipy)], fill=(186, 150, 96, 255), width=max(3, P(5)))
    img = canvas; tipx, tipy = int(tipx + dx * ext), tipy
    g = prop_.ground(img.width)
    V.paste(fr, g, x, y_feet - 6, 1 - 0.25 * bob / 22, 0, 0.7)
    cx, cy = x, y_feet - img.height / K / 2 - bob
    rot = -4 + math.sin(ph) * 2.5                                       # öne eğilip yalpalar
    V.paste(fr, img, cx, cy, 1, rot, 1)
    fl = bayrak(text, t)
    fx = cx - img.width / K / 2 + tipx / K - fl.width / K / 2 + 2      # bayrağın sağ kenarı sap ucunda
    fy = cy - img.height / K / 2 + tipy / K + fl.height / K / 2 - 4
    V.paste(fr, shadowed(fl, (P(5), P(8)), P(6), 0.4), fx + 3, fy + 4, 1, rot * 0.6, 1)
