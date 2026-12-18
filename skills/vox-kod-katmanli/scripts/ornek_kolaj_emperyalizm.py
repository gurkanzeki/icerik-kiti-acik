"""Cetvelle Çizilen Dünya — çok katmanlı eskimiş kâğıt kolaj versiyonu."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from vox_engine import load_narration, narration_block, INK, BLOOD, BONE, prog, ease_out_cubic, clamp, P
import vox_engine as V
from kolaj import *
from sahne import Sahne, CanliKlip, Duz

NAR = load_narration("anlatim.json")
PR = "props/"
import os as _os
def PV(name, h, **kw):
    """Hareketli video obje varsa onu, yoksa sabit PNG'yi kullan."""
    d = f"propv/{name}"
    return prop(d if _os.path.isdir(d) else PR + name + ".png", h, **kw)
RED = (150, 22, 26); CREAM = (250, 240, 220)

def T_(text, size=44, red=False, font=ANTON):
    return tag(text, size, CREAM if red else INK, RED if red else (236, 226, 200), font=font)
def num(v, fmt, size=96, red=True):
    return tag(fmt(v), size, CREAM if red else INK, RED if red else (236, 226, 200), tape=False, seed=7)
def count(fr, lt, t0, dur, a, b, fmt, x, y, size=96, rot=-3, out=None, red=True):
    if lt < t0: return
    v = a + (b - a) * ease_out_cubic(prog(lt, t0, dur))
    anim(fr, num(v, fmt, size, red), x, y, lt, t0, "pop", rot, 0.35, out=out)
def src(fr, lt, t0, txt):
    anim(fr, tag("Kaynak: " + txt, 15, INK, font=ELITE, tape=False), 360, 1205, lt, t0, "fade", 0, 0.5, drift=0)
def strike(fr, lt, t0, x0, x1, y):
    V.marker_line(fr, x0, x1, y, lt, t0, 0.35, BLOOD, 12, seed=3)

# ---------------------------------------------------------------- bloklar
def d0(fr, lt, T):
    anim(fr, T_("KONGO", 70), 190, 190, lt, T(0) + 0.35, "drop", -4)
    anim(fr, PV("leopold", 480, walk=True), 130, 760, lt, T(6), "flip", 2)
    count(fr, lt, T(1), 0.9, 0, 23, lambda v: f"{round(v)} YIL", 520, 250, 70)
    anim(fr, T_("TEK ADAM", 56, True), 380, 950, lt, T(4), "pop", 3)

def d1(fr, lt, T):
    anim(fr, T_("KONGO'YA HİÇ GİTMEDİ", 40), 380, 200, lt, T(6), "drop", -2, out=T(15))
    anim(fr, PV("tac", 170), 110, 880, lt, T(10), "fall", -6)
    anim(fr, T_("LEOPOLD II", 54, True), 230, 400, lt, T(10), "pop", -5)
    anim(fr, tag("ŞAHSİ MÜLK", 76, CREAM, RED, tape=False, seed=21), 470, 920, lt, T(16), "drop", -9)

def d2(fr, lt, T):
    anim(fr, num(0, lambda v: "1884", 110, False), 200, 190, lt, T(6), "drop", -4)
    anim(fr, T_("BERLİN", 50, True), 500, 250, lt, T(7), "pop", 3)

def d3(fr, lt, T):
    anim(fr, T_("MASADAKİ AFRİKALI: 0", 44, True), 360, 190, lt, T(0), "drop", -2, out=T(5))
    anim(fr, PV("cetvel", 200), 540, 930, lt, T(5), "slide_r", -6)
    count(fr, lt, T(9), 1.1, 10, 90, lambda v: f"%{round(v)}", 200, 230, 110)
    anim(fr, T_("PAYLAŞILDI", 44), 470, 260, lt, T(10), "pop", 3, out=T(11))
    anim(fr, T_("BAĞIMSIZ KALAN: 2", 44), 470, 260, lt, T(14), "drop", 2)
    src(fr, lt, T(9), "Britannica — Scramble for Africa")

