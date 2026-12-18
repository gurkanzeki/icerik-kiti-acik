"""ÖRNEK SPEC — "Dünyayı Değiştiren Kutu" (30 sn, 3 blok). Yeni video için kopyala ve uyarla.
Çalıştır (dosyaların olduğu klasörde):
    python3 -I ornek_kutu.py still 0 6.4 16 19.2 22 28.5
    python3 -I ornek_kutu.py render kutu_v2.mp4
Koordinatlar 720x1280 tasarım alanında; motor 1080x1920'ye ölçekler.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vox_engine import *

WJ = "words.json"

# ---- Blok 1: soğuk açılış --------------------------------------------------
def draw1(fr, lt, T):
    for txt, x, y, r, i in [("TELEFON", 165, 160, -6, 0), ("KAHVE", 410, 240, 4, 1), ("OYUNCAK", 560, 150, -3, 2)]:
        pop(fr, label(txt, F(XB, 40)), x, y, lt, T(i), r, out=T(9) - 0.2)
    if lt >= T(11) - 0.1:                               # "kutu"
        paste(fr, label("BİR KUTU", F(BLACK_D, 92), INK, YEL, pad=(26, 14)), 360, 205,
              ease_out_back(prog(lt, T(11) - 0.1, 0.4)), -2)
        marker_line(fr, 185, 535, 300, lt, T(14), 0.8, CORAL, 10, seed=3)   # "sessizce"

B1 = Block("clips/c1.mp4", "audio/b1.wav",
    "TELEFONUN, KAHVEN, OYUNCAĞIN. HEPSİ SANA BİR KUTUNUN İÇİNDE GELDİ. VE O KUTU DÜNYA EKONOMİSİNİ SESSİZCE YENİDEN YAZDI.".split(),
    [(0, 0), (1, 1), (2, 2), (3, 4), (5, 8), (9, 11), (12, 13), (14, 16)],
    draw1, load_stamps(WJ, "audio/b1.wav"),
    punches=[11], sfx=[(0, "pop"), (1, "pop"), (2, "pop")])

# ---- Blok 2: kanıt (1956, bar grafik) --------------------------------------
def draw2(fr, lt, T):
    k = ease_out_back(prog(lt, T(0) - 0.05, 0.3), 2.4); park = ease_out_cubic(prog(lt, T(0) + 1.5, 0.5))
    if lt >= T(0) - 0.05:
        paste(fr, label("1956", F(BLACK_D, 120), CORAL, None), 360 + (130 - 360) * park, 300 + (100 - 300) * park,
              (1 - 0.55 * park) * (2.2 - 1.2 * k), -8, clamp(k * 1.3))
    if lt < T(1): return
    a = ease_out_cubic(prog(lt, T(1), 0.4))
    paste(fr, card(566, 526), 370, 400, 0.6 + 0.4 * ease_out_back(prog(lt, T(1), 0.4)), 1.2, a)
    paste(fr, label("TON BAŞINA YÜKLEME MALİYETİ", F(XB, 22), WHITE, INK, pad=(14, 8)), 400, 175, 1, 0, a)
    base = 610; hline(fr, 110, 650, base)
    if lt >= T(7):                                      # "5 dolar"
        p1 = ease_out_cubic(prog(lt, T(7), 1.4)); h1 = 330 * p1; bar(fr, 170, 330, base, h1, INK)
        paste(fr, label(f"${5.86 * p1:.2f}".replace(".", ","), F(BLACK_D, 56), INK, None, shadow=False), 250, base - h1 - 40)
        paste(fr, label("ELLE", F(XB, 22), INK, PAPER, pad=(10, 6)), 250, base + 34)
    if lt >= T(11):                                     # "konteynerle"
        p2 = ease_out_back(prog(lt, T(11), 0.5)); bar(fr, 410, 570, base, max(4, 9 * p2), CORAL)
        paste(fr, label("KONTEYNER", F(XB, 22), WHITE, CORAL, pad=(10, 6)), 490, base + 34, 1, 0, clamp(p2))
    if lt >= T(13):                                     # "16"
        pop(fr, label("$0,16", F(BLACK_D, 64), CORAL, None, shadow=False), 490, base - 70, lt, T(13), -4)
        marker_ellipse(fr, (395, base - 125, 585, base - 15), lt, T(13) + 0.15, 0.6)

B2 = Block("clips/c2.mp4", "audio/a2.wav",
    "1956. BİR TON YÜKÜ GEMİYE ELLE YÜKLEMEK: 5 DOLAR 86 SENT. KONTEYNERLE? SADECE 16 SENT.".split(),
    [(0, 0), (1, 4), (5, 6), (7, 10), (11, 11), (12, 14)],
    draw2, load_stamps(WJ, "audio/a2.wav"),
    punches=[0, 13], sfx=[(1, "pop"), (11, "tick")])

# ---- Blok 3: dönüş + kicker -------------------------------------------------
def draw3(fr, lt, T):
    p = ease_out_cubic(prog(lt, T(0), 1.1)); n = max(1, round(36 * p)); out = prog(lt, T(3) - 0.1, 0.3)
    if lt >= T(0) - 0.05:
        paste(fr, label(f"{n}×", F(BLACK_D, 210), YEL, None), 360, 250,
              (0.8 + 0.2 * ease_out_back(prog(lt, T(0), 0.35))) * (1 - 0.4 * out), 0, 1 - out)
    pop(fr, label("DAHA UCUZ", F(XB, 40), NAVY, PAPER), 360, 400, lt, T(2), 3, out=T(3) - 0.1)
    pop(fr, label("KÜRESELLEŞME", F(BLACK_D, 74), INK, YEL, pad=(22, 12)), 360, 170, lt, T(4), -2)
    pop(fr, label("= BİR KAMYONCUNUN FİKRİ", F(XB, 34), WHITE, CORAL), 360, 290, lt, T(9), 2)
    pop(fr, label("ÇELİK BİR KUTU", F(BLACK_D, 60), INK, PAPER, pad=(20, 10)), 360, 400, lt, T(12), -1.5)
    marker_line(fr, 160, 560, 455, lt, T(13) + 0.2, 0.6, YEL, 10, seed=7)
    if lt >= T(7):
        paste(fr, label("Kaynak: M. Levinson, The Box (2006) · Ideal X, 26 Nisan 1956", F(BOLD, 18),
                        (230, 230, 235, 255), None, shadow=False), 360, 1236, 1, 0, 0.85 * ease_out_cubic(prog(lt, T(7), 0.5)))

B3 = Block("clips/c3.mp4", "audio/a3.wav",
    "36 KAT UCUZLUK. YANİ KÜRESELLEŞME DEDİĞİMİZ ŞEY, ASLINDA BİR KAMYONCUNUN SIKICI BİR ÇELİK KUTU FİKRİYDİ.".split(),
    [(0, 2), (3, 4), (5, 6), (7, 9), (10, 14)],
    draw3, load_stamps(WJ, "audio/a3.wav"),
    punches=[0, 12], sfx=[(2, "pop"), (4, "pop"), (9, "pop")])

SPEC = dict(
    blocks=[B1, B2, B3],
    hook=("BU KUTU", "DÜNYAYI DEĞİŞTİRDİ"),
    tag="NEDEN?  ·  KONTEYNER",
    outro="TAKİP ET → DAHA FAZLA NEDEN?",
    music="audio/music.mp3", music_gain=0.32, duck_to=0.30, ambient_gain=0.16,
)

if __name__ == "__main__":
    run(SPEC, sys.argv)
