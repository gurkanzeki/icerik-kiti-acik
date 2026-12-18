"""mixskill ses tasarimi: sentez SFX kutuphanesi + Misir/Phrygian tinili muzik yatagi.
Kullanim: build_bed(total, events, scene_starts, quiet_sections, out)
 events = [(zaman, 'pop'|'thud'|'crack'|'ding'|'chime'|'tada'|'sting'|'boing'|'cricket'|'rumble'|'splash'|'roll:5.3'|'drum'|'whoosh', kazanc)]
Muzik olcegi/bpm konuya gore degistirilebilir (scale, base, bpm)."""
import numpy as np, subprocess, wave
SR = 44100
rng = np.random.default_rng(3)

def env(n, a=0.005, d=0.2):
    t = np.arange(n)/SR
    e = np.minimum(1, t/a) * np.exp(-t/d)
    return e

def lp(x, k):  # simple one-pole lowpass, k in (0,1)
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)):
        acc += k*(x[i]-acc); y[i] = acc
    return y

def noise(n): return rng.standard_normal(n)

def whoosh(dur=0.45):
    n = int(dur*SR); x = noise(n)
    # band-ish sweep via moving average differences
    t = np.linspace(0, 1, n)
    k1 = 0.02 + 0.25*np.sin(np.pi*t)**2
    y = np.zeros(n); acc = 0.0
    for i in range(n): acc += k1[i]*(x[i]-acc); y[i] = acc
    y = y - lp(y, 0.01)
    return y*np.sin(np.pi*t)**1.5*1.8

def pop_s(f=600):
    n = int(0.12*SR); t = np.arange(n)/SR
    fr = f*np.exp(-t*25) + f*0.5
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n, 0.002, 0.04)*0.8

def ding(f=1320, d=0.6):
    n = int(d*1.5*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*f*t) + 0.5*np.sin(2*np.pi*f*2.01*t) + 0.25*np.sin(2*np.pi*f*3.02*t))*env(n, 0.002, d*0.4)*0.35

def thud(f=70):
    n = int(0.35*SR); t = np.arange(n)/SR
    fr = f*(1 + 2*np.exp(-t*30))
    return (np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n, 0.002, 0.12) + 0.3*lp(noise(n), 0.1)*env(n, 0.001, 0.03))*1.1

def crack():
    n = int(0.35*SR); y = np.zeros(n)
    for k in range(7):
        s = int(rng.uniform(0, 0.25)*SR); m = int(0.02*SR)
        y[s:s+m] += noise(m)*env(m, 0.0005, 0.006)*rng.uniform(0.5, 1)
    return y*1.2

def sting():
    n = int(0.9*SR); t = np.arange(n)/SR
    y = sum(np.sign(np.sin(2*np.pi*f*t))*0.15 for f in (220, 233.1, 311.1))
    return lp(y, 0.2)*env(n, 0.005, 0.35)*1.3

def chime():
    y = np.zeros(int(1.2*SR))
    for i, f in enumerate((1046.5, 1318.5, 1568, 2093)):
        s = int(i*0.07*SR); d = ding(f, 0.5); y[s:s+len(d)] += d[:len(y)-s]*0.7
    return y

def tada():
    y = np.zeros(int(1.4*SR))
    for i, f in enumerate((523.25, 659.25, 783.99, 1046.5)):
        s = int(i*0.08*SR); n = int(0.9*SR); t = np.arange(n)/SR
        d = (np.sin(2*np.pi*f*t) + 0.4*np.sin(2*np.pi*2*f*t))*env(n, 0.005, 0.35)*0.25
        y[s:s+n] += d[:len(y)-s]
    return y

def cricket():
    n = int(1.4*SR); t = np.arange(n)/SR
    am = (np.sin(2*np.pi*30*t) > 0.3).astype(float) * ((t % 0.5) < 0.18)
    return np.sin(2*np.pi*4300*t)*am*0.12

def boing():
    n = int(0.6*SR); t = np.arange(n)/SR
    fr = 300 + 200*np.sin(2*np.pi*8*t)*np.exp(-t*4)
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n, 0.003, 0.25)*0.4

def rumble(d=1.6):
    n = int(d*SR); x = lp(noise(n), 0.006)
    return x/np.max(np.abs(x))*np.sin(np.pi*np.arange(n)/n)*0.6

