"""vox_engine — Vox tarzı kod katmanı + kompozitör (genel motor).

Bir "spec" (senaryo) modülü motoru şöyle kullanır:
    from vox_engine import *
    SPEC = dict(blocks=[Block(...), ...], hook="...", outro="...", source="...")
    if __name__ == "__main__": run(SPEC, sys.argv)

Yapar:
  * AI kliplerini 1080x1920 / 30 fps çözer, darbe zoom'u + sarsıntı uygular
  * Kelime zamanlarına bağlı grafikleri çizer (kart, sayaç, bar, marker...)
  * Karaoke altyazı (aktif kelime sarı), ilerleme çubuğu, kanca kartı, kapanış
  * Sesi numpy ile mikser: seslendirme + müzik (otomatik ducking) + ortam + SFX
  * ffmpeg ile -14 LUFS normalize edip MP4 yazar
Komutlar:
    python3 spec.py render out.mp4      # tam video
    python3 spec.py still 3.2 14.0 ...  # önizleme kareleri (still_<t>.png)
"""
import sys, os, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
K = H / 1280.0                       # tasarım koordinatları 720x1280; K ile ölçeklenir
SR = 48000
FD = "/usr/share/fonts/opentype/inter/"
BLACK_D, XB, BOLD = "InterDisplay-Black.otf", "Inter-ExtraBold.otf", "Inter-Bold.otf"

INK = (20, 20, 24, 255); PAPER = (247, 241, 226, 255); YEL = (255, 206, 46, 255)
CORAL = (233, 84, 52, 255); NAVY = (28, 44, 82, 255); WHITE = (255, 255, 255, 255)
BLOOD = (168, 24, 30, 255); SEPIA = (92, 66, 40, 255); BONE = (236, 224, 200, 255)   # diorama paleti

def P(v): return int(round(v * K))
_fonts = {}
def F(name, size):
    key = (name, size)
    if key not in _fonts: _fonts[key] = ImageFont.truetype(FD + name, P(size))
    return _fonts[key]

# ---------------- easing ----------------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out_cubic(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_out_back(x, s=1.9):
    x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1
def prog(t, t0, d): return clamp((t - t0) / d) if d > 0 else float(t >= t0)

# ---------------- primitives ----------------
_cache = {}
def label(text, font, fg=INK, bg=PAPER, pad=(18, 10), shadow=True):
    key = ("lbl", text, font.path, font.size, fg, bg, shadow, pad)
    if key in _cache: return _cache[key]
    bb = font.getbbox(text); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    px, py = P(pad[0]), P(pad[1]); cw, ch = tw + 2 * px, th + 2 * py; m = P(14)
    im = Image.new("RGBA", (cw + 2 * m, ch + 2 * m), (0, 0, 0, 0))
    if shadow and bg:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle([m + P(5), m + P(7), m + cw + P(5), m + ch + P(7)], fill=(0, 0, 0, 95))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(P(5))))
    d = ImageDraw.Draw(im)
    if bg: d.rectangle([m, m, m + cw, m + ch], fill=bg)
    if not bg and shadow:   # yazıya hafif gölge
        d.text((m + px - bb[0] + P(3), m + py - bb[1] + P(4)), text, font=font, fill=(0, 0, 0, 110))
    d.text((m + px - bb[0], m + py - bb[1]), text, font=font, fill=fg)
    _cache[key] = im
    return im

def card(w, h, fill=PAPER, outline=WHITE):
    key = ("card", w, h, fill, outline)
    if key in _cache: return _cache[key]
    m = P(20); c = Image.new("RGBA", (P(w) + 2 * m, P(h) + 2 * m), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([m + P(8), m + P(12), m + P(w) + P(8), m + P(h) + P(12)], fill=(0, 0, 0, 100))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(P(8))))
    ImageDraw.Draw(c).rectangle([m, m, m + P(w), m + P(h)], fill=fill, outline=outline, width=P(6))
    _cache[key] = c
    return c

