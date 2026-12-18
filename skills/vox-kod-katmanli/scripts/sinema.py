"""sinema — kâğıt sahnelere sinema dili: ışık (masa lambası + hareketli gölgeler), duygu kamerası,
naif geçişler (3D sayfa çevirme, figürün sayfayı çekmesi, yırtık iris), renk/duygu tonu.

    from sinema import *
    S = Sahne(12); ... (sahne.py)
    lamba = Isik(x=200, y=150, guc=[(0, 0), (1.0, 0), (1.05, 1)], titreme=[(0, 0), (7, 0.6), (8, 0)])
    S.isik = lamba                                   # Sahne.ciz ışığı ve gölgeleri uygular (sahne.py içinde kancalı)
    S.kamera(duygu_kamera("merak", 1.5, 5, hedef=yuz(dipl)) + duygu_kamera("huzun", 5, 8.5, hedef=yuz(ben)))
    S.renk([(0, dict(doygunluk=1.0)), (5, dict(doygunluk=1.0)), (6.5, dict(doygunluk=0.6))])
    kare = gecis_sayfa(eski, yeni, p) | gecis_cek(eski, yeni, p, figur) | gecis_iris(eski, yeni, p)

Duygular: huzun (yüze yavaş yaklaşma, sığ odak, soluk renk), merak (yandan kayış + odak kaydırma),
gerilim (vertigo zoom, el titremesi), sok (ani zoom + sarsıntı), umut (yavaş geri çekilme, ışık açılır),
tarih (yavaş pan, sepya). Müzik/ambiyans: spec["muzik_kesit"], spec["ambiyans"] (vox_engine.mix_audio).
"""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance, ImageChops
import vox_engine as V
from vox_engine import W, H, K, P, clamp
from kolaj import torn_mask, paper_tex, shadowed, persp_y
from sahne import _kf, _ease

# ---------------------------------------------------------------- ışık
class Isik:
    """Nokta ışık (masa lambası). x, y tasarım koordinatı (merkez 0,0). guc/titreme anahtar kareli."""
    def __init__(self, x, y, guc=1.0, titreme=0.0, renk=(255, 196, 120), yaricap=620, ortam=0.42, golge=True, tohum=5):
        self.x, self.y, self.guc_k, self.tit_k, self.renk, self.r, self.ortam, self.golge = x, y, guc, titreme, renk, yaricap, ortam, golge
        self._map = {}; self.rnd = np.random.default_rng(tohum); self._noise = self.rnd.random(4000)
    def guc(self, t):
        g = _kf(self.guc_k, t, 1.0) if isinstance(self.guc_k, list) else self.guc_k
        tt = _kf(self.tit_k, t, 0.0) if isinstance(self.tit_k, list) else self.tit_k
        if tt > 0:                                                    # eski ampul titremesi: ani düşüşler + vızıltı
            n = self._noise[int(t * 24) % 4000]; drop = 1.0 if n > 0.12 * tt * 3 else 0.15
            g *= (1 - 0.18 * tt * abs(math.sin(t * 47))) * drop
        return max(0.0, g)
    def harita(self, sx, sy):
        """Ekran konumunda (sx, sy piksel) ışık düşüşü haritası (H, W) — önbellekli."""
        k = (int(sx) // 6, int(sy) // 6)
        if k not in self._map:
            if len(self._map) > 60: self._map.clear()
            yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32) * 4
            d = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2) / P(self.r)
            m = np.clip(1 - d, 0, 1) ** 1.8
            self._map[k] = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32) / 255
        return self._map[k]

def isik_uygula(fr, isik, t, cam):
    """Kareyi karart (ortam) + lambanın sıcak ışığını ekle + ampul parlaması."""
    g = isik.guc(t)
    sx, sy = W / 2 + P(isik.x - cam["x"] * 0.9) * cam["zoom"], H / 2 + P(isik.y - cam["y"] * 0.9) * cam["zoom"]
    m = isik.harita(sx, sy)
    a = np.asarray(fr).astype(np.float32); rgb = a[..., :3]
    col = np.array(isik.renk, np.float32) / 255
    L = isik.ortam + g * m[..., None] * (1.25 * col + 0.15)
    a[..., :3] = np.clip(rgb * L, 0, 255)
    out = Image.fromarray(a.astype(np.uint8), "RGBA")
    if g > 0.05:                                                       # ampul halesi
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); r = P(70) * (0.6 + 0.4 * g)
        ImageDraw.Draw(glow).ellipse([sx - r, sy - r, sx + r, sy + r], fill=isik.renk + (int(150 * g),))
        out.alpha_composite(glow.filter(ImageFilter.GaussianBlur(P(40))))
    return out

