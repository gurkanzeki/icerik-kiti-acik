"""Kullanıcının kendi seslendirmesini videoya hazırlar.

    HF_HUB_DISABLE_XET=1 python3 -I seslendirme_hazirla.py KAYIT.(m4a|mp3|wav|mp4|ogg) [--model small|medium] [--max 10.6]

Adımlar:
  1. Temizleme: mono, 48 kHz, 80 Hz altı uğultu kesme, FFT gürültü azaltma, hafif de-esser,
     kompresör, -16 LUFS normalize
  2. Kelime zamanları (faster-whisper, Türkçe); sonra kelime zamanlarına göre baş/son sessizlik kırpma ve
     0.65 sn'den uzun duraklamaları ~0.5 sn'ye indirme (oda gürültüsünden etkilenmez)  ->  ses_temiz.wav
  3. Bloklara bölme: cümle sonlarından (yoksa virgül / en uzun duraklamadan), her blok <= --max sn (10 sn klip motorda %6'ya kadar esnetilir).
     Kesme noktası iki kelime arasındaki sessizliğin ortası -> kesmeler nefes aralarına denk gelir.
  ->  anlatim.json  {"audio": "ses_temiz.wav", "duration": .., "blocks": [{start, end, dur, clip_dur, text,
                     words: [[kelime, s, e], ...] (blok-yerel saniye)}]}
Ekrana bir plan tablosu basar: blok no, süre, istenecek klip süresi, metin.
"""
import sys, json, math, subprocess, argparse
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("kayit"); ap.add_argument("--model", default="small"); ap.add_argument("--max", type=float, default=10.6)
ap.add_argument("--no-pause-trim", action="store_true", help="uzun duraklamalara dokunma")
a = ap.parse_args()

# 1) temizleme zinciri (duraklama kırpma burada DEĞİL: oda gürültüsünde sessizlik algılayıcısı yanılıyor,
#    kırpmayı 2b'de whisper kelime zamanlarıyla yapıyoruz)
chain = ["highpass=f=80", "lowpass=f=14000", "afftdn=nr=12:nf=-42:tn=1",
         "deesser=i=0.35", "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3",
         "loudnorm=I=-16:TP=-1.5:LRA=9"]
pcm48 = subprocess.run(["ffmpeg", "-v", "error", "-i", a.kayit, "-vn", "-ac", "1", "-ar", "48000",
                        "-af", ",".join(chain), "-f", "f32le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(pcm48, np.float32).copy()

# 2) kelime zamanları
from faster_whisper import WhisperModel
x16 = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ac", "1", "-ar", "48000", "-i", "-",
                                    "-ar", "16000", "-f", "f32le", "-"], input=x.tobytes(), capture_output=True,
                                   check=True).stdout, np.float32)
m = WhisperModel(a.model, device="cpu", compute_type="int8")
segs, _ = m.transcribe(x16, language="tr", word_timestamps=True)
W = [[w.word.strip(), w.start, w.end] for s in segs for w in s.words if w.word.strip()]
if not W: sys.exit("Konuşma bulunamadı.")
# Türkçe ek ayrılmış gelirse ("Kongo" + "'yu", "%90" + "'ı") önceki kelimeyle birleştir
def merge_suffix(W):
    out = []
    for w, s, e in W:
        if out and w[:1] in "'’": out[-1] = [out[-1][0] + "'" + w[1:], out[-1][1], e]
        else: out.append([w, s, e])
    return out
W = merge_suffix(W)

# 2b) baş/son sessizliği ve uzun duraklamaları kelime zamanlarına göre kırp
SR, KEEP_PRE, KEEP_POST, MAXP, XF = 48000, 0.18, 0.30, 0.65, int(0.012 * 48000)
keep = [[max(0.0, W[0][1] - KEEP_PRE), None]]
if not a.no_pause_trim:
    for i in range(len(W) - 1):
        if W[i + 1][1] - W[i][2] > MAXP:
            keep[-1][1] = W[i][2] + KEEP_POST - 0.05      # 0.25 sn nefes + 0.25 sn giriş = ~0.5 sn kalır
            keep.append([W[i + 1][1] - 0.25, None])
