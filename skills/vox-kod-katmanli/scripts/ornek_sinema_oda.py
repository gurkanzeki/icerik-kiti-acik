"""Sinema demo: oda + lamba + duygu kamerası + figürün sayfayı çekmesi + müzik/ambiyans geçişleri."""
import sys, os, subprocess
SK = "/home/user/skills/vox-kod-katmanli"
sys.path.insert(0, SK + "/scripts")
from PIL import Image
import vox_engine as V
from vox_engine import W, H, Block
from sahne import Sahne, Duz
from kolaj import prop, tag, anim, SFX_LIB, finish_layers, INK, ELITE
from sinema import Isik, duygu_kamera, yuz, gecis_cek, renk_tonu
A = SK + "/assets/"; E = "../emperyalizm/"
DUR = 12.0; GT0, GT1 = 8.5, 9.8                     # geçiş aralığı

# ---- Sahne 1: çalışma odası
S1 = Sahne(GT1)
S1.ekle("oda", Duz(A + "sahne/oda.webp", genislik=860), z=2.1, y=-40)
lamba_k = S1.ekle("lamba", prop(A + "sahne/lamba.webp", 330), z=1.1, x=215, y=120, salinim=0.0)
ben = S1.ekle("ben", prop(A + "maskot/dusunme.webp", 440), z=1.0, x=-80, y=170, cikis=5.0)
uz = S1.ekle("uzgun", prop(A + "maskot/uzgun.webp", 440), z=1.0, x=-80, y=170, giris=5.0)
S1.isik = Isik(x=175, y=55, guc=[(0, 0), (0.92, 0), (0.95, 1), (1.0, 0.15), (1.06, 1)],
               titreme=[(0, 0), (6.2, 0), (6.4, 0.8), (7.6, 0.8), (7.8, 0)], ortam=0.40, yaricap=640)
S1.kamera(duygu_kamera("tarih", 0.0, 1.2, bas=dict(zoom=1.02)) +
          duygu_kamera("merak", 1.2, 5.0, hedef=yuz(ben), bas=dict(x=90, zoom=1.06)) +
          duygu_kamera("huzun", 5.0, GT1, hedef=yuz(uz), bas=dict(x=-60, y=-20, zoom=1.18, focus=1.0)))
S1.titreme = [(0, 0.6), (5, 0.9), (6, 0.45)]
S1.renk([(0, dict(doygunluk=1.0, sicaklik=0.0)), (5.0, dict(doygunluk=1.0, sicaklik=0.0)), (6.6, dict(doygunluk=0.55, sicaklik=-0.4))])
S1.toz(45)

# ---- Sahne 2: Berlin masası (figür çekip getirir)
S2 = Sahne(DUR - GT0)
S2.ekle("masa", Duz(E + "../sahne_demo/masa.png", genislik=1000), z=2.4, y=-40)
S2.ekle("dipl", prop(E + "propv/diplomatlar", 280), z=1.0, x=0, y=250)
S2.kamera(duygu_kamera("gerilim", 0.0, DUR - GT0, hedef=(0, 120, 1.0), bas=dict(zoom=1.0)))
S2.titreme = 1.6; S2.toz(40)
cek = Image.open(A + "maskot/cekme.webp").convert("RGBA")

def kare(t):
    if t < GT0: fr = S1.ciz(t)
    elif t < GT1: fr = gecis_cek(S1.ciz(t), S2.ciz(t - GT0), (t - GT0) / (GT1 - GT0), cek, 520)
    else: fr = S2.ciz(t - GT0)
    anim(fr, tag("PEKİ NEDEN?", 52, INK), 360, 180, t, 1.6, "drop", -3, out=4.8)
    anim(fr, tag("Kongo, 1905 — not defteri", 22, INK, font=ELITE), 360, 1150, t, 2.2, "fade", 0, 0.6, out=4.8, drift=0)
    anim(fr, tag("BERLİN · 1884", 56, INK), 360, 180, t, GT1 + 0.2, "flip", -2)
    vig, gr = finish_layers(); fr.alpha_composite(vig); fr.alpha_composite(gr[int(t * 12) % 4])
    return fr

L = SFX_LIB
SFX = [(("t", 0.93), f"file:{L['shutter']}@0.45"), (("t", 1.6), f"file:{L['sticky']}@0.5"), (("t", 1.65), f"file:{L['tape']}@0.35"),
       (("t", 2.2), f"file:{L['typewriter']}@0.35"), (("t", 5.0), f"file:{L['page_turn']}@0.35"),
       (("t", GT0), f"file:{L['slide']}@0.6"), (("t", GT0 + 0.1), f"file:{L['walk']}@0.55#1.2"), (("t", GT0 + 0.2), f"file:{L['map_unfold']}@0.5"),
       (("t", GT1 + 0.2), f"file:{L['popup_fold']}@0.5"), (("t", GT1 + 0.25), f"file:{L['swish']}@0.4"), (("t", 11.4), f"file:{L['impact']}@0.4")]
blk = Block("sessiz.wav", None, ["."], [(0, 0)], lambda *a: None, [(0, 0.1)], sfx=SFX, dur=DUR)
SPEC = dict(blocks=[blk], music_gain=0.55, duck_to=0.3, ambient_gain=0.0,
            muzik_kesit=[(0.0, A + "muzik/merak.mp3", 0.9), (5.0, A + "muzik/huzun.mp3", 1.0), (GT0 + 0.1, A + "muzik/gerilim.mp3", 1.0)],
            ambiyans=[(0.0, GT0 + 1.0, A + "ambiyans/oda_saat.mp3", 0.55), (4.6, GT0 + 0.8, A + "ambiyans/yagmur.mp3", 0.45),
                      (GT0 + 0.3, DUR, A + "ambiyans/toplanti_salonu.mp3", 0.4)])

if __name__ == "__main__":
    if sys.argv[1] == "still":
        for ts in sys.argv[2:]: kare(float(ts)).convert("RGB").save(f"still_{ts}.png")
    else:
        V.mix_audio(SPEC, "mix.wav")
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                                "-i", "mix.wav", "-af", "loudnorm=I=-14:TP=-1.5", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                                "-c:a", "aac", "-b:a", "192k", "-shortest", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(int(DUR * 30)): enc.stdin.write(kare(f / 30).convert("RGB").tobytes())
        enc.stdin.close(); enc.wait(); print("ok")