def golge_cizgi(fr, im, sx, sy, s, isik, t, cam, yer_y):
    """Objenin lambaya göre düşen gölgesi: ışıktan uzağa uzar, ışık gücü ve mesafeyle değişir."""
    g = isik.guc(t)
    if g < 0.05 or not isik.golge: return
    lx, ly = W / 2 + P(isik.x - cam["x"] * 0.9) * cam["zoom"], H / 2 + P(isik.y - cam["y"] * 0.9) * cam["zoom"]
    ox, oy = sx - lx, sy - ly; d = math.hypot(ox, oy) + 1e-6
    boy = clamp(P(260) / d, 0.25, 1.2)                                  # lambaya yakın obje -> uzun gölge
    a = im.getchannel("A").point(lambda v: int(v * 0.55 * min(1.0, g)))
    sh = Image.new("RGBA", im.size, (12, 6, 2, 255)); sh.putalpha(a)
    w2, h2 = max(1, int(im.width * s)), max(1, int(im.height * s * 0.45 * boy + 1))
    sh = sh.resize((w2, h2), Image.BILINEAR).filter(ImageFilter.GaussianBlur(P(6)))
    shear = clamp(ox / d * 1.4, -1.2, 1.2)                             # ışığın tersine eğ
    sh = sh.transform((w2 + int(abs(shear) * h2), h2), Image.AFFINE, (1, shear, -shear * h2 if shear > 0 else 0, 0, 1, 0), Image.BILINEAR)
    fr.alpha_composite(sh, (int(sx - sh.width / 2 + ox / d * P(30)), int(yer_y - sh.height + P(8))))

# ---------------------------------------------------------------- duygu kamerası
def yuz(katman, oran=0.36):
    """Bir figür katmanının yüz noktası (x, y, z) — yüze zoom için hedef."""
    _, im = katman.k.frame(0); h = im.height / K * katman.olcek
    return (katman.x, katman.y - h * oran, katman.z)

def duygu_kamera(tur, t0, t1, hedef=(0, 0, 1.0), siddet=1.0, bas=None):
    """Duyguya göre kamera anahtar kareleri. hedef=(x, y, z). bas: başlangıç durumu (dict)."""
    hx, hy, hz = hedef; s = siddet; b = dict(x=0, y=0, zoom=1.0, rot=0.0, focus=1.0, dof=1.0)
    if bas: b.update(bas)
    m = (t0 + t1) / 2
    if tur == "huzun":     # yüze yavaş, sığ odak, hafif eğik
        return [(t0, b), (t1, dict(x=hx * 0.9, y=hy * 0.9, zoom=1 + 0.75 * s, rot=-1.2 * s, focus=hz, dof=1.6))]
    if tur == "merak":     # yandan kayış + odak hedefe
        return [(t0, dict(b, x=b["x"] - 110 * s)), (m, dict(b, x=hx - 30, zoom=1.08, focus=b["focus"])),
                (t1, dict(x=hx + 40 * s, y=hy * 0.4, zoom=1.18, rot=0.6, focus=hz, dof=1.2))]
    if tur == "gerilim":   # vertigo: zoom artar, alan derinliği aşırı
        return [(t0, b), (t1, dict(x=hx * 0.7, y=hy * 0.7, zoom=1 + 0.55 * s, rot=1.5 * s, focus=hz, dof=2.2))]
    if tur == "sok":       # ani zoom
        return [(t0, b), (t0 + 0.22, dict(x=hx, y=hy, zoom=1 + 0.9 * s, rot=-2.5, focus=hz, dof=1.4)), (t1, dict(x=hx, y=hy, zoom=1 + 0.8 * s, rot=-2, focus=hz, dof=1.4))]
    if tur == "umut":      # yavaş geri çekil, her şey netleşir
        return [(t0, b), (t1, dict(x=0, y=-30, zoom=0.98, rot=0, focus=1.0, dof=0.5))]
    if tur == "tarih":     # ağır pan
        return [(t0, dict(b, x=-90)), (t1, dict(b, x=90, zoom=1.06))]
    return [(t0, b), (t1, b)]

