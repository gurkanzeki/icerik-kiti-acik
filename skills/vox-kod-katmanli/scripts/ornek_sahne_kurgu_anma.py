"""Bavuldaki İsim — 2. Dünya Savaşı anma videosu. Sahne tabanlı kurgu (kâğıt diorama + sinema dili).
    python3 -I ww2.py still 3 20 ...      |      python3 -I ww2.py render out.mp4
"""
import sys, os, json, math, subprocess
SK = "/home/user/skills/vox-kod-katmanli"; sys.path.insert(0, SK + "/scripts")
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import vox_engine as V
from vox_engine import W, H, K, P, clamp, prog, ease_out_cubic, load_narration, narration_block, Times
from sahne import Sahne, Duz
import kolaj
from kolaj import prop, tag, anim, SFX_LIB, finish_layers, caption, INK, ELITE, ANTON
from sinema import Isik, duygu_kamera, yuz, gecis_sayfa, gecis_iris
A = SK + "/assets/"; L = SFX_LIB
kolaj.LIME = (255, 214, 150, 255)                 # saygılı ton: aktif kelime sıcak krem (yeşil değil)
RED, CREAM = (128, 20, 24), (246, 236, 214)

NAR = load_narration("anlatim.json")
BL = [narration_block(NAR, i, "sessiz.wav", lambda *a: None) for i in range(len(NAR["blocks"]))]
BST = [b["start"] for b in NAR["blocks"]]; DUR = NAR["duration"]

# ---------------------------------------------------------------- video arka plan (ping-pong döngü)
class Video:
    def __init__(self, mp4, genislik=760):
        self.d = os.path.splitext(mp4)[0] + "_kare"; self.g = genislik; self._c = {}
        if not os.path.isdir(self.d):
            os.makedirs(self.d); subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", "fps=30,scale=720:1280", "-q:v", "3", self.d + "/%04d.jpg"], check=True)
        self.n = len(os.listdir(self.d))
    def frame(self, t):
        m = 2 * self.n - 2; i = int(t * 30) % m; i = m - i if i >= self.n else i
        if i not in self._c:
            if len(self._c) > 12: self._c.clear()
            im = Image.open(f"{self.d}/{i + 1:04d}.jpg").convert("RGBA"); s = P(self.g) / im.width
            self._c[i] = im.resize((P(self.g), int(im.height * s)), Image.BILINEAR)
        return i, self._c[i]

def T_(txt, size=44, red=False, font=ANTON):
    return tag(txt, size, CREAM if red else INK, RED if red else (232, 222, 196), font=font)
def num(v, fmt, size=84, red=False):
    return tag(fmt(v), size, CREAM if red else INK, RED if red else (232, 222, 196), tape=False, seed=7)
def count(fr, t, t0, dur, a, b, fmt, x, y, size=84, red=False, out=None, rot=-2):
    if t < t0: return
    v = a + (b - a) * ease_out_cubic(prog(t, t0, dur))
    anim(fr, num(v, fmt, size, red), x, y, t, t0, "fade", rot, 0.5, out=out, drift=0.5)
def src(fr, t, t0, txt, out=None):
    anim(fr, tag("Kaynak: " + txt, 15, INK, font=ELITE, tape=False), 360, 1205, t, t0, "fade", 0, 0.5, out=out, drift=0)
def nokta(fr, t, t0, out):          # "her 33 kişiden biri": 33 kâğıt figür, biri kırmızı
    if t < t0 or (out and t > out + 0.4): return
    a = clamp((t - t0) / 0.5) * (1 - clamp((t - out) / 0.4) if out else 1)
    d = ImageDraw.Draw(fr)
    for i in range(33):
        r, c = divmod(i, 11); x, y = 360 - 5 * 48 + c * 48, 300 + r * 70
        if prog(t, t0 + i * 0.03, 0.2) <= 0: continue
        col = (178, 34, 34, int(255 * a)) if i == 20 else (232, 222, 196, int(230 * a))
        d.ellipse([P(x - 9), P(y - 30), P(x + 9), P(y - 12)], fill=col)               # baş
        d.rounded_rectangle([P(x - 14), P(y - 10), P(x + 14), P(y + 26)], P(8), fill=col)  # gövde

WT = [(w, round(BST[i] + s, 2)) for i, b in enumerate(NAR["blocks"]) for w, s, e in b["words"]]
def tw(sub, after=0.0):
    for w, t in WT:
        if t >= after - 0.01 and w.lower().startswith(sub.lower()): return t
    raise KeyError(sub)

