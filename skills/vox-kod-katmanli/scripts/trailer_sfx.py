"""Fragman tarzı sert efektler (sentez): boom, braam, subdrop, metal vuruş, riser, whoosh."""
import numpy as np, wave
SR = 48000
rng = np.random.default_rng(7)
def save(name, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.95
    st = np.stack([x, np.roll(x, 37)], 1)
    with wave.open(f"sfx_trailer/{name}.wav", "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
def t(d): return np.arange(int(d * SR)) / SR
def lp(x, a):            # tek kutuplu alçak geçiren (a sabit ya da dizi)
    a = np.broadcast_to(np.asarray(a, float), x.shape)
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s += a[i] * (x[i] - s); y[i] = s
    return y
def lpf(x, a, n=2):
    for _ in range(n): x = lp(x, a)
    return x
def verb(x, d=2.5, mix=0.35):
    ir = rng.standard_normal(int(d * SR)) * np.exp(-t(d) * 3.2); ir = lpf(ir, 0.25, 1)
    y = np.convolve(x, ir)[: len(x) + int(d * SR)] / 60
    out = np.zeros(len(y)); out[: len(x)] += x; return out * (1 - mix) + y * mix
def sat(x, k=2.5): return np.tanh(x * k) / np.tanh(k)

# BOOM: alt frekans darbe + toz gürültüsü + yankı
tt = t(3.0); f = 34 + 70 * np.exp(-tt * 9)
boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 1.6)
noise = lpf(rng.standard_normal(len(tt)), 0.05) * np.exp(-tt * 7) * 3
boom = sat(boom * 1.4 + noise, 2.2); save("boom", verb(boom, 3.0, 0.4))
# BRAAM: kalın, detune testere, yavaş açılan
tt = t(3.5); env = np.minimum(1, tt / 0.25) * np.exp(-np.maximum(0, tt - 0.6) * 1.1)
br = sum(((tt * (55 * (1 + d)) % 1) * 2 - 1) for d in (-0.012, -0.004, 0.0, 0.006, 0.013)) / 5
br += 0.6 * np.sin(2 * np.pi * 27.5 * tt)
br = sat(lpf(br, 0.035, 3) * 3, 2.0) * env; save("braam", verb(br, 3.0, 0.3))
# SUBDROP: 90→28 Hz iniş
tt = t(2.2); f = 28 + 62 * np.exp(-tt * 2.5)
sd = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 1.3); save("subdrop", sat(sd, 1.6))
# METAL VURUŞ: inharmonik kısmîler + darbe
tt = t(2.5); mt = sum(np.sin(2 * np.pi * fr * tt + rng.random() * 6) * np.exp(-tt * dk) for fr, dk in [(212, 3), (347, 4), (529, 5), (811, 6), (1243, 8)])
mt += rng.standard_normal(len(tt)) * np.exp(-tt * 40) * 2
save("metal", verb(sat(mt * 0.6, 1.5), 2.0, 0.45) )
# RISER: yükselen gürültü + ton (ters süpürme)
tt = t(2.0); env = (tt / 2.0) ** 2.5
rs = lpf(rng.standard_normal(len(tt)), 0.02 + 0.3 * (tt / 2.0) ** 2, 1) * 4 + np.sin(2 * np.pi * np.cumsum(200 + 900 * (tt / 2) ** 2) / SR) * 0.4
save("riser", rs * env)
# WHOOSH sert
tt = t(0.9); env = np.sin(np.pi * np.minimum(1, tt / 0.9)) ** 3
wh = lpf(rng.standard_normal(len(tt)), 0.08, 2) * 6 * env; save("whoosh_sert", wh)
print("ok")

# GEÇİŞ VURUŞU (sinematik): ters yankı emişi (0.45 sn) → derin darbe + havalı süpürme kuyruğu
pre = 0.45; tt = t(pre)
sw = lpf(rng.standard_normal(len(tt)), 0.03 + 0.25 * (tt / pre) ** 2, 1) * ((tt / pre) ** 3) * 5      # emiş
tt2 = t(2.6)
f = 40 + 55 * np.exp(-tt2 * 10)
thump = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt2 * 3.0) * 1.3
air = lpf(rng.standard_normal(len(tt2)), 0.12 * np.exp(-tt2 * 1.5) + 0.01, 1) * np.exp(-tt2 * 2.2) * 2.2   # süpürme kuyruğu
body = sat(thump + air, 1.8)
gec = np.concatenate([sw, body]); save("gecis", verb(gec, 2.6, 0.38))
print("gecis ok")
