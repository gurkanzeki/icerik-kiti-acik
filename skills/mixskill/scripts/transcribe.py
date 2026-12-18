"""Kelime zamanlari: python transcribe.py ses.mp3 words.json [en|tr] "Ozel, Isimler"
faster-whisper (pip install faster-whisper --break-system-packages). Dosya yolu yerine numpy dizi verilir (av hatasindan kacinmak icin)."""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
lang = sys.argv[3] if len(sys.argv) > 3 else 'en'
raw = subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ar','16000','-ac','1','-f','f32le','-'], capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
m = WhisperModel('small.en' if lang == 'en' else 'small', device='cpu', compute_type='int8')
segs, _ = m.transcribe(a, language=lang, word_timestamps=True, initial_prompt=sys.argv[4] if len(sys.argv) > 4 else None)
W = [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in segs for w in s.words]
json.dump(W, open(sys.argv[2], 'w'), ensure_ascii=False)
for i, w in enumerate(W): print(i, *w)
