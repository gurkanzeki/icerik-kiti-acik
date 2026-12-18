"""4K görselden yumuşak kamera hareketli klip (alt-piksel, titremesiz). kullanım: kenburns.py ad süre hareket"""
import sys,subprocess,numpy as np
from PIL import Image
src,dur,mv,out=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4]
W,H,FPS=1080,1920,30
im=Image.open(src).convert("RGB"); im=im.resize((2160,int(2160*im.height/im.width)),Image.LANCZOS)
SW,SH=im.size
# hareket: zoom0,zoom1, merkez x0,y0 -> x1,y1 (0-1 göreli)
M={"in":(1.0,1.16,.5,.55,.5,.55),"out":(1.18,1.0,.5,.5,.5,.5),"in_low":(1.02,1.22,.5,.62,.5,.70),
   "pan_r":(1.15,1.18,.42,.55,.58,.55),"pan_l":(1.15,1.18,.58,.55,.42,.55),"up":(1.12,1.18,.5,.66,.5,.48),
   "down":(1.12,1.18,.5,.45,.5,.62),"in_r":(1.0,1.2,.5,.55,.6,.62),"in_l":(1.0,1.2,.5,.55,.4,.62)}[mv]
z0,z1,x0,y0,x1,y1=M
def ease(u): return u*u*(3-2*u)
n=int(round(dur*FPS))+2
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-c:v","libx264","-preset","medium","-crf","14","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
for i in range(n):
  u=ease(i/max(1,n-1)); z=z0+(z1-z0)*u
  cw=SW/z; ch=cw*H/W
  if ch>SH/z*1.0: ch=SH/z; cw=ch*W/H
  cx=(x0+(x1-x0)*u)*SW; cy=(y0+(y1-y0)*u)*SH
  cx=min(max(cx,cw/2),SW-cw/2); cy=min(max(cy,ch/2),SH-ch/2)
  a=cw/W; e=ch/H
  fr=im.transform((W,H),Image.AFFINE,(a,0,cx-cw/2,0,e,cy-ch/2),Image.BICUBIC)
  p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print(out)