def splash():
    n = int(1.0*SR); x = noise(n); x = x - lp(x, 0.05)
    return x*env(n, 0.01, 0.25)*0.5

def roll(d):
    n = int(d*SR); t = np.arange(n)/SR
    x = lp(noise(n), 0.02)*(0.6 + 0.4*np.sin(2*np.pi*6*t))
    return x/np.max(np.abs(x))*0.35*np.minimum(1, np.minimum(t/0.2, (d-t)/0.3))

def drum(f=90):
    n = int(0.5*SR); t = np.arange(n)/SR
    fr = f*(1 + 1.5*np.exp(-t*20))
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n, 0.002, 0.18)*1.0


def build_bed(total, events, scene_starts, quiet_sections=(), outro_start=None, out='bed.wav',
              scale=(0, 1, 4, 5, 7, 8, 10, 12), base=146.83, bpm=100, music_gain=0.5, sfx_gain=0.55):
    N = int(total*SR) + SR
    sfx = np.zeros(N)
    def add(t, y, g=1.0):
        s = int(t*SR); e = min(N, s+len(y)); sfx[s:e] += y[:e-s]*g
    for s in scene_starts: add(s - 0.05, whoosh(), 0.55)
    i = 0
    for ev in events:
        t, name, g = ev[0], ev[1], (ev[2] if len(ev) > 2 else 0.6)
        if name == 'pop': y = pop_s(500 + (i % 5)*120); i += 1
        elif name.startswith('roll'): y = roll(float(name.split(':')[1]))
        elif name.startswith('ding'): y = ding(float(name.split(':')[1]) if ':' in name else 1320, 0.5)
        elif name.startswith('thud'): y = thud(float(name.split(':')[1]) if ':' in name else 70)
        elif name.startswith('drum'): y = drum(float(name.split(':')[1]) if ':' in name else 90)
        elif name == 'whoosh': y = whoosh(0.4)
        else: y = {'crack': crack, 'chime': chime, 'tada': tada, 'sting': sting, 'boing': boing, 'cricket': cricket,
                   'rumble': rumble, 'splash': splash}[name]()
        add(t, y, g)
    beat = 60/bpm; mus = np.zeros(N)
    def pluck(f, d=0.5):
        n = int(d*SR); tt = np.arange(n)/SR
        return sum(np.sin(2*np.pi*f*k*tt)/k**1.3 for k in range(1, 6))*env(n, 0.002, 0.18)*0.18
    pattern = [0, 2, 3, 4, 3, 2, 1, 0, 4, 5, 4, 3, 2, 1, 2, 0]
    for j in range(int(total/beat*2)):
        s = int(j*beat/2*SR); deg = pattern[j % 16]
        f = base*2**(scale[deg % len(scale)]/12)
        y = pluck(f*2); e = min(N, s+len(y)); mus[s:e] += y[:e-s]*(0.7 if j % 2 else 1.0)
        if j % 4 == 0: d = drum(110); e = min(N, s+len(d)); mus[s:e] += d[:e-s]*0.35
        if j % 4 == 3 or j % 8 == 6:
            m = int(0.06*SR); x = noise(m)*env(m, 0.001, 0.02)*0.25; e = min(N, s+m); mus[s:e] += x[:e-s]
    tt = np.arange(N)/SR
    mus += (np.sin(2*np.pi*base/2*tt) + 0.5*np.sin(2*np.pi*base*0.75*tt))*0.05
    g = np.ones(N)*0.55
    for a_, b_ in quiet_sections: g[int(a_*SR):int(b_*SR)] = 0.35
    if outro_start: g[int(outro_start*SR):] = 1.0
    k = int(0.5*SR); g = np.convolve(g, np.ones(k)/k, mode='same'); mus *= g
    fade = np.ones(N); fs = int((total - 1.2)*SR); fade[fs:] = np.linspace(1, 0, N - fs)
    mix = ((mus*music_gain + sfx*sfx_gain)*fade)[:int(total*SR)]
    mix = np.tanh(mix*1.2)/1.2; st = np.stack([mix, mix], 1)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(st, -1, 1)*32767*0.9).astype(np.int16).tobytes())
    return out
