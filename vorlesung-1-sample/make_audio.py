"""Ruhiger Klangteppich (synthetisiert) + Stimme -> build/mix.wav"""
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
SR=48000;TL=json.loads(re.search(r"=(.*);",open("timeline.js").read(),re.S)[1]);C=TL["cues"];N=int(TL["duration"]*SR);mus=np.zeros(N+SR*12);vo=np.zeros(N+SR*2)
hz=lambda m:440*2**((m-69)/12)
t=0;i=0
while t<TL["duration"]:
    for m in[[48,60,64,71],[45,60,64,67],[41,60,65,69],[43,59,62,69]][i%4]:
        q=np.arange(8*SR)/SR;x=(np.sin(2*np.pi*hz(m)*q)+.5*np.sin(2*np.pi*hz(m)*1.003*q+1))*np.minimum(1,q/2)*np.clip((8-q)/2,0,1);k=int(t*SR);mus[k:k+len(x)]+=x*(1.3 if m<55 else 1)
    t+=6;i+=1
mus*=.026/np.sqrt((mus**2).mean())
for k,c in C.items():
    x,sr=sf.read(f"build/v/{k}.wav");x[-480:]*=np.linspace(1,0,480);x=resample_poly(x,SR,sr);x=sosfilt(butter(2,70,"high",fs=SR,output="sos"),x);a=np.abs(x)>.02;x*=.12/np.sqrt((x[a]**2).mean());j=int(c["start"]*SR);vo[j:j+len(x)]+=x
out=mus[:N]*.55+vo[:N];out[-SR:]*=np.linspace(1,0,SR);sf.write("build/mix.wav",out*.95/max(.95,np.abs(out).max()),SR)
