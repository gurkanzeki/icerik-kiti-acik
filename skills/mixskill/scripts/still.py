"""Kontrol paftasi: python still.py <proje_modulu> cikti.png 5.0,12.8,20.5  (360x640 kucuk kareler, 4 sutun)"""
import sys, os, importlib, cairo, numpy as np
from PIL import Image
sys.path.insert(0, os.getcwd())
m = importlib.import_module(sys.argv[1]); W, H = 1080, 1920
ims = []
for t in [float(x) for x in sys.argv[3].split(',')]:
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); m.frame(c, t)
    b = np.ndarray((H, W, 4), np.uint8, s.get_data()); ims.append(Image.fromarray(b[..., [2, 1, 0]].copy()).resize((360, 640)))
cols = 4; rows = (len(ims) + cols - 1)//cols
sheet = Image.new('RGB', (360*cols, 640*rows), 'white')
for i, im in enumerate(ims): sheet.paste(im, ((i % cols)*360, (i//cols)*640))
sheet.save(sys.argv[2])