def paste(frame, im, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    """cx, cy tasarım koordinatlarında (720x1280)."""
    if scale <= 0.01 or alpha <= 0.01: return
    if abs(scale - 1.0) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1.0:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    frame.alpha_composite(im, (int(P(cx) - im.width / 2), int(P(cy) - im.height / 2)))

def pop(frame, im, cx, cy, t, t0, rot=0.0, dur=0.35, out=None, outdur=0.25):
    if t < t0: return
    s = ease_out_back(prog(t, t0, dur)); a = 1.0
    if out is not None and t >= out:
        k = prog(t, out, outdur); s *= 1 - 0.4 * ease_out_cubic(k); a = 1 - k
    paste(frame, im, cx, cy, s, rot, a)

def marker_line(frame, x0, x1, y, t, t0, dur, color=INK, width=9, seed=1):
    p = ease_out_cubic(prog(t, t0, dur))
    if p <= 0: return
    rnd = random.Random(seed); n = 24; pts = []
    for i in range(int(n * p) + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append((P(x), P(y + math.sin(i * 0.7 + seed) * 3 + rnd.uniform(-1.5, 1.5))))
    if len(pts) > 1: ImageDraw.Draw(frame).line(pts, fill=color, width=P(width), joint="curve")

def marker_ellipse(frame, box, t, t0, dur, color=CORAL, width=8):
    p = ease_out_cubic(prog(t, t0, dur))
    if p <= 0: return
    x0, y0, x1, y1 = box; cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    pts = []
    for i in range(int(64 * 1.08 * p) + 1):
        a = -2.3 + i / 64 * 2 * math.pi; wob = 1 + 0.04 * math.sin(a * 3)
        pts.append((P(cx + rx * wob * math.cos(a)), P(cy + ry * wob * math.sin(a))))
    if len(pts) > 1: ImageDraw.Draw(frame).line(pts, fill=color, width=P(width), joint="curve")

def bar(frame, x0, x1, base, h, color):
    ImageDraw.Draw(frame).rectangle([P(x0), P(base - h), P(x1), P(base)], fill=color)

def hline(frame, x0, x1, y, color=INK, width=4):
    ImageDraw.Draw(frame).line([(P(x0), P(y)), (P(x1), P(y))], fill=color, width=P(width))

# ---------------- timeline model ----------------
class Block:
    """Bir 10 sn'lik blok.
    clip: video dosyası; voice: wav; words: görüntülenecek kelimeler (whisper token sayısıyla aynı)
    groups: altyazı parçaları [(ilk_idx, son_idx), ...]; draw(frame, lt, T): grafik fonksiyonu
    T(i) -> i. kelimenin blok-yerel başlangıç zamanı; T.end(i) -> bitişi
    punches: darbe anları [kelime_idx ya da ('t', saniye)]; sfx: [(kelime_idx|('t',s), 'tick'|'thump'|...)]
    """
    def __init__(self, clip, voice, words, groups, draw, stamps, offset=None, punches=(), sfx=(), dur=10.0):
        self.clip, self.voice, self.words, self.groups, self.draw = clip, voice, words, groups, draw
        self.stamps = stamps; self.dur = dur; self.punches = punches; self.sfx = sfx
        assert len(words) == len(stamps), f"{voice}: {len(words)} kelime vs {len(stamps)} damga"
        if groups == "auto": self.groups = auto_groups(words, stamps)
        vd = stamps[-1][1]
        if voice is None: self.offset = 0.0     # kendi-ses modu: damgalar zaten blok-yerel
        else: self.offset = offset if offset is not None else clamp((dur - 0.3 - vd) / 2, 0.15, 0.8)

# ---------------- kendi seslendirmen (anlatim.json) ----------------
_TR_UP = str.maketrans({"i": "İ", "ı": "I"})
def tr_upper(s):
    """Türkçe doğru büyük harf: i->İ, ı->I (Python'un upper()'ı i->I yapar)."""
    return s.translate(_TR_UP).upper()

_WEAK = {"VE", "İLE", "AMA", "FAKAT", "ÇÜNKÜ", "BİR", "BU", "ŞU", "O", "DA", "DE", "Kİ", "YA", "HEM", "NE", "GİBİ", "İÇİN"}
def auto_groups(words, stamps, max_words=4, max_chars=24):
    """Altyazı parçaları: noktalamada / 0.35 sn+ duraklamada kesin böl; uzunlukta yumuşak böl.
    Yumuşak bölmede parça bağlaç/edat/sayı ile bitecekse o kelimeyi sonraki parçanın başına taşı."""
    def weak(w): return tr_upper(w).strip(".,") in _WEAK or w.strip(".,").isdigit()
    groups, g0, n = [], 0, len(words)
    for i in range(n):
        if i < g0: continue
        last = i == n - 1
        pause = (stamps[i + 1][0] - stamps[i][1]) if not last else 9
        if last or words[i][-1:] in ".!?,;:…" or pause > 0.35:
            groups.append((g0, i)); g0 = i + 1; continue
        chunk = " ".join(words[g0:i + 1])
        if (i - g0 + 1) >= max_words or len(chunk) + 1 + len(words[i + 1]) > max_chars:
            j = i
            while j > g0 and weak(words[j]): j -= 1          # zayıf kuyruğu sonraki parçaya bırak
            groups.append((g0, j)); g0 = j + 1
    return groups

def load_narration(path="anlatim.json"):
    return json.load(open(path))

def narration_block(nar, i, clip, draw, words=None, groups="auto", punches=(), sfx=()):
    """anlatim.json'daki i. bloktan Block üretir. words verilirse (düzeltilmiş senaryo metni)
    whisper kelimelerinin yerine onlar gösterilir; sayısı aynı olmalı."""
    nb = nar["blocks"][i]
    stamps = [(s, e) for _, s, e in nb["words"]]
    shown = words if words is not None else [tr_upper(w) for w, _, _ in nb["words"]]
    return Block(clip, None, shown, groups, draw, stamps, punches=punches, sfx=sfx, dur=nb["dur"])

class Times:
    def __init__(self, b): self.b = b
    def __call__(self, i): return self.b.offset + self.b.stamps[i][0]
    def end(self, i): return self.b.offset + self.b.stamps[i][1]

def resolve(b, ref):
    return ref[1] if isinstance(ref, tuple) else Times(b)(ref)

def load_stamps(words_json, key):
    return [(s, e) for _, s, e in json.load(open(words_json))[key]]

# ---------------- global layers ----------------
CAP_SIZE = 46
def draw_caption(frame, b, T, lt):
    for g0, g1 in b.groups:
        start = T(g0); end = T(g1 + 1) if g1 + 1 < len(b.words) else T.end(g1) + 0.5
        if not (start - 0.04 <= lt < end): continue
        active = g0
        for i in range(g0, g1 + 1):
            if lt >= T(i) - 0.04: active = i
        key = ("cap", g0, g1, active, id(b))
        if key not in _cache:
            f = F(BLACK_D, CAP_SIZE); words = b.words[g0:g1 + 1]; sp = f.getlength(" ")
            lines, cur, curw = [], [], 0
            for wi, w_ in enumerate(words):
                ww = f.getlength(w_)
                if cur and curw + sp + ww > P(610): lines.append(cur); cur, curw = [], 0
                cur.append((g0 + wi, w_)); curw += (sp if len(cur) > 1 else 0) + ww
            lines.append(cur)
            lh = P(62); im = Image.new("RGBA", (W, lh * len(lines) + P(30)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            for li, ln in enumerate(lines):
                tw = sum(f.getlength(w_) for _, w_ in ln) + sp * (len(ln) - 1)
                x = (W - tw) / 2; y = P(10) + li * lh
                d.rectangle([x - P(16), y - P(4), x + tw + P(16), y + lh - P(6)], fill=INK)
                for idx, w_ in ln:
                    d.text((x, y), w_, font=f, fill=YEL if idx == active else WHITE)
                    x += f.getlength(w_) + sp
            _cache[key] = im
        s = 0.88 + 0.12 * ease_out_back(prog(lt, start, 0.16))
        paste(frame, _cache[key], 360, 1040, s)

def progress_bar(frame, t, total):
    d = ImageDraw.Draw(frame)
    d.rectangle([0, 0, W, P(7)], fill=(0, 0, 0, 70))
    d.rectangle([0, 0, int(W * clamp(t / total)), P(7)], fill=YEL)

def wipe(frame, t, cuts, cols=(YEL, CORAL)):
    for tc in cuts:
        p = (t - (tc - 0.18)) / 0.36
        if 0 <= p <= 1:
            d = ImageDraw.Draw(frame)
            for i, col in enumerate(cols):
                x = -900 + (720 + 1800) * ease_out_cubic(clamp(p * 1.15 - i * 0.12))
                d.polygon([(P(x), 0), (P(x + 520), 0), (P(x + 220), H), (P(x - 300), H)], fill=col)

# ---------------- frame assembly ----------------
def overlay_frame(spec, t):
    frame = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    acc = 0.0
    for bi, b in enumerate(spec["blocks"]):
        if acc <= t < acc + b.dur or (bi == len(spec["blocks"]) - 1 and t >= acc):
            lt = t - acc; T = Times(b)
            b.draw(frame, lt, T)
            draw_caption(frame, b, T, lt)
            break
        acc += b.dur
    total = sum(b.dur for b in spec["blocks"])
    hook = spec.get("hook")
    b0 = spec["blocks"][0]; first = Times(b0)(0)
    if hook and t < first + 0.25:      # kanca kartı: ilk kare = kapak
        out = prog(t, first - 0.05, 0.3)
        paste(frame, label(hook[0], F(BLACK_D, 70), spec.get("hook_fg", INK), spec.get("hook_bg", YEL), pad=(24, 12)), 360, 215 - 40 * out, 1 - 0.3 * out, -2, 1 - out)
        if len(hook) > 1:
            paste(frame, label(hook[1], F(XB, 40), WHITE, INK, pad=(18, 10)), 360, 325 - 40 * out, 1 - 0.3 * out, 1.5, 1 - out)
    if spec.get("tag") and t > 0.3:
        tg = label(spec["tag"], F(XB, 22), WHITE, INK, pad=(12, 7)); paste(frame, tg, 706 - tg.width / K / 2, 64, 1, 0, 0.92)   # sağa hizalı, taşmaz
    outro = spec.get("outro")
    if outro and t >= total - 0.75:
        pop(frame, label(outro, F(XB, 34), spec.get("hook_fg", INK), spec.get("hook_bg", YEL), pad=(18, 10)), 360, 1180, t, total - 0.75, -2)
    progress_bar(frame, t, total)
    cuts, acc = [], 0.0
    for b in spec["blocks"][:-1]: acc += b.dur; cuts.append(acc)
    wipe(frame, t, cuts, spec.get("wipe_colors", (YEL, CORAL)))   # spec: wipe_colors=(BLOOD, BONE) vb.
    return frame

def punch_env(spec, t):
    """Darbe anlarında zoom + sarsıntı miktarı."""
    acc, z, sx, sy = 0.0, 0.0, 0.0, 0.0
    for b in spec["blocks"]:
        for ref in b.punches:
            tp = acc + resolve(b, ref); dt = t - tp
            if 0 <= dt < 0.5:
                e = math.exp(-dt * 9); z += 0.07 * e
                sx += math.sin(dt * 80) * 9 * e; sy += math.cos(dt * 67) * 7 * e
        acc += b.dur
    return z, sx, sy

def bg_transform(img, z, sx, sy):
    if z < 1e-3 and abs(sx) < 0.3 and abs(sy) < 0.3: return img
    s = 1 + z + 0.012                                     # küçük pay: sarsıntıda kenar görünmesin
    cw, ch = W / s, H / s
    x0 = (W - cw) / 2 + sx; y0 = (H - ch) / 2 + sy
    return img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))

# ---------------- audio ----------------
def load_audio(path):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.float32).reshape(-1, 2).copy()

_sfx_files = {}
def synth(kind):
    if kind.startswith("file:"):
        path, _, rest = kind[5:].partition("@"); g, _, d = rest.partition("#")   # "file:yol@kazanç#süre"
        if path not in _sfx_files: _sfx_files[path] = load_audio(path)
        y = _sfx_files[path] * (float(g) if g else 1.0)
        if d:                                   # süreye kes + yumuşak giriş/çıkış (ayak sesi gibi döngüler için)
            n = int(float(d) * SR); y = np.resize(y, (n, 2)) if n > len(y) else y[:n].copy()
            f = min(n // 3, int(0.12 * SR)); y[:f] *= np.linspace(0, 1, f)[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None]
        return y
    n = lambda s: int(SR * s); rng = np.random.default_rng(7)
    if kind == "whoosh":
        x = rng.standard_normal(n(0.55)).astype(np.float32)
        x = np.convolve(x, np.ones(18) / 18, "same"); env = np.sin(np.linspace(0, np.pi, len(x))) ** 2
        y = x * env * 0.35
    elif kind == "thump":
        tt = np.arange(n(0.4)) / SR; y = np.sin(2 * np.pi * (90 - 50 * tt / 0.4) * tt) * np.exp(-tt * 11) * 0.9
    elif kind == "tick":
        tt = np.arange(n(0.06)) / SR; y = np.sin(2 * np.pi * 1700 * tt) * np.exp(-tt * 70) * 0.22
    elif kind == "pop":
        tt = np.arange(n(0.09)) / SR; y = np.sin(2 * np.pi * (500 + 900 * tt / 0.09) * tt) * np.exp(-tt * 45) * 0.25
    elif kind == "paper":          # kâğıt hışırtısı: bant geçiren gürültü + çıtırtı
        x = rng.standard_normal(n(0.32)).astype(np.float32)
        x = x - np.convolve(x, np.ones(6) / 6, "same"); env = np.exp(-np.linspace(0, 5, len(x))) * np.sin(np.linspace(0, np.pi, len(x))) ** 0.3
        cr = (rng.random(len(x)) > 0.995) * rng.standard_normal(len(x)) * 0.6
        y = (x * 0.22 + cr) * env
    elif kind == "tape":           # bant yırtma
        x = rng.standard_normal(n(0.18)).astype(np.float32); tt = np.arange(len(x)) / SR
        y = x * (0.5 + 0.5 * np.sin(2 * np.pi * 60 * tt)) * np.exp(-tt * 14) * 0.25
    else:
        raise ValueError(kind)
    return np.stack([y, y], 1).astype(np.float32)

def place(buf, clip, t, gain=1.0):
    i = int(t * SR); j = min(len(buf), i + len(clip))
    if j > i: buf[i:j] += clip[: j - i] * gain

def mix_audio(spec, out_wav):
    total = sum(b.dur for b in spec["blocks"]); N = int(total * SR)
    voice = np.zeros((N, 2), np.float32); amb = np.zeros((N, 2), np.float32); sfx = np.zeros((N, 2), np.float32)
    acc = 0.0
    for bi, b in enumerate(spec["blocks"]):
        if b.voice: place(voice, load_audio(b.voice), acc + b.offset, 1.0)
        a = load_audio(b.clip)[: int(b.dur * SR)]
        place(amb, a, acc, spec.get("ambient_gain", 0.18))
        for ref in b.punches: place(sfx, synth(spec.get("punch_sfx", "thump")), acc + resolve(b, ref), 0.8)
        for ref, kind in b.sfx: place(sfx, synth(kind), acc + resolve(b, ref), 1.0)
        if bi < len(spec["blocks"]) - 1: place(sfx, synth(spec.get("cut_sfx", "whoosh")), acc + b.dur - spec.get("cut_sfx_lead", 0.25), 1.0)
        acc += b.dur
    if spec.get("narration"):            # kendi seslendirmen: tek parça, 0. saniyeden
        place(voice, load_audio(spec["narration"])[:N], 0.0, 1.0)
    mus = np.zeros((N, 2), np.float32)
    def _loop(path, n):
        x = load_audio(path); return np.resize(x, (n, 2)) if len(x) < n else x[:n].copy()
    def _fade(x, fi, fo):
        fi, fo = int(fi * SR), int(fo * SR)
        if fi: x[:fi] *= np.linspace(0, 1, fi)[:, None]
        if fo: x[-fo:] *= np.linspace(1, 0, fo)[:, None]
        return x
    if spec.get("muzik_kesit"):          # duyguya göre müzik: [(t, dosya, kazanç)], 2 sn çapraz geçiş
        ks = spec["muzik_kesit"]
        for i, (t0, path, g) in enumerate(ks):
            t1 = ks[i + 1][0] if i + 1 < len(ks) else total
            a0 = max(0.0, t0 - 1.0); n = int((min(total, t1 + 1.0) - a0) * SR)
            if n > 0: place(mus, _fade(_loop(path, n) * g, 2.0 if i else 0.3, 2.0), a0, 1.0)
    elif spec.get("music"):
        m = load_audio(spec["music"])[:N]; mus[: len(m)] = m
    if spec.get("muzik_kesit") or spec.get("music"):
        # ducking: seslendirme zarfına göre müziği kıs
        env = np.abs(voice).max(1); hop = SR // 100
        e = np.array([env[i:i + hop].max() if i < N else 0 for i in range(0, N, hop)])
        g = np.where(e > 0.02, spec.get("duck_to", 0.30), 1.0)
        sm = np.zeros_like(g); cur = 1.0
        for i, v in enumerate(g):
            cur += (v - cur) * (0.5 if v < cur else 0.06)   # hızlı atak, yavaş bırakma
            sm[i] = cur
        gain = np.repeat(sm, hop)[:N]
        fade = np.ones(N); fl = int(0.6 * SR); fade[-fl:] = np.linspace(1, 0, fl)
        mus *= (gain * fade * spec.get("music_gain", 0.32))[:, None]
    for t0, t1, path, g in spec.get("ambiyans", []):   # konuya göre alttan ortam sesi, döngü + yumuşak geçiş
        n = int((min(total, t1) - t0) * SR)
        if n > SR // 4: place(amb, _fade(_loop(path, n) * g, 1.5, 1.5), t0, 1.0)
    mixd = voice * spec.get("voice_gain", 1.0) + amb + sfx + mus
    peak = np.abs(mixd).max()
    if peak > 0.98: mixd *= 0.98 / peak
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", out_wav],
                   input=mixd.astype(np.float32).tobytes(), check=True)

# ---------------- render ----------------
def clip_len(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True, check=True).stdout)

