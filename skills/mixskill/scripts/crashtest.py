"""Render oncesi her 7. kareyi cizip hata yakalar: python crashtest.py <proje_modulu>"""
import sys, os, importlib, cairo
sys.path.insert(0, os.getcwd())
m = importlib.import_module(sys.argv[1]); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
for n in range(0, int(m.TOTAL*30), 7): m.frame(cairo.Context(s), n/30)
print('all ok')
