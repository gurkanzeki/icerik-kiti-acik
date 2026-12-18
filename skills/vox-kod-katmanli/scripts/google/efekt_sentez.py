import numpy as np, subprocess
SR=48000
def save(x,path):
    x=x/ (np.abs(x).max()+1e-9)*0.95
    st=np.stack([x,x],1).astype(np.float32)
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-",path],input=st.tobytes(),check=True)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def lp(x,a):  # tek kutuplu alçak geçiren
    y=np.zeros_like(x); s=0.0
    for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
    return y
def lp_fast(x,cut):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(f/cut)**4); return np.fft.irfft(X,len(x))
rng=np.random.default_rng(3)
def taiko(dur=1.2,f0=62,gain=1.0):
    n=int(dur*SR); t=np.arange(n)/SR
    f=f0*(1+1.8*np.exp(-t/0.03)); ph=2*np.pi*np.cumsum(f)/SR
    body=np.sin(ph)*env(n,0.002,0.35)
    skin=lp_fast(rng.standard_normal(n),900)*env(n,0.001,0.06)*0.6
    return (body+skin)*gain
def boom(dur=4.0):
    n=int(dur*SR); t=np.arange(n)/SR
    f=28+70*np.exp(-t/0.25); ph=2*np.pi*np.cumsum(f)/SR
    sub=np.sin(ph)*env(n,0.004,1.3)
    crack=lp_fast(rng.standard_normal(n),2500)*env(n,0.001,0.25)
    rumble=lp_fast(rng.standard_normal(n),180)*env(n,0.05,1.6)*1.5
    return sub*1.2+crack*0.5+rumble
def build(dur=14.0,bpm0=80,bpm1=150,f0=60):
    n=int(dur*SR); x=np.zeros(n); t=0.0; k=0
    while t<dur-1.2:
        p=t/dur; bpm=bpm0+(bpm1-bpm0)*p**1.5; g=0.35+0.65*p
        h=taiko(1.2,f0 if k%4!=2 else f0*1.35,g); i=int(t*SR); x[i:i+len(h)]+=h[:n-i]
        if p>0.45 and k%2==1:  # araya küçük vuruş
            h2=taiko(0.6,f0*2.1,0.25*g); j=int((t+30/bpm)*SR)
            if j<n: x[j:j+len(h2)]+=h2[:n-j]
        t+=60/bpm; k+=1
    b=boom(4.0); i=int((dur-1.2)*SR); x=np.concatenate([x,np.zeros(int(3*SR))]); x[i:i+len(b)]+=b[:len(x)-i]*1.4
    sw=np.linspace(0,1,n)**3; noise=lp_fast(rng.standard_normal(n),3000)*sw*0.25; x[:n]+=noise
    return x
def heartbeat(dur=6.0,bpm=70):
    n=int(dur*SR); x=np.zeros(n); t=0.2
    while t<dur-0.6:
        for off,g in ((0,1.0),(0.18,0.7)):
            h=taiko(0.4,48,g); i=int((t+off)*SR); x[i:i+len(h)]+=h[:n-i]
        t+=60/bpm; bpm+=6
    return x
def drone(dur=12.0,f=55):
    n=int(dur*SR); t=np.arange(n)/SR; x=np.zeros(n)
    for d in (0,0.7,-0.6,1.3):
        x+=np.sign(np.sin(2*np.pi*(f+d)*t))*0.2+np.sign(np.sin(2*np.pi*(2*f+d)*t))*0.08
    x=lp_fast(x,400)*np.minimum(1,t/3)*np.minimum(1,(dur-t)/2)
    return x*(0.6+0.4*np.sin(2*np.pi*0.15*t))
save(build(14,80,150,60),"sfx/savas_build_14.wav")
save(build(9,95,165,58),"sfx/savas_build_9.wav")
save(build(6,110,170,64),"sfx/savas_build_6.wav")
save(boom(),"sfx/boom.wav")
save(heartbeat(),"sfx/kalp.wav")
save(drone(14),"sfx/drone14.wav")
save(drone(9,49),"sfx/drone9.wav")
x=taiko(1.5,52,1.0); save(x,"sfx/davul_tek.wav")
print("ok")
