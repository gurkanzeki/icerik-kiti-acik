import sys, subprocess, numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from sahne import *
from kolaj import prop, tag, anim, SFX_LIB, ANTON, finish_layers, INK
import vox_engine as V
E = "../emperyalizm/"
DUR = 7.0
S = Sahne(DUR)
S.ekle("masa", Duz("masa.png", genislik=1000), z=2.6, x=0, y=-40)                       # uzak plan: Berlin masası
S.ekle("leo", prop(E + "propv/leopold", 430, walk=True), z=1.25, x=215, y=170, giris=2.6, flip_giris=True)
S.ekle("dipl", prop(E + "propv/diplomatlar", 270, walk=True), z=1.0,
       yol=[(0.3, -560, 250), (3.4, -70, 250)], yuru=True)                              # soldan yürüyerek gelir
S.ekle("tac", prop(E + "props/tac.png", 230), z=0.5, x=-250, y=520)                    # ön plan: bulanık taç
S.kamera([(0.0, dict(x=-170, y=0, zoom=1.0, focus=1.0, rot=0.0)),
          (3.6, dict(x=30, y=20, zoom=1.12, focus=1.0, rot=-0.5)),
          (5.2, dict(x=40, y=40, zoom=1.18, focus=1.25, rot=-0.8)),                       # odak Leopold'a
          (7.0, dict(x=-60, y=120, zoom=1.42, focus=0.5, rot=-2.2))])                     # rack focus: ön plandaki taç
S.toz(70)
def kare(t):
    fr = S.ciz(t)
    anim(fr, tag("BERLİN · 1884", 54, INK), 360, 170, t, 0.5, "drop", -3, drift=0.6)
    anim(fr, tag("MASADA TEK BİR AFRİKALI YOK", 34, (250, 240, 220), (150, 22, 26)), 360, 1100, t, 4.4, "pop", 2)
    vig, gr = finish_layers(); fr.alpha_composite(vig); fr.alpha_composite(gr[int(t * 12) % 4])
    return fr
if sys.argv[1] == "still":
    for ts in sys.argv[2:]: kare(float(ts)).convert("RGB").save(f"still_{ts}.png")
else:
    SR = 48000; N = int(DUR * SR); mix = np.zeros((N, 2), np.float32)
    ev = S.sesler(SFX_LIB) + [(0.5, f"file:{SFX_LIB['sticky']}@0.5"), (0.55, f"file:{SFX_LIB['tape']}@0.35"),
                              (4.4, f"file:{SFX_LIB['pop']}@0.45"), (5.6, f"file:{SFX_LIB['riser']}@0.35"), (6.85, f"file:{SFX_LIB['impact']}@0.45")]
    for t0, k in ev: V.place(mix, V.synth(k), t0, 1.0)
    m = V.load_audio(E + "audio/music.mp3")[int(40 * SR):int(40 * SR) + N] * 0.35; mix[:len(m)] += m
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "mix.wav"], input=mix.tobytes(), check=True)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", "mix.wav",
                            "-af", "loudnorm=I=-14:TP=-1.5", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", sys.argv[2]], stdin=subprocess.PIPE)
    for f in range(int(DUR * 30)): enc.stdin.write(kare(f / 30).convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); print("ok")
