"""AI klibini blok süresine esnet (+ses), 1080x1920'ye büyüt: uydur.py kaynak.mp4 blok_no(1..17) hedef.mp4"""
import sys,json,subprocess
src,bi,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
d=json.load(open('anlatim.json'))['blocks'][bi-1]['dur']+0.15
L=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout)
r=max(1.0,d/L)
has_a=b"audio" in subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_type","-of","csv=p=0",src],capture_output=True).stdout
vf=f"setpts={r:.4f}*PTS,fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5"
cmd=["ffmpeg","-v","error","-y","-i",src]
if has_a:
  at=1/r; af=f"atempo={max(0.5,at):.4f}"
  cmd+=["-filter_complex",f"[0:v]{vf}[v];[0:a]{af},apad[a]","-map","[v]","-map","[a]"]
else:
  cmd+=["-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-filter_complex",f"[0:v]{vf}[v]","-map","[v]","-map","1:a"]
cmd+=["-t",f"{d:.3f}","-c:v","libx264","-crf","15","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k",out]
subprocess.run(cmd,check=True); print(out,f"x{r:.2f}")