# ---------------------------------------------------------------- sınırlar
B = [0.0, tw("Evinde") - 0.15, tw("Kiev") - 0.3, tw("Bu", 51) - 0.15, tw("Holokost") - 0.15, tw("Bunların") - 0.2,
     tw("Savaşın") - 0.2, tw("Ama", 79) - 0.15, tw("6", 92) - 0.2, DUR]
GEC = {1: ("sayfa", 0.7), 2: ("iris", 1.0), 3: ("sayfa", 0.7), 4: ("sayfa", 0.7), 5: ("iris", 0.9), 6: ("karar", 0.8), 7: ("sayfa", 0.7), 8: ("iris", 1.0)}

# ---------------------------------------------------------------- sahneler
def s_peron():
    S = Sahne(B[1] + 1)
    S.ekle("bg", Video("clips/peron.mp4"), z=2.2, y=-20)
    bav = S.ekle("bavul", prop("props/bavul.png", 230), z=0.85, x=130, y=360, giris=0.5, flip_giris=True)
    S.ekle("ben", prop(A + "maskot/saygi.webp", 430), z=1.15, x=-175, y=250, giris=tw("Abi") - 0.2)
    S.isik = Isik(x=195, y=-70, guc=[(0, 0.75), (40, 0.75)], titreme=[(0, 0.15)], ortam=0.62, yaricap=560)
    S.kamera(duygu_kamera("tarih", 0, 8, bas=dict(zoom=1.05)) +
             duygu_kamera("merak", 8, tw("bakalım"), hedef=(130, 330, 0.85), bas=dict(x=90, zoom=1.06)) +
             [(tw("1939") - 0.5, dict(x=0, y=-40, zoom=1.0, rot=0, focus=2.2, dof=0.7)), (B[1] + 1, dict(x=-30, y=-60, zoom=1.04, rot=0.5, focus=2.2, dof=0.7))])
    S.renk([(0, dict(doygunluk=0.85)), (tw("1939"), dict(doygunluk=0.85, parlaklik=1.0)), (tw("1939") + 1, dict(doygunluk=0.6, parlaklik=0.72))])
    S.titreme = 0.6; S.toz(35); return S

def s_kusatma():
    S = Sahne(B[2] - B[1] + 1.2)
    S.ekle("bg", Video("clips/kusatma.mp4"), z=2.2, y=-20)
    k = S.ekle("kuyruk", prop("props/kuyruk.png", 250), z=1.0, x=10, y=330, giris=0.2)
    S.kamera(duygu_kamera("tarih", 0, 3.5, bas=dict(zoom=1.04)) + duygu_kamera("huzun", 3.5, B[2] - B[1] + 1.2, hedef=(40, 300, 1.0), siddet=0.7, bas=dict(x=90, zoom=1.06)))
    S.renk([(0, dict(doygunluk=0.75, sicaklik=-0.5)), (6, dict(doygunluk=0.55, sicaklik=-0.7, parlaklik=0.9))])
    S.titreme = 0.5; S.toz(70); return S

def s_vadi():
    S = Sahne(B[3] - B[2] + 1.2)
    S.ekle("bg", Video("clips/vadi.mp4"), z=2.0, y=-10)
    S.kamera([(0, dict(x=0, y=0, zoom=1.0, focus=2.0, dof=0.5)), (B[3] - B[2] + 1.2, dict(x=0, y=60, zoom=1.22, focus=2.0, dof=0.5, rot=-0.6))])
    S.renk([(0, dict(doygunluk=0.55, parlaklik=0.85))]); S.titreme = 0.3; S.toz(25); return S

def s_buro(dur, titr_t=None):
    S = Sahne(dur)
    S.ekle("bg", Duz("raw/bg_buro.png", genislik=760), z=2.0, y=-20)
    m = S.ekle("memur", prop("props/memur.png", 430), z=1.0, x=-40, y=250, salinim=0.4)
    S.isik = Isik(x=215, y=-110, guc=[(0, 1.0)], titreme=[(0, 0.0)] + ([(titr_t, 0.0), (titr_t + 0.3, 0.6)] if titr_t else []), ortam=0.36, yaricap=600)
    S.kamera(duygu_kamera("gerilim", 0, dur, hedef=yuz(m), siddet=0.8, bas=dict(zoom=1.02)))
    S.titreme = 0.8; S.renk([(0, dict(doygunluk=0.75))]); return S

