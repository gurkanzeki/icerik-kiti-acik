"""sahne — 3D kâğıt objelerle olay örgüsüne göre sahne + sanal kamera (2.5D).

Fikir: her katmanın bir derinliği (z) var. z=1 kamera odak düzlemi; z>1 uzak (arka plan), z<1 yakın (ön plan).
Kamera hareket edince katmanlar 1/z oranında kayar (paralaks), zoom'da yakınlar daha çok büyür.
Odak (focus_z) dışında kalan katmanlar derinlik farkına göre bulanıklaşır (alan derinliği / rack focus).

Kullanım (bir kolaj bloğunun draw fonksiyonu yerine ya da tek başına):
    from sahne import *
    S = Sahne(dur=6.0)
    S.ekle("masa",  Duz("clips_still.png"), z=3.0, x=0, y=0, olcek=1.25)          # uzak plan
    S.ekle("dipl",  prop("propv/diplomatlar", 300, walk=True), z=1.0,
           yol=[(0.0, -420, 120), (3.0, 60, 120)], yuru=True)                      # orta plan, yürür
    S.ekle("tac",   prop("props/tac.png", 220), z=0.55, x=230, y=330)             # ön plan (bulanık)
    S.kamera([(0, dict(x=-120, zoom=1.0, focus=1.0)), (6, dict(x=80, zoom=1.18, focus=0.55, rot=-1.5))])
    S.toz(adet=60)                                                                # ön planda uçuşan toz
    frame = S.ciz(t)                                                              # 1080x1920 RGBA
    S.sesler(lib)  -> [(t, "file:...")]   # yürüyüş adımları + kamera hareketleri için SFX listesi

Koordinatlar tasarım biriminde (720x1280, merkez 0,0). Kolay geçişler: ease ile anahtar kareler.
"""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
import vox_engine as V
from vox_engine import W, H, K, P, clamp
from kolaj import Prop, persp_y, _grade

def _ease(u, kind="io"):
    u = clamp(u)
    if kind == "lin": return u
    if kind == "out": return 1 - (1 - u) ** 3
    if kind == "in": return u ** 3
    return u * u * (3 - 2 * u) if kind == "io" else u

def _kf(keys, t, default):
    """Anahtar kare enterpolasyonu. keys: [(t, deger|dict)], değerler sayı ya da dict."""
    if not keys: return default
    if t <= keys[0][0]: return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t0 <= t <= t1:
            u = _ease((t - t0) / max(1e-6, t1 - t0))
            if isinstance(a, dict): return {k: a.get(k, b.get(k)) + (b.get(k, a.get(k)) - a.get(k, b.get(k))) * u for k in set(a) | set(b)}
            if isinstance(a, tuple): return tuple(x + (y - x) * u for x, y in zip(a, b))
            return a + (b - a) * u
    return keys[-1][1]

class Duz:
    """Sabit görsel katman (arka plan fotoğrafı, klip karesi, kâğıt doku)."""
    def __init__(self, src, genislik=None):
        im = src if isinstance(src, Image.Image) else Image.open(src)
        im = im.convert("RGBA")
        if genislik: s = P(genislik) / im.width; im = im.resize((P(genislik), int(im.height * s)), Image.LANCZOS)
        self.im = im
    def frame(self, t): return 0, self.im

class CanliKlip:
    """Bloğun kendi AI klibi, canlı arka plan katmanı olarak (kolaj compose her karede .im'i günceller)."""
    canli = True
    def __init__(self): self.im = None
    def frame(self, t): return 0, self.im