def bg_reader(spec):
    blocks = spec["blocks"]; args = ["ffmpeg", "-v", "error"]
    for b in blocks: args += ["-i", b.clip]
    # klip bloktan kısaysa: önce %6'ya kadar fark edilmez yavaşlatma, kalan açık için son kareyi dondur
    fc = ""
    for i, b in enumerate(blocks):
        st = clamp(b.dur / max(0.1, clip_len(b.clip) - 0.03), 1.0, 1.06)
        fc += (f"[{i}:v]setpts={st:.4f}*(PTS-STARTPTS),tpad=stop_mode=clone:stop_duration=10,trim=0:{b.dur},"
               f"setpts=PTS-STARTPTS,fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1[v{i}];")
    fc += "".join(f"[v{i}]" for i in range(len(blocks))) + f"concat=n={len(blocks)}:v=1:a=0[o]"
    args += ["-filter_complex", fc, "-map", "[o]", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    return subprocess.Popen(args, stdout=subprocess.PIPE)

def render(spec, out_mp4):
    tmp_wav = out_mp4 + ".mix.wav"; mix_audio(spec, tmp_wav)
    total = sum(b.dur for b in spec["blocks"]); nfr = int(round(total * FPS))
    rd = bg_reader(spec)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-i", tmp_wav,
                            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(total), out_mp4],
                           stdin=subprocess.PIPE)
    fb = W * H * 3; last = None
    for f in range(nfr):
        raw = rd.stdout.read(fb)
        if len(raw) == fb: last = raw
        t = f / FPS
        bg = Image.frombytes("RGB", (W, H), last)
        bg = bg_transform(bg, *punch_env(spec, t)).convert("RGBA")
        bg.alpha_composite(overlay_frame(spec, t))
        enc.stdin.write(bg.convert("RGB").tobytes())
        if f % 150 == 0: print(f"  kare {f}/{nfr}", file=sys.stderr)
    enc.stdin.close(); enc.wait(); rd.kill(); os.remove(tmp_wav)
    print("bitti:", out_mp4, file=sys.stderr)

def stills(spec, times):
    acc = 0.0; starts = []
    for b in spec["blocks"]: starts.append(acc); acc += b.dur
    for ts in times:
        t = float(ts); bi = max(i for i, s in enumerate(starts) if s <= t); b = spec["blocks"][bi]
        lt = t - starts[bi]
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(lt), "-i", b.clip, "-frames:v", "1",
                              "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True, check=True).stdout
        bg = bg_transform(Image.frombytes("RGB", (W, H), raw), *punch_env(spec, t)).convert("RGBA")
        bg.alpha_composite(overlay_frame(spec, t)); bg.convert("RGB").save(f"still_{ts}.png")

def run(spec, argv):
    if len(argv) > 1 and argv[1] == "still": stills(spec, argv[2:])
    elif len(argv) > 1 and argv[1] == "render": render(spec, argv[2] if len(argv) > 2 else "out.mp4")
    else: print(__doc__)