keep[-1][1] = min(len(x) / SR, W[-1][2] + 0.45)
out, shift, newW, wi = [], 0.0, [], 0
for k, (s0, s1) in enumerate(keep):
    seg = x[int(s0 * SR):int(s1 * SR)].copy()
    if k > 0 and len(seg) > XF: seg[:XF] *= np.linspace(0, 1, XF)
    if k < len(keep) - 1 and len(seg) > XF: seg[-XF:] *= np.linspace(1, 0, XF)
    base = sum(len(o) for o in out) / SR
    while wi < len(W) and W[wi][1] < s1:
        w, ws, we = W[wi]; newW.append([w, round(ws - s0 + base, 3), round(min(we, s1) - s0 + base, 3)]); wi += 1
    out.append(seg)
y = np.concatenate(out); W = newW; dur = len(y) / SR
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-i", "-", "ses_temiz.wav"],
               input=y.astype(np.float32).tobytes(), check=True)

# 3) bloklara bölme
n = len(W)
def gap(i):  # i ile i+1 arasındaki sessizlik
    return W[i + 1][1] - W[i][2] if i + 1 < n else 9
def cut_at(i):  # i. kelimeden sonra kesme zamanı: sessizliğin ortası, en fazla kelime sonu + 0.25 sn
    return dur if i == n - 1 else min((W[i][2] + W[i + 1][1]) / 2, W[i][2] + 0.25)
def cut_pen(i):  # kesme kalitesi: cümle sonu 0, virgül 3, diğer: duraklama ne kadar uzunsa o kadar iyi
    if i == n - 1 or W[i][0][-1:] in ".!?…": return 0.0
    if W[i][0][-1:] in ",;:": return 8.0
    return 24.0 - 8.0 * min(gap(i), 0.8) / 0.8   # cümle ortası kesme: klip cümlenin ortasında değişir, kaçın

# dinamik programlama: en az ceza ile tüm kaydı <= max sn bloklara böl
INF = float("inf"); best = [INF] * n; prev = [-1] * n
for j in range(n):
    for i in range(-1, j):
        s_t = 0.0 if i < 0 else cut_at(i)
        L = cut_at(j) - s_t
        if L > a.max: continue
        base = 0.0 if i < 0 else best[i]
        if base == INF: continue
        c = base + 4 + cut_pen(j) + (max(0.0, 3.0 - L) * 8)   # blok başı 4 (maliyet bloğa değil süreye bağlı), <3 sn blok cezası
        if c < best[j]: best[j], prev[j] = c, i
if best[n - 1] == INF: sys.exit(f"Bir kelime grubu {a.max} sn'ye sığmıyor; --max'ı artır ya da kaydı kontrol et.")
ends, j = [], n - 1
while j >= 0: ends.append(j); j = prev[j]
ends.reverse()

blocks, s_idx, s_t = [], 0, 0.0
for e_idx in ends:
    e_t = cut_at(e_idx)
    ws = [[w, round(s - s_t, 3), round(e - s_t, 3)] for w, s, e in W[s_idx:e_idx + 1]]
    d = e_t - s_t
    blocks.append(dict(start=round(s_t, 3), end=round(e_t, 3), dur=round(d, 3),
                       clip_dur=int(min(10, max(3, math.ceil(d / 1.06 + 0.1)))),
                       text=" ".join(w for w, _, _ in ws), words=ws))
    s_idx, s_t = e_idx + 1, e_t

json.dump(dict(audio="ses_temiz.wav", duration=round(dur, 3), blocks=blocks), open("anlatim.json", "w"),
          ensure_ascii=False, indent=1)
print(f"Temiz ses: ses_temiz.wav  ({dur:.2f} sn)  ->  {len(blocks)} blok\n")
print(f"{'#':>2}  {'süre':>5}  {'klip':>4}  metin")
for i, b in enumerate(blocks, 1):
    print(f"{i:>2}  {b['dur']:5.2f}  {b['clip_dur']:>3}s  {b['text']}")
print(f"\nToplam klip süresi: {sum(b['clip_dur'] for b in blocks)} sn  ->  tahmini video kredisi (gemini_omni_flash_1_1, 720p, 3 kr/sn): {3 * sum(b['clip_dur'] for b in blocks)}")