class Katman:
    def __init__(self, ad, kaynak, z=1.0, x=0.0, y=0.0, olcek=1.0, rot=0.0, yol=None, yuru=False, adim=0.42,
                 giris=None, cikis=None, flip_giris=False, golge=True, salinim=1.0):
        self.ad, self.k, self.z, self.x, self.y, self.olcek, self.rot = ad, kaynak, z, x, y, olcek, rot
        self.yol = yol or []          # [(t, x, y) | (t, x, y, z) | (t, x, y, z, rot)]
        self.yuru, self.adim = yuru, adim
        self.giris, self.cikis, self.flip_giris = giris, cikis, flip_giris
        self.golge, self.salinim = golge, salinim
        self._blur = {}
    def durum(self, t):
        x, y, z, r = self.x, self.y, self.z, self.rot
        if self.yol:                                                   # (t, x, y[, z[, rot]]) -> (x, y, z, rot)
            keys = [(k[0], (k[1], k[2], k[3] if len(k) > 3 else self.z, k[4] if len(k) > 4 else self.rot)) for k in self.yol]
            x, y, z, r = _kf(keys, t, (x, y, z, r))
        bob = 0.0
        if self.yuru and self.yol and self.yol[0][0] <= t <= self.yol[-1][0]:
            ph = (t - self.yol[0][0]) / self.adim * math.pi
            bob = abs(math.sin(ph)) * 14; r += math.sin(ph) * 2.2          # adım zıplaması + yalpalama
        return x, y - bob, z, r