def s_vagon():
    S = Sahne(B[5] - B[4] + 1.2)
    S.ekle("bg", Video("clips/peron.mp4"), z=2.2, y=-20)
    S.ekle("vagon", prop("props/vagon.png", 260), z=1.0, yol=[(0.2, -760, 210), (B[5] - B[4] + 1.0, 560, 210)])
    S.kamera(duygu_kamera("tarih", 0, B[5] - B[4] + 1.2, bas=dict(zoom=1.08)))
    S.renk([(0, dict(doygunluk=0.4, parlaklik=0.75))]); S.titreme = 0.5; S.toz(30); return S

def s_ayakkabi():
    d = B[6] - B[5] + 1.2; S = Sahne(d)
    S.ekle("bg", Duz("raw/bg_anit.png", genislik=780), z=3.0, y=-30)
    one = S.ekle("cift", prop("props/ayakkabi.png", 200), z=0.9, x=0, y=330, giris=0.3, salinim=0.2)
    t8 = tw("ayakkabısı") - B[5] - 1.6
    for i in range(18):
        r, c = divmod(i, 6)
        S.ekle(f"a{i}", prop("props/ayakkabi.png", 70), z=1.25, x=-250 + c * 100, y=40 + r * 70, giris=t8 + i * 0.07, salinim=0.0, golge=False)
    S.kamera(duygu_kamera("huzun", 0, t8, hedef=(0, 300, 0.9), siddet=0.6) + [(t8 + 0.4, dict(x=0, y=80, zoom=1.0, rot=0, focus=1.25, dof=0.9)), (d, dict(x=0, y=60, zoom=1.06, focus=1.25, dof=0.9))])
    S.isik = Isik(x=-230, y=330, guc=[(0, 0.7)], titreme=[(0, 0.25)], ortam=0.55, yaricap=700, renk=(255, 180, 100))
    S.renk([(0, dict(doygunluk=0.7))]); S.titreme = 0.4; return S

def s_sehir():
    d = B[7] - B[6] + 1.2; S = Sahne(d); tf = tw("silindi") - B[6]
    S.ekle("bg", Video("clips/kusatma.mp4"), z=2.2, y=-20)
    S.kamera([(0, dict(x=0, y=0, zoom=1.0, focus=2.2, dof=0.4)), (tf, dict(x=0, y=-20, zoom=1.08, focus=2.2, dof=0.4)), (d, dict(x=0, y=-30, zoom=1.12, focus=2.2, dof=0.6))])
    S.renk([(0, dict(doygunluk=0.15, parlaklik=0.85)), (tf - 0.01, dict(doygunluk=0.15, parlaklik=0.85)), (tf + 0.6, dict(doygunluk=0.5, parlaklik=0.55, sicaklik=0.9)), (d, dict(doygunluk=0.4, parlaklik=0.5, sicaklik=0.9))])
    S.titreme = [(0, 0.3), (tf, 0.3), (tf + 0.05, 4.0), (tf + 0.9, 0.4)]; S.toz(120, tohum=9); S._tf = tf; return S

def s_anit():
    d = DUR - B[8] + 0.2; S = Sahne(d)
    S.ekle("bg", Video("clips/anit.mp4"), z=2.2, y=-20)
    ben = S.ekle("ben", prop(A + "maskot/mum_yakma.webp", 400), z=1.0, x=-110, y=320, giris=0.3)
    S.isik = Isik(x=60, y=360, guc=[(0, 0.85)], titreme=[(0, 0.3)], ortam=0.6, yaricap=620, renk=(255, 176, 96))
    tb = tw("Beni") - B[8]
    S.kamera(duygu_kamera("tarih", 0, 3, bas=dict(zoom=1.05)) + duygu_kamera("huzun", 3, tb, hedef=yuz(ben), siddet=0.8, bas=dict(x=60, zoom=1.08)) +
             [(tb + 1.5, dict(x=0, y=0, zoom=1.0, rot=0, focus=1.0, dof=0.6)), (d, dict(x=0, y=-20, zoom=0.98, focus=1.0, dof=0.6))])
    S.renk([(0, dict(doygunluk=0.8)), (tb, dict(doygunluk=0.65)), (tb + 2, dict(doygunluk=0.85, parlaklik=1.03))]); S.titreme = 0.4; S.toz(40); return S

