"""Sahne klibi -> blok eşlemesi. Bir klip birden fazla bloğa yayılırsa toplam süreye esnetilip sırayla bölünür.
kullanım: python3 -I esle.py   (gelen/sahneNN.mp4 olanları işler, eksikleri listeler)"""
import json,subprocess,os
B=json.load(open('anlatim.json'))['blocks']
# (sahne, başlangıç_ofseti_sn, [blok_no...])  blok_no 1-tabanlı
ESLE=[("01",0,[1,2]),("02",0,[3]),("03",0,[4]),("04",0,[5,6]),("05",0,[7]),("06",0,[8]),("07",0,[9]),("08",0,[10]),
      ("09",0,[11]),("10",0,[12]),("02",5.5,[13]),("11",0,[14,15]),("12",0,[16,17]),("13",0,[18,19]),("14",0,[20,21]),("15",0,[22,23,24])]
def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
os.makedirs("clips",exist_ok=True); eksik=[]
for s,off,bl in ESLE:
  src=f"gelen/sahne{s}.mp4"
  if not os.path.exists(src): eksik.append(s); continue
  ds=[B[b-1]['dur']+0.12 for b in bl]; tot=sum(ds); L=dur(src)-off; r=max(1.0,tot/L); t=0
  for b,d in zip(bl,ds):
    vf=f"trim=start={off}:duration={L},setpts=PTS-STARTPTS,setpts={r:.4f}*PTS,trim=start={t}:duration={d},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5"
    af=f"atrim=start={off}:duration={L},asetpts=PTS-STARTPTS,atempo={max(0.5,1/r):.4f},atrim=start={t}:duration={d},asetpts=PTS-STARTPTS,apad"
    subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-filter_complex",f"[0:v]{vf}[v];[0:a]{af}[a]","-map","[v]","-map","[a]","-t",f"{d:.3f}",
      "-c:v","libx264","-crf","15","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k",f"clips/c{b}.mp4"],check=True)
    print(f"sahne{s} -> blok {b} ({d:.2f} sn, x{r:.2f})"); t+=d
print("EKSİK sahneler:", sorted(set(eksik)))
