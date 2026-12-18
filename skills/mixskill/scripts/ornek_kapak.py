"""Ornek kapak (1080x1920): yazilar ortadaki kare alanda (y 420-1500). python ornek_kapak.py"""
from ornek_cleopatra import *
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
grad_bg(c,hexc('#FF8A3D'),hexc('#FF4D7D')); rays(c,540,960,0.3,(1,1,1),alpha=0.22); dots(c,1.0)
pyramid(c,180,1880,260); pyramid(c,900,1900,200)
text(c,"EGGHEAD HISTORY",540,200,62,(1,1,1))
# center square 420-1500
text(c,"CLEOPATRA",540,540,138,hexc('#FFD93D'),rot=-0.03,sw=26)
label(c,"WASN'T EGYPTIAN?!",540,690,66,hexc('#E63946'),rot=0.03)
egg(c,560,1080,430,0.5,hat='cleo',lashes=True,expr='smug',look=(0.4,0))
cartouche_host(c,ST_YANA,215,1170,330,0.4,rot=-0.08)
for i in range(5): sparkle(c,300+i*130,860+(i%2)*500,30,i)
stamp(c,"THE CARPET TRICK",640,1420,52,hexc('#2F6FD6'),rot=-0.06)
s.write_to_png('EggheadHistory_Cleopatra_cover.png')
from PIL import Image
im=Image.open('EggheadHistory_Cleopatra_cover.png').convert('RGB'); im.save('EggheadHistory_Cleopatra_cover.jpg',quality=92)
im.resize((540,960)).save('cov_small.png')