SC = [s_peron(), s_kusatma(), s_vadi(), s_buro(B[4] - B[3] + 1.2), s_vagon(), s_ayakkabi(), s_sehir(), s_buro(B[8] - B[7] + 1.2, titr_t=tw("imzalayıp") - B[7]), None, ]
SC[8] = s_anit()

def sahne_kare(i, t):
    return SC[i].ciz(t - B[i])

# ---------------------------------------------------------------- etiketler / bilgi (global zaman)
def bilgi(fr, t):
    if t < 1.2:
        o = prog(t, 0.6, 0.6)
        V.paste(fr, T_("BAVULDAKİ", 70), 360, 200, 1 - 0.3 * o, -3, 1 - o); V.paste(fr, T_("İSİM", 70, True), 360, 320, 1 - 0.3 * o, 2, 1 - o)
    count(fr, t, tw("3.800"), 1.0, 0, 3800, lambda v: f"{round(v):,}".replace(",", ".") + " BAVUL", 360, 190, 64, out=tw("Adını") - 0.2)
    anim(fr, T_("2.100'ÜNDE HÂLÂ BİR İSİM", 34, True), 360, 300, t, tw("2.100"), "fade", 2, 0.5, out=tw("Adını") - 0.2)
    src(fr, t, tw("3.800"), "Auschwitz-Birkenau Memorial, tarihî koleksiyon", out=tw("Adını") - 0.2)
    anim(fr, T_("1939 – 1945", 48), 360, 170, t, tw("1939"), "fade", -2, 0.5, out=tw("Bu", 24.9) - 0.1)
    count(fr, t, tw("70", 21), 1.2, 70, 85, lambda v: f"70–{round(v)} MİLYON", 360, 290, 72, red=True, out=tw("Bu", 24.9) - 0.1)
    src(fr, t, tw("70", 21), "WWII casualties derlemeleri (savaşa bağlı kıtlık dahil)", out=tw("Bu", 24.9) - 0.1)
    count(fr, t, tw("%3"), 0.8, 0, 3, lambda v: f"DÜNYA NÜFUSUNUN %{round(v)}'Ü", 360, 170, 48, out=tw("Her", 27) - 0.1)
    anim(fr, T_("HER 33 KİŞİDEN BİRİ", 46, True), 360, 170, t, tw("Her", 27), "fade", -2, 0.4, out=tw("Ölenlerin") - 0.1)
    nokta(fr, t, tw("33", 28), tw("Ölenlerin") - 0.1)
    anim(fr, T_("ÇOĞU ASKER DEĞİLDİ", 46), 360, 180, t, tw("asker") - 0.2, "fade", 2, 0.5, out=B[1] + 0.3)
    anim(fr, T_("LENİNGRAD", 56), 360, 170, t, tw("Leningrad"), "fade", -2, 0.5, out=tw("Çoğu", 42) + 0.8)
    count(fr, t, tw("872"), 1.0, 0, 872, lambda v: f"{round(v)} GÜN KUŞATMA", 360, 280, 52, out=tw("Resmî") - 0.1)
    count(fr, t, tw("670"), 1.2, 0, 670000, lambda v: f"{round(v / 1000) * 1000:,}".replace(",", ".") + " İNSAN", 360, 280, 60, red=True, out=tw("Çoğu", 42) + 0.8)
    src(fr, t, tw("Resmî"), "Sovyet resmî kaydı; bağımsız tahminler 1 milyonu aşar", out=B[2] + 0.2)
    anim(fr, T_("BABİ YAR · KİEV", 50), 360, 170, t, tw("Babi"), "fade", -2, 0.6, out=B[3])
    anim(fr, T_("29–30 EYLÜL 1941", 36), 360, 260, t, tw("günde") - 0.2, "fade", 2, 0.6, out=B[3])
    count(fr, t, tw("33.771"), 1.4, 0, 33771, lambda v: f"{round(v):,}".replace(",", "."), 360, 380, 96, red=True, out=B[3])
    src(fr, t, tw("33.771"), "USHMM — Einsatzgruppen raporları", out=B[3])
    anim(fr, tag("RAPOR — 33.771", 40, INK, font=ELITE, seed=33), 360, 180, t, tw("yazdı"), "fade", -2, 0.4, out=B[4])
    anim(fr, T_("BERLİN'E", 40), 250, 290, t, tw("Berlin"), "fade", 3, 0.4, out=B[4])
    anim(fr, tag("“BAŞARI”", 64, CREAM, RED, tape=False, seed=44), 470, 330, t, tw("başarı"), "drop", -8, out=B[4])
    count(fr, t, tw("6", 57), 1.4, 0, 6000000, lambda v: f"{round(v / 1000) * 1000:,}".replace(",", "."), 360, 190, 84, red=True, out=B[5])
    anim(fr, T_("AVRUPA YAHUDİLERİNİN 3'TE 2'Sİ", 36), 360, 300, t, tw("Avrupa'daki"), "fade", 2, 0.5, out=B[5])
    src(fr, t, tw("6", 57), "USHMM — Documenting Numbers of Victims", out=B[5])
    anim(fr, T_("1,5 MİLYON ÇOCUK", 54, True), 360, 180, t, tw("1,5") - 0.1, "fade", -2, 0.6, out=tw("Müzede") - 0.1)
    count(fr, t, tw("8", 65.5), 1.2, 0, 8000, lambda v: "≈" + f"{round(v):,}".replace(",", ".") + " ÇOCUK AYAKKABISI", 360, 180, 44, out=B[6])
    src(fr, t, tw("1,5"), "Holocaust Museum Houston; Auschwitz Memorial (AP)", out=B[6])
    tf = tw("silindi")
    if tf <= t < tf + 1.3:                                            # beyaz ışık
        a = int(255 * (1 - ease_out_cubic(prog(t, tf, 1.3)))); fr.alpha_composite(Image.new("RGBA", (W, H), (255, 252, 240, a)))
    count(fr, t, tw("140"), 1.4, 0, 140000, lambda v: "≈" + f"{round(v / 1000) * 1000:,}".replace(",", ".") + " · HİROŞİMA", 360, 200, 52, out=B[7])
    count(fr, t, tw("74"), 1.2, 0, 74000, lambda v: "≈" + f"{round(v / 1000) * 1000:,}".replace(",", ".") + " · NAGAZAKİ", 360, 300, 52, out=B[7])
    src(fr, t, tw("140"), "1945 sonu tahminleri; kaynaklara göre değişir", out=B[7])
    anim(fr, T_("SIRADAN İNSANLAR", 50), 360, 170, t, tw("Sıradan"), "fade", -2, 0.5, out=tw("Rakamlar", 89) - 0.1)
    for w, x, y, r in [("Dosya", 200, 280, -4), ("tren", 470, 270, 3)]:
        anim(fr, tag({"Dosya": "DOSYA", "tren": "TREN TARİFESİ"}[w], 34, INK, font=ANTON), x, y, t, tw(w), "fade", r, 0.4, out=tw("Rakamlar", 89) - 0.1)
    anim(fr, tag("İMZA", 60, CREAM, RED, tape=False, seed=55), 360, 380, t, tw("imzalayıp"), "drop", -6, out=tw("Rakamlar", 89) - 0.1)
    anim(fr, tag("Rakamlar büyüdükçe insan kayboluyor.", 26, INK, font=ELITE), 360, 200, t, tw("Rakamlar", 89), "fade", 0, 0.6, out=B[8] + 0.2, drift=0)
    anim(fr, T_("6.000.000 = İSTATİSTİK", 44), 360, 170, t, tw("istatistik") - 0.3, "fade", -2, 0.5, out=tw("O", 97.5) - 0.1)
    anim(fr, T_("1 İSİM = 1 HAYAT", 50, True), 360, 280, t, tw("isim", 95) - 0.1, "fade", 2, 0.5, out=tw("O", 97.5) - 0.1)
    anim(fr, tag("Beni unutma.", 68, INK, font=ELITE, seed=61), 360, 300, t, tw("Beni") - 0.15, "fade", -3, 0.9, out=tw("Sen") - 0.1)
    anim(fr, T_("SEN HANGİ İSMİ HATIRLIYORSUN?", 36), 360, 180, t, tw("Sen"), "fade", -2, 0.5)
    anim(fr, tag("Mesele Başka.", 50, INK, font=ELITE, seed=62), 360, 300, t, tw("Mesele"), "fade", 2, 0.6, drift=0)