def d4(fr, lt, T):
    anim(fr, T_("ETİYOPYA", 48), 190, 200, lt, T(0), "drop", -4, out=T(7))
    anim(fr, T_("LİBERYA", 48), 510, 270, lt, T(2), "drop", 4, out=T(7))
    anim(fr, T_("1914 · DÜNYA KARALARI", 36), 360, 160, lt, T(8), "drop", -1)
    count(fr, lt, T(10), 1.1, 0, 84, lambda v: f"%{round(v)}", 360, 290, 140)
    anim(fr, T_("AVRUPA'NIN GÖLGESİNDE", 40, True), 380, 940, lt, T(12), "pop", -2)
    src(fr, lt, T(8), "Britannica; McKay (≈%84–85, nüfuz bölgeleri dahil)")

def d5(fr, lt, T):
    anim(fr, num(0, lambda v: "?", 150, False), 360, 220, lt, T(3), "pop", 0, out=T(11))
    anim(fr, T_("KOLONİ", 92), 360, 200, lt, T(12), "flip", -3)
    anim(fr, tag("Lat. colere = toprağı işlemek", 30, INK, font=ELITE, seed=31), 380, 330, lt, T(13), "pop", 2)

def d6(fr, lt, T):
    anim(fr, T_("TOPRAĞI İŞLEYEN", 40), 210, 190, lt, T(5), "drop", -3, out=T(11))
    anim(fr, T_("HASADI KALDIRAN", 40, True), 500, 290, lt, T(8), "drop", 3, out=T(11))
    anim(fr, T_("KAUÇUK", 80), 220, 210, lt, T(13), "drop", -3)
    anim(fr, PV("sepet", 270), 560, 880, lt, T(13), "fall", 4)
    anim(fr, tag("KOTA", 64, CREAM, RED, tape=False, seed=41), 520, 300, lt, T(14), "pop", 6)

def d7(fr, lt, T):
    anim(fr, PV("fisekler", 150), 360, 950, lt, T(3), "fall", 0, out=T(13))
    anim(fr, T_("1 KURŞUN = 1 KESİK EL", 46, True), 360, 200, lt, T(5), "drop", -2, out=T(13))
    anim(fr, num(0, lambda v: "1919", 100, False), 200, 190, lt, T(13), "drop", -4)
    anim(fr, T_("BELÇİKA KOMİSYONU", 40, True), 470, 290, lt, T(14), "pop", 2)
    anim(fr, PV("rapor", 300), 540, 860, lt, T(16), "fall", 8)

def d8(fr, lt, T):
    anim(fr, T_("KONGO NÜFUSU ÷ 2", 48, True), 360, 200, lt, T(1), "drop", -2, out=T(4))
    anim(fr, T_("HİNDİSTAN", 80), 360, 190, lt, T(4), "flip", -2)
    anim(fr, PV("carkha", 260), 160, 900, lt, T(5), "slide_l", 0)
    anim(fr, T_("1700", 50, True), 560, 300, lt, T(6), "pop", 5)
    count(fr, lt, T(9), 0.9, 0, 24, lambda v: f"DÜNYANIN %{round(v)}'Ü", 450, 930, 52)
    src(fr, lt, T(6), "Maddison, The World Economy (%24,4)")

def d9(fr, lt, T):
    count(fr, lt, T(3), 1.2, 24, 4, lambda v: f"%{round(v)}", 200, 220, 120, out=T(6))
    anim(fr, T_("1950", 50), 480, 250, lt, T(0), "drop", 3, out=T(6))
    anim(fr, T_("BENGAL · 1943", 60), 360, 180, lt, T(6), "drop", -2)
    count(fr, lt, T(9), 1.3, 0, 3_000_000, lambda v: "≈" + f"{round(v / 1000) * 1000:,}".replace(",", "."), 360, 300, 76)
    anim(fr, PV("kase", 170), 560, 920, lt, T(12), "fall", 0)
    src(fr, lt, T(6), "Maddison (1950: %4,2); kıtlık tahminleri 2,5–3 milyon")

