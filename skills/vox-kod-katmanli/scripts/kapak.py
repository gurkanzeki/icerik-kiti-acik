"""kapak — yayın kapak görseli (Shorts 1080x1920 + YouTube 1280x720), kolaj stiliyle.
    from kapak import kapak
    kapak(arka="masa.png", maskot="assets/maskot/saskin.webp", obje="props/afrika.png",
          baslik=["CETVELLE", "ÇİZİLEN DÜNYA"], muhur="O MASA HÂLÂ KURULU", cikti="kapak")
    -> kapak_shorts.png, kapak_youtube.png
Kural: başlık ≤ 3 kelime/satır, büyük ve okunur; maskotun yüzü net ve duygulu (şaşkın/gösteren); tek kırmızı vurgu.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageFilter, ImageEnhance
import vox_engine as V
from kolaj import tag, shadowed, finish_layers, _grade, INK, ANTON
RED, CREAM = (150, 22, 26), (250, 240, 220)

def _cover(im, w, h):
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    return im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))

def _fit(im, h):
    return im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)

def _sc(im, k): return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)

def _paste(dst, im, cx, cy, rot=0):
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    dst.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def _bg(arka, w, h):
    bg = _cover(Image.open(arka).convert("RGB"), w, h).filter(ImageFilter.GaussianBlur(3))
    bg = ImageEnhance.Brightness(ImageEnhance.Contrast(bg).enhance(1.1)).enhance(0.62)
    return bg.convert("RGBA")

def kapak(arka, maskot, baslik, muhur=None, obje=None, cikti="kapak"):
    vig, gr = finish_layers()
    # --- Shorts 1080x1920
    W, H = 1080, 1920; fr = _bg(arka, W, H)
    if obje: _paste(fr, shadowed(_grade(_fit(Image.open(obje).convert("RGBA"), 720)), (14, 20), 16, 0.6), 330, 1150, -8)
    m = shadowed(_grade(_fit(Image.open(maskot).convert("RGBA"), 1050)), (16, 24), 18, 0.6)
    _paste(fr, m, 700, 1350)
    y = 300
    for i, line in enumerate(baslik):
        t = tag(line, 104 if i == 0 else 92, INK if i % 2 == 0 else CREAM, (236, 226, 200) if i % 2 == 0 else RED)
        _paste(fr, t, 540, y, (-3, 2.5, -2)[i % 3]); y += t.height * 0.92
    if muhur: _paste(fr, tag(muhur, 52, CREAM, RED, tape=False, seed=21), 540, 1790, 4)
    fr.alpha_composite(vig.resize((W, H))); fr.convert("RGB").save(f"{cikti}_shorts.png", quality=95)
    # --- YouTube 1280x720
    W, H = 1280, 720; fr = _bg(arka, W, H)
    if obje: _paste(fr, shadowed(_grade(_fit(Image.open(obje).convert("RGBA"), 470)), (10, 14), 12, 0.6), 1090, 470, 8)
    _paste(fr, shadowed(_grade(_fit(Image.open(maskot).convert("RGBA"), 700)), (12, 18), 14, 0.6), 900, 420)
    y = 190
    for i, line in enumerate(baslik):
        t = _sc(tag(line, 76 if i == 0 else 66, INK if i % 2 == 0 else CREAM, (236, 226, 200) if i % 2 == 0 else RED), 0.8)
        _paste(fr, t, 360, y, (-3, 2.5, -2)[i % 3]); y += t.height * 0.95
    if muhur: _paste(fr, _sc(tag(muhur, 40, CREAM, RED, tape=False, seed=21), 0.8), 360, y + 50, 4)
    fr.alpha_composite(vig.resize((W, H))); fr.convert("RGB").save(f"{cikti}_youtube.png", quality=95)
    return f"{cikti}_shorts.png", f"{cikti}_youtube.png"

if __name__ == "__main__":
    print(kapak(*sys.argv[1:3], baslik=sys.argv[3].split("|"), muhur=sys.argv[4] if len(sys.argv) > 4 else None,
                obje=sys.argv[5] if len(sys.argv) > 5 else None))