def kare(t):
    i = max(j for j in range(len(B) - 1) if B[j] <= t)
    fr = sahne_kare(i, t)
    if i in GEC and t < B[i] + GEC[i][1]:
        tur, d = GEC[i]; p = (t - B[i]) / d; old = sahne_kare(i - 1, t)
        fr = gecis_sayfa(old, fr, p) if tur == "sayfa" else gecis_iris(old, fr, p) if tur == "iris" else Image.blend(old.convert("RGBA"), Image.new("RGBA", (W, H), (0, 0, 0, 255)), min(1, p * 2)) if p < 0.5 else Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), fr.convert("RGBA"), (p - 0.5) * 2)
    fr = fr.convert("RGBA"); bilgi(fr, t)
    vig, gr = finish_layers(); fr.alpha_composite(vig); fr.alpha_composite(gr[int(t * 12) % 4])
    bi = max(j for j in range(len(BL)) if BST[j] <= t + 1e-6); b = BL[bi]; caption(fr, b, Times(b), t - BST[bi])
    return fr

# ---------------------------------------------------------------- ses
def ses_spec():
    s = lambda t, k, g: (("t", t), f"file:{L[k]}@{g}")
    ev = [s(0.5, "popup_fold", 0.35), s(tw("3.800"), "count", 0.3), s(tw("2.100"), "sticky", 0.35), s(tw("1939"), "page_turn", 0.3),
          s(tw("70", 21), "count", 0.3), s(tw("33", 28), "pop", 0.25), s(tw("Leningrad"), "sticky", 0.35), s(tw("670"), "count", 0.3),
          s(tw("yazdı"), "typewriter", 0.45), s(tw("başarı"), "stamp", 0.55), s(tw("6", 57), "count", 0.25),
          s(tw("Dosya"), "typewriter", 0.3), s(tw("tren"), "page_turn", 0.35), s(tw("imzalayıp"), "stamp", 0.6),
          s(tw("Rakamlar", 89), "typewriter", 0.35), s(tw("Beni") - 0.1, "pen_write", 0.35), s(tw("Mesele"), "typewriter", 0.3),
          s(tw("silindi") - 0.05, "uzak_patlama", 0.9), s(B[4] + 0.2, "slide", 0.25)]
    for i, (tur, d) in GEC.items():
        ev.append(s(B[i], "page_turn" if tur == "sayfa" else "tear_short" if tur == "iris" else "whoosh", 0.35 if tur != "karar" else 0.25))
    BL[0].sfx = ev
    MZ = A + "muzik/"; AM = A + "ambiyans/"
    sess = "sessiz.wav"
    return dict(blocks=BL, narration=NAR["audio"], music_gain=0.5, duck_to=0.35, ambient_gain=0.0, cut_sfx=f"file:{sess}@0",
                muzik_kesit=[(0.0, MZ + "agit.mp3", 0.9), (B[2], MZ + "gerilim.mp3", 0.35), (B[4], MZ + "agit.mp3", 0.8),
                             (tw("birkaç") - 0.3, sess, 0.0), (tw("140") - 0.5, MZ + "huzun.mp3", 0.6), (B[7], MZ + "gerilim.mp3", 0.6),
                             (B[8], MZ + "agit.mp3", 1.0)],
                ambiyans=[(0, B[1] + 0.6, AM + "istasyon_yagmur.mp3", 0.5), (B[1], B[2] + 0.6, AM + "kusatma_kis.mp3", 0.5),
                          (B[2], B[3] + 0.5, AM + "ruzgar_kurak.mp3", 0.45), (B[3], B[4] + 0.5, AM + "buro_daktilo.mp3", 0.35),
                          (B[4], B[5] + 0.5, AM + "istasyon_yagmur.mp3", 0.4), (B[5], B[6] + 0.5, AM + "anit_mum.mp3", 0.5),
                          (tw("silindi") + 0.8, B[7] + 0.5, AM + "ruzgar_kurak.mp3", 0.45), (B[7], B[8] + 0.5, AM + "buro_daktilo.mp3", 0.35),
                          (B[8], DUR, AM + "anit_mum.mp3", 0.55)])

if __name__ == "__main__":
    if sys.argv[1] == "still":
        for ts in sys.argv[2:]: kare(float(ts)).convert("RGB").save(f"still_{ts}.png")
    else:
        V.mix_audio(ses_spec(), "mix.wav")
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                                "-i", "mix.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(DUR), sys.argv[2]], stdin=subprocess.PIPE)
        n = int(DUR * 30)
        for f in range(n):
            enc.stdin.write(kare(f / 30).convert("RGB").tobytes())
            if f % 150 == 0: print(f"  kare {f}/{n}", file=sys.stderr, flush=True)
        enc.stdin.close(); enc.wait(); print("bitti", file=sys.stderr)