def d10(fr, lt, T):
    anim(fr, T_("PİRİNÇ İHRACATI SÜRDÜ", 46, True), 360, 200, lt, T(6), "drop", -2, out=T(10))
    anim(fr, T_("AMA BAK...", 64), 360, 200, lt, T(10), "pop", 0, out=T(15))
    anim(fr, T_("İMPARATORLUK", 60), 330, 180, lt, T(15), "drop", -3)
    anim(fr, T_("≠ AVRUPA İCADI", 50, True), 430, 290, lt, T(17), "drop", 3)
    src(fr, lt, T(4), "M. Mukerjee, Churchill's Secret War (2010)")

def d11(fr, lt, T):
    anim(fr, T_("BİZİM TARİHİMİZDE DE VAR", 40), 360, 200, lt, T(0), "drop", -2, out=T(10))
    anim(fr, T_("FARKI ŞU:", 64, True), 360, 180, lt, T(10), "pop", -2)
    anim(fr, T_("BİR MASA", 44), 520, 300, lt, T(16), "drop", 4)
    anim(fr, PV("cetvel", 190), 170, 930, lt, T(19), "slide_l", 8)
    anim(fr, PV("defter", 220), 540, 930, lt, T(23), "slide_r", -4)

def d12(fr, lt, T):
    anim(fr, T_("TOPRAK", 80), 360, 190, lt, T(1), "drop", -2)
    strike(fr, lt, T(2), 230, 490, 192)
    anim(fr, tag("EMEK", 120, CREAM, RED, tape=False, seed=51), 360, 940, lt, T(6), "drop", 3)

def d13(fr, lt, T):
    anim(fr, PV("telefon", 330), 160, 860, lt, T(5), "flip", -6)
    anim(fr, T_("KOBALT", 80), 380, 190, lt, T(8), "flip", -3)
    count(fr, lt, T(12), 1.0, 0, 75, lambda v: f"%{round(v)}", 540, 330, 110)
    anim(fr, T_("KONGO'DAN", 44, True), 540, 450, lt, T(15), "pop", 3)
    src(fr, lt, T(10), "USGS, Congo (Kinshasa) 2024")

def d14(fr, lt, T):
    anim(fr, T_("EN YOKSUL ÜLKELERDEN", 44, True), 360, 200, lt, T(3), "drop", -2, out=T(8))
    anim(fr, PV("afrika", 600), 360, 620, lt, T(8), "flip", -4)
    anim(fr, T_("CETVELLE ÇİZİLMİŞ", 52, True), 360, 200, lt, T(14), "drop", 2)

def d15(fr, lt, T):
    anim(fr, T_("O MASA HİÇ KALKMADI", 52), 360, 190, lt, T(0), "drop", -2, out=T(7))
    anim(fr, T_("SENCE KİM OTURUYOR?", 50, True), 360, 190, lt, T(7), "drop", -2)
    anim(fr, T_("TEK KELİMEYLE YORUMA YAZ", 38), 400, 300, lt, T(13), "pop", 2)
    anim(fr, tag("Mesele Başka.", 54, INK, font=ELITE, seed=61), 470, 930, lt, T(16), "drop", -3)

