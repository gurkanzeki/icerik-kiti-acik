"""Seslendirme dosyalarından kelime kelime zaman damgası çıkarır (Türkçe).
Kullanım:  HF_HUB_DISABLE_XET=1 python3 -I kelime_zamanlari.py ses1.wav ses2.wav ...
Çıktı: ekrana transkript (telaffuz kontrolü için) + words.json [(kelime, başlangıç, bitiş), ...]
Kurulum: pip install faster-whisper
Notlar: Xet indirme protokolü proxy'de engelli -> HF_HUB_DISABLE_XET=1 şart.
        PyAV sürüm uyumsuzluğu yüzünden ses ffmpeg ile çözülüp numpy dizisi olarak veriliyor.
"""
import sys, json, subprocess
import numpy as np
from faster_whisper import WhisperModel

m = WhisperModel("small", device="cpu", compute_type="int8")
out = {}
for f in sys.argv[1:]:
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(pcm, np.float32)
    segs, _ = m.transcribe(audio, language="tr", word_timestamps=True)
    words = [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for s in segs for w in s.words]
    out[f] = words
    print(f, " ".join(w[0] for w in words))
json.dump(out, open("words.json", "w"), ensure_ascii=False, indent=0)