def titreme_icin(tur):
    return {"gerilim": 2.2, "sok": 2.8, "huzun": 0.5, "umut": 0.4, "merak": 0.9}.get(tur, 1.0)

def renk_tonu(fr, d):
    """d: dict(doygunluk, parlaklik, sicaklik)  — duygu rengi."""
    if abs(d.get("doygunluk", 1) - 1) > 0.01: fr = ImageEnhance.Color(fr).enhance(d["doygunluk"])
    if abs(d.get("parlaklik", 1) - 1) > 0.01: fr = ImageEnhance.Brightness(fr).enhance(d["parlaklik"])
    sc = d.get("sicaklik", 0.0)
    if abs(sc) > 0.01:
        a = np.asarray(fr).astype(np.float32); a[..., 0] *= 1 + 0.08 * sc; a[..., 2] *= 1 - 0.10 * sc
        fr = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    return fr

# ---------------------------------------------------------------- naif geçişler
def _rgba(im): return (im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS)).convert("RGBA")

def gecis_sayfa(eski, yeni, p):
    """3D sayfa çevirme: eski kare sol kenarından dönerek kalkar, arkası kâğıt; alttan yeni sahne."""
    eski, out = _rgba(eski), _rgba(yeni).copy()
    e = _ease(p); ang = e * math.pi
    if ang < math.pi / 2:
        pg = persp_y(eski, -ang, k=0.22)
    else:                                                               # sayfanın arkası
        back = paper_tex(W, H, (226, 212, 182), 8).copy(); pg = persp_y(back, -(math.pi - ang), k=0.22)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, int(140 * math.sin(ang))))  # kalkan sayfanın gölgesi
    out.alpha_composite(sh)
    x0 = 0 if ang < math.pi / 2 else W - pg.width - 0
    if ang >= math.pi / 2: x0 = 0                                       # sol kenara menteşeli
    out.alpha_composite(pg, (x0, (H - pg.height) // 2))
    return out

def gecis_iris(eski, yeni, p, tohum=3):
    """Yırtık kenarlı daire büyüyerek yeni sahneyi açar."""
    eski, yeni = _rgba(eski), _rgba(yeni); e = _ease(p, "in") if p < 0.5 else _ease(p)
    r = int(max(4, e * math.hypot(W, H)))
    m = Image.new("L", (W, H), 0); tm = torn_mask(2 * r, 2 * r, tohum, amp=P(18), step=P(10)).resize((2 * r, 2 * r))
    m.paste(tm, (W // 2 - r, H // 2 - r))
    out = eski.copy(); rim = Image.new("RGBA", (W, H), (240, 230, 205, 255)); rim.putalpha(m.filter(ImageFilter.MaxFilter(11)))
    out.alpha_composite(rim); y2 = yeni.copy(); y2.putalpha(m); out.alpha_composite(y2)
    return out

def gecis_cek(eski, yeni, p, figur=None, figur_h=520):
    """Kâğıt figür yeni sayfayı sağdan çekip getirir (obje sahneyi yönetir). figur: RGBA (çekme pozu)."""
    eski, yeni = _rgba(eski), _rgba(yeni); e = _ease(p, "io")
    x = int(W * (1 - e))                                                 # yeni sayfanın sol kenarı
    out = eski.copy()
    m = torn_mask(W + P(40), H, 21, amp=P(16), step=P(12)).crop((0, 0, W, H))
    pg = yeni.copy(); pg.putalpha(m)
    sh = shadowed(pg, (-P(18), P(6)), P(16), 0.6)
    out.alpha_composite(sh, (x - P(48), -P(48)))
    if figur is not None and 0.02 < p < 0.98:
        f = figur.resize((int(figur.width * P(figur_h) / figur.height), P(figur_h)), Image.LANCZOS)
        bob = abs(math.sin(p * 18)) * P(10)
        out.alpha_composite(shadowed(f, (P(8), P(12)), P(10), 0.5), (int(x - f.width * 0.55), int(H * 0.62 - f.height / 2 - bob)))
    return out