D = [d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15]
#           kind,      cx,  cy,  w,   h,  rot
CARDS = [("slide_r", 370, 600, 560, 640, -2), ("drop", 420, 610, 520, 640, 2), ("slide_l", 360, 590, 580, 620, -1.5),
         ("reveal", 360, 600, 560, 640, 1), ("slide_r", 360, 610, 560, 620, -2), ("reveal", 360, 620, 560, 600, 0),
         ("slide_l", 360, 600, 560, 640, 2), ("drop", 360, 590, 560, 620, -1.5), ("slide_r", 400, 590, 540, 620, 1.5),
         ("reveal", 350, 600, 560, 620, -1), ("slide_l", 360, 590, 560, 620, 2), ("drop", 360, 610, 560, 600, -2),
         ("reveal", 360, 590, 520, 620, 0), ("slide_r", 420, 590, 520, 620, 2), ("reveal", 360, 600, 560, 640, -1),
         ("slide_b", 400, 600, 540, 620, 1.5)]
PUNCH = {0: [4], 1: [16], 2: [6], 3: [9], 4: [10], 5: [12], 6: [13], 7: [5], 8: [4], 9: [9], 10: [15], 11: [19], 12: [6], 13: [12], 14: [14], 15: [16]}
SFX = {0: [(1, "paper")], 1: [(6, "tape"), (8, "paper"), (10, "tape")], 2: [(7, "tape"), (8, "paper")], 3: [(0, "tape"), (5, "paper"), (14, "tape")],
       4: [(0, "tape"), (2, "tape"), (8, "paper"), (12, "tape")], 5: [(13, "tape")], 6: [(5, "tape"), (8, "tape"), (14, "tape")],
       7: [(3, "paper"), (13, "paper"), (14, "tape"), (16, "paper")], 8: [(5, "paper"), (6, "tape")], 9: [(12, "paper")],
       10: [(4, "paper"), (6, "tape"), (17, "tape")], 11: [(16, "tape"), (19, "paper"), (23, "paper")], 13: [(5, "paper"), (15, "tape")],
       14: [(3, "tape")], 15: [(5, "paper"), (7, "tape"), (13, "tape")]}

blocks = []
for i in range(16):
    b = narration_block(NAR, i, f"clips/c{i + 1}.mp4", D[i], punches=PUNCH.get(i, []), sfx=[])
    k, cx, cy, w, h, r = CARDS[i]; b.card = dict(kind=k, cx=cx, cy=cy, w=w, h=h, rot=r, seed=i * 7 + 3)
    blocks.append(b)

# ---------------------------------------------------------------- kâğıt sahne + sanal kamera (olay örgüsü)
def sahne_berlin():                                   # blok 3: Avrupalılar masaya yürür, Afrika haritası açılır
    S = Sahne(7.81)
    S.ekle("bg", CanliKlip(), z=2.4, olcek=1.45)
    S.ekle("dipl", PV("diplomatlar", 290, walk=True), z=1.0, yol=[(4.6, -620, 270), (7.3, -40, 270)], yuru=True)
    S.ekle("afrika", PV("afrika", 300), z=1.5, x=170, y=40, giris=5.9, flip_giris=True)
    S.kamera([(0.0, dict(x=-40, y=0, zoom=1.0, focus=1.0, rot=0.0)),
              (4.5, dict(x=-110, y=10, zoom=1.06, focus=1.0, rot=0.4)),
              (7.8, dict(x=50, y=40, zoom=1.24, focus=1.35, rot=-1.0))])     # odak haritaya kayar
    S.toz(50); return S

def sahne_gemiler():                                  # blok 11: pirinç gemileri limandan çıkar, kamera takip eder
    S = Sahne(8.81)
    S.ekle("bg", CanliKlip(), z=2.2, olcek=1.4)
    S.ekle("gemi2", PV("gemi", 120), z=1.7, yol=[(2.0, -700, 120), (7.0, 520, 120)])
    S.ekle("gemi", PV("gemi", 210), z=0.95, yol=[(1.5, -680, 340), (5.2, 700, 340)])
    S.kamera([(0.0, dict(x=-90, y=0, zoom=1.0, focus=0.95, rot=0.0)),
              (5.2, dict(x=110, y=10, zoom=1.1, focus=0.95, rot=0.8)),
              (8.8, dict(x=0, y=-30, zoom=1.22, focus=2.1, rot=-0.6))])    # "imparatorluk": odak arka plana
    S.toz(40); return S

