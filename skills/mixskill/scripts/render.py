"""Sahne sahne render: python render.py <proje_modulu> [sahne_no ...]  (bos = hepsi)
Her sahne ayri sc_XX.mp4 (gecici ad .tmp.mp4, basarida yeniden adlandirilir). 2 CPU varsa iki sureci ciftler/tekler diye ayir."""
import sys, subprocess, os, importlib, cairo
sys.path.insert(0, os.getcwd())
m = importlib.import_module(sys.argv[1]); W, H, FPS = 1080, 1920, 30
idx = [int(x) for x in sys.argv[2:]] or range(len(m.SCENES))
for k in idx:
    a, b, f = m.SCENES[k]
    n0 = round(a*FPS); n1 = round(b*FPS) if k < len(m.SCENES)-1 else round(m.TOTAL*FPS)
    tmp = f'sc_{k:02d}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),tmp], stdin=subprocess.PIPE)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for n in range(n0, n1):
        c = cairo.Context(s); c.set_source_rgb(0,0,0); c.paint(); m.frame(c, n/FPS); s.flush()
        p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.rename(tmp, f'sc_{k:02d}.mp4'); print('ok', k, n1-n0, flush=True)