class Sahne:
    def __init__(self, dur, arka=(18, 12, 8)):
        self.dur, self.arka = dur, arka; self.kat = []; self.kam = []; self._toz = None; self.titreme = 1.0
        self.isik = None; self.renk_k = None          # sinema.Isik ve renk tonu anahtar kareleri
    def renk(self, keys): self.renk_k = keys
    def ekle(self, ad, kaynak, **kw):
        k = Katman(ad, kaynak, **kw); self.kat.append(k); return k
    def kamera(self, keys): self.kam = keys
    def toz(self, adet=50, tohum=3):
        r = random.Random(tohum)
        self._toz = [(r.uniform(-420, 420), r.uniform(-700, 700), r.uniform(0.35, 0.8), r.uniform(1.5, 4.5), r.uniform(0, 6.28)) for _ in range(adet)]

    def _cam(self, t):
        c = dict(x=0.0, y=0.0, zoom=1.0, rot=0.0, focus=1.0, dof=1.0)
        if self.kam: c.update(_kf(self.kam, t, c))
        sh = _kf(self.titreme, t, 1.0) if isinstance(self.titreme, list) else self.titreme   # el kamerası titremesi
        c["x"] += (math.sin(t * 1.7) + 0.5 * math.sin(t * 3.1 + 1)) * 2.2 * sh
        c["y"] += (math.cos(t * 1.3) + 0.5 * math.sin(t * 2.7)) * 1.8 * sh
        c["rot"] += math.sin(t * 0.9) * 0.25 * sh
        return c

    def ciz(self, t, taban=None):
        fr = taban.copy() if taban is not None else Image.new("RGBA", (W, H), self.arka + (255,))
        c = self._cam(t)
        for L in sorted(self.kat, key=lambda k: -k.durum(t)[2]):          # uzaktan yakına
            x, y, z, r = L.durum(t)
            if L.giris is not None and t < L.giris: continue
            a = 1.0
            if L.giris is not None: a = clamp((t - L.giris) / 0.35)
            if L.cikis is not None and t > L.cikis: a *= 1 - clamp((t - L.cikis) / 0.35)
            if a <= 0.01: continue
            pz = 1.0 / max(0.15, z)                                       # paralaks ve ölçek katsayısı
            s = L.olcek * (1 + (c["zoom"] - 1) * pz) * (0.75 + 0.25 * pz)
            sx = (x - c["x"] * pz) * (1 + (c["zoom"] - 1) * pz); sy = (y - c["y"] * pz) * (1 + (c["zoom"] - 1) * pz)
            _, im = L.k.frame(t)
            if L.flip_giris and L.giris is not None and t < L.giris + 0.6:
                u = _ease((t - L.giris) / 0.6, "out"); im = persp_y(im, (1 - u) * math.pi * 0.85)
            bl = abs(math.log(max(0.15, z) / max(0.15, c["focus"]))) * 5.5 * c["dof"]   # odak dışı bulanıklık
            if bl > 0.6 and getattr(L.k, "canli", False):                   # canlı klip: her kare yeni, önbellek yok
                im = im.filter(ImageFilter.GaussianBlur(P(round(bl))))
            elif bl > 0.6:
                key = (L.k.frame(t)[0], round(bl))                         # kare indeksi + bulanıklık (id KULLANMA)                                  # video karesi değişince yeniden hesaplanır
                if key not in L._blur:
                    if len(L._blur) > 90: L._blur.clear()
                    L._blur[key] = im.filter(ImageFilter.GaussianBlur(P(round(bl))))
                im = L._blur[key]
            if isinstance(L.k, Prop) and not L.yol and L.salinim:          # yaşayan obje: nefes + hafif salınım
                ph = (hash(L.ad) % 100) / 15.0
                s *= 1 + 0.010 * L.salinim * math.sin(t * 2.0 + ph); r += math.sin(t * 0.8 + ph) * 0.7 * L.salinim
            if self.isik is not None and isinstance(L.k, Prop) and L.golge:  # lambaya göre düşen gölge
                from sinema import golge_cizgi
                golge_cizgi(fr, im, P(360 + sx), P(640 + sy), s, self.isik, t, c, P(640 + sy) + im.height * s / 2)
            if isinstance(L.k, Prop) and L.yol:                            # yürüyen/hareket eden objeye temas gölgesi
                g = L.k.ground(int(im.width * s))
                V.paste(fr, g, 360 + sx, 640 + sy + im.height * s / K / 2 - 6, 1, 0, a * 0.8)
            V.paste(fr, im, 360 + sx, 640 + sy, s, r + c["rot"] * 0.5 * pz, a)
        if self._toz:                                                      # ön plan toz/kâğıt kırıntısı
            d = ImageDraw.Draw(fr)
            for px, py, z, rad, ph in self._toz:
                pz = 1 / z; X = 360 + (px - c["x"] * pz * 1.6 + math.sin(t * 0.6 + ph) * 18) * c["zoom"]
                Y = 640 + ((py - c["y"] * pz + t * 22) % 1400 - 700) * c["zoom"]
                rr = P(rad * pz * 0.6); al = int(90 + 60 * math.sin(t * 2 + ph))
                d.ellipse([P(X) - rr, P(Y) - rr, P(X) + rr, P(Y) + rr], fill=(245, 230, 200, max(0, al)))
        if self.isik is not None:                                          # sahne ışığı (lamba) + ortam karanlığı
            from sinema import isik_uygula
            fr = isik_uygula(fr, self.isik, t, c)
        if abs(c["rot"]) > 0.05 or abs(c["zoom"] - 1) > 1e-3:              # kamera dönüşü tüm kareye
            ra = math.radians(abs(c["rot"])); k = math.cos(ra) + math.sin(ra) * H / W   # köşe açılmasın diye büyüt
            fr = fr.rotate(c["rot"], resample=Image.BICUBIC, center=(W / 2, H / 2))
            cw, ch = W / k, H / k; fr = fr.resize((W, H), Image.BICUBIC, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
        if self.renk_k:                                                    # duygu rengi (doygunluk/parlaklık/sıcaklık)
            from sinema import renk_tonu
            fr = renk_tonu(fr, _kf(self.renk_k, t, {}))
        return fr

    def sesler(self, lib, kazanc=0.5):
        """Yürüyen katmanların her adımına ayak sesi + yolu olan katmanlara swish."""
        out = []
        for L in self.kat:
            if L.yuru and L.yol and "walk" in lib:
                t0, t1 = L.yol[0][0], L.yol[-1][0]
                out.append((t0, f"file:{lib['walk']}@{kazanc}#{max(0.3, t1 - t0):.2f}"))
            elif L.yol and "swish" in lib and abs(L.yol[-1][1] - L.yol[0][1]) > 200:
                out.append((L.yol[0][0], f"file:{lib['swish']}@0.45"))
            if L.giris is not None and "popup_fold" in lib and L.flip_giris:
                out.append((L.giris, f"file:{lib['popup_fold']}@0.5"))
        return out