def sahne_masa():                                     # son blok: Avrupalılar kaybolur, yerlerine boş koltuklar düşer
    S = Sahne(9.67)
    S.ekle("bg", CanliKlip(), z=2.3, olcek=1.4)
    S.ekle("dipl", PV("diplomatlar", 280), z=1.15, x=0, y=240, cikis=1.4)
    for i, (x, y, z, g) in enumerate([(-230, 270, 1.05, 1.95), (30, 290, 1.0, 2.2), (260, 390, 0.8, 2.45)]):
        S.ekle(f"koltuk{i}", PV("koltuk", 260), z=z, x=x, y=y, giris=g, flip_giris=True)
    S.kamera([(0.0, dict(x=0, y=0, zoom=1.0, focus=1.1, rot=0.0)),
              (3.0, dict(x=25, y=10, zoom=1.08, focus=1.0, rot=0.3)),
              (9.6, dict(x=-50, y=70, zoom=1.38, focus=0.8, rot=-1.6))])   # yavaş dolly, odak öndeki koltuğa
    S.toz(60); return S

SAHNELER = {2: sahne_berlin(), 10: sahne_gemiler(), 15: sahne_masa()}
for bi, S in SAHNELER.items(): blocks[bi].sahne = S

SPEC = dict(
    blocks=blocks, narration=NAR["audio"],
    pages=[(0, "raw/sayfa_kongo.png", "Kongo Gazetesi", "BRÜKSEL · 1905 · KAUÇUK SAYISI"),
           (8, "raw/sayfa_hint.png", "Kalküta Gazetesi", "KALKÜTA · 1943 · KITLIK SAYISI"),
           (13, "raw/sayfa_kongo.png", "Kongo Gazetesi", "KİNŞASA · 2026 · KOBALT SAYISI")],
    hook=("CETVELLE ÇİZİLEN", "DÜNYA"),
    intro=dict(page="raw/sayfa_kongo.png", title="Kongo Gazetesi", sub="BRÜKSEL · 1905 · KAUÇUK SAYISI",
               cx=380, cy=630, w=430, h=764, rot=-3, zoom_at=1.9, zoom_dur=1.1,
               kosu=dict(prop=(_os.path.isdir("propv/ben") and "propv/ben") or "props/ben.png", h=500,
                         t0=0.15, t1=1.95, x0=-200, x1=930, y=1000, yazi="gurkanzekipost")),
    fullscreen=True, cut_sfx=f"file:{SFX_LIB['tear_long']}@0.55", cut_sfx_lead=0.02, punch_sfx=f"file:{SFX_LIB['stamp']}@0.6",
    music="audio/music.mp3", music_gain=0.30, duck_to=0.28, ambient_gain=0.10,
)
auto_sfx(SPEC)   # skill assets/sfx kütüphanesi (ElevenLabs + Higgsfield)
for bi, S in SAHNELER.items():                     # sahne sesleri: ayak sesi, swish, pop-up koltuklar
    SPEC["blocks"][bi].sfx += [(("t", t0), k) for t0, k in S.sesler(SFX_LIB)]
SPEC["blocks"][0].sfx.append((("t", 1.6), f"file:{SFX_LIB['riser']}@0.4"))
SPEC["blocks"][0].sfx.append((("t", 1.85), f"file:{SFX_LIB['whoosh']}@0.6"))   # çerçeveye zoom
SPEC["blocks"][0].sfx.append((("t", 0.15), f"file:{SFX_LIB['walk']}@0.55#1.8"))   # açılışta koşan figürün ayak sesi
SPEC["blocks"][0].sfx.append((("t", 0.2), f"file:{SFX_LIB['swish']}@0.4"))
if __name__ == "__main__":
    run(SPEC, sys.argv)
