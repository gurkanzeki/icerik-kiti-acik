"""ÖRNEK SPEC — kendi seslendirmenle (anlatim.json'dan). Önce:
    HF_HUB_DISABLE_XET=1 python3 -I seslendirme_hazirla.py kayit.m4a
Sonra kliplerini üret (blok başına clip_dur saniye), clips/c1.mp4 ... diye koy ve:
    python3 -I ornek_kendi_sesin.py still 1 12 25
    python3 -I ornek_kendi_sesin.py render video.mp4
Kelime indeksleri anlatim.json'daki words sırasına göredir (T(i) = i. kelimenin başlangıcı).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vox_engine import *

NAR = load_narration("anlatim.json")

def d1(fr, lt, T):
    for txt, x, y, r, i in [("TELEFON", 165, 160, -6, 0), ("KAHVE", 410, 240, 4, 1), ("OYUNCAK", 560, 150, -3, 2)]:
        pop(fr, label(txt, F(XB, 40)), x, y, lt, T(i), r, out=T(9) - 0.2)
    pop(fr, label("BİR KUTU", F(BLACK_D, 92), INK, YEL, pad=(26, 14)), 360, 205, lt, T(11) - 0.1, -2)
    marker_line(fr, 185, 535, 300, lt, T(14), 0.8, CORAL, 10, seed=3)

def d2(fr, lt, T):
    pop(fr, label("1956", F(BLACK_D, 120), CORAL, None), 360, 260, lt, T(0), -8)
    pop(fr, label("$5,86", F(BLACK_D, 70), INK, PAPER), 220, 470, lt, T(7), -3)
    pop(fr, label("$0,16", F(BLACK_D, 70), WHITE, CORAL), 500, 470, lt, T(13), 3)

def d3(fr, lt, T):
    pop(fr, label("36×", F(BLACK_D, 200), YEL, None), 360, 250, lt, T(0), 0, out=T(3))
    pop(fr, label("KÜRESELLEŞME", F(BLACK_D, 74), INK, YEL, pad=(22, 12)), 360, 200, lt, T(4), -2)
    pop(fr, label("ÇELİK BİR KUTU", F(BLACK_D, 60), INK, PAPER, pad=(20, 10)), 360, 360, lt, T(12), -1.5)

# whisper "elle" yerine "50" yazmış: gösterilecek kelimeleri düzelt (sayı aynı kalmalı)
w2 = [tr_upper(w) for w, _, _ in NAR["blocks"][1]["words"]]
w2 = ["ELLE" if w == "50" else w.replace("CENT", "SENT") for w in w2]

SPEC = dict(
    blocks=[narration_block(NAR, 0, "clips/c1.mp4", d1, punches=[11], sfx=[(0, "pop"), (1, "pop"), (2, "pop")]),
            narration_block(NAR, 1, "clips/c2.mp4", d2, words=w2, punches=[0, 13]),
            narration_block(NAR, 2, "clips/c3.mp4", d3, punches=[0, 12])],
    narration=NAR["audio"],
    hook=("BU KUTU", "DÜNYAYI DEĞİŞTİRDİ"), tag="NEDEN?  ·  KONTEYNER", outro="TAKİP ET → DAHA FAZLA NEDEN?",
    music="audio/music.mp3", music_gain=0.32, duck_to=0.30, ambient_gain=0.16,
)
if __name__ == "__main__":
    run(SPEC, sys.argv)
