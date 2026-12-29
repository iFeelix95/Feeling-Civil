"""Eigene Musik + Effekte (komplett synthetisiert) und Mischung mit der Erzählerstimme -> build/mix.wav"""
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;TL=json.loads(re.search(r"=(.*);",open("timeline.js").read(),re.S)[1]);C=TL["cues"];N=int(TL["duration"]*SR);rng=np.random.default_rng(3)
mus=np.zeros((N+SR*8,2));fx=np.zeros_like(mus);vo=np.zeros(N+SR*8)
hz=lambda m:440*2**((m-69)/12)
def put(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    e=min(len(x),len(b)-i);b[i:i+e,0]+=x[:e]*g*np.cos((pan+1)*np.pi/4);b[i:i+e,1]+=x[:e]*g*np.sin((pan+1)*np.pi/4)
def lp(x,f,k="low"):return sosfilt(butter(2,f,k,fs=SR,output="sos"),x)
def pad(m,d):
    t=np.arange(int((d+1.6)*SR))/SR;x=sum(np.sin(2*np.pi*hz(m)*(1+c)*t+p)+.25*np.sin(4*np.pi*hz(m)*(1+c)*t) for c,p in[(-.0025,0),(0,1),(.003,2)])
    return x*np.minimum(1,t/1.1)*np.clip((d+1.6-t)/1.6,0,1)
def bell(m,d=1.6):
    t=np.arange(int(d*SR))/SR;f=hz(m);return(np.sin(2*np.pi*f*t)*np.exp(-t*3.2)+.35*np.sin(2*np.pi*f*4*t)*np.exp(-t*11))*np.minimum(1,t/.004)
def bass(m,d):
    t=np.arange(int(d*SR))/SR;return np.tanh(1.4*np.sin(2*np.pi*hz(m)*t))*np.exp(-t*1.5)*np.minimum(1,t/.01)
B=60/92;BAR=4*B
dur=[(48,[60,64,67,71]),(45,[60,64,67,69]),(41,[60,65,69,72]),(43,[59,62,67,74])]
moll=[(45,[57,60,64,69]),(41,[57,60,65,69]),(38,[57,62,65,69]),(40,[56,59,64,68])]
t=0;i=0;s6,s7=C["s6a"]["start"],C["s7a"]["start"]
while t<TL["duration"]-2:
    dark=s6-1<t<s7-1;ro,ch=(moll if dark else dur)[i%4];quiet=t<C["sAa"]["start"]-4
    for m in ch:put(mus,pad(m-(12 if dark else 0),BAR),t,.028,(m%5-2)/4)
    if not quiet:
        put(mus,bass(ro-12,B*1.7),t,.16);put(mus,bass(ro-12,B*.9),t+2.5*B,.11)
        for k in range(4):
            n=rng.standard_normal(int(.05*SR))*np.exp(-np.arange(int(.05*SR))/SR*90);put(mus,lp(n,7000,"high"),t+(k+.5)*B,.05,.3)
    for k in range(8):
        if rng.random()<(.45 if quiet else .75):put(mus,bell(ch[[0,2,1,3,2,1,3,2][k]]+12),t+k*B/2,.045 if dark else .06,np.sin(k*1.7)*.6)
    t+=BAR;i+=1
def whoosh():
    n=int(.8*SR);x=rng.standard_normal(n);e=np.sin(np.linspace(0,np.pi,n))**2;return lp(lp(x,2600),350,"high")*e
def popp(f=520):
    t=np.arange(int(.16*SR))/SR;return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*24)*np.minimum(1,t/.003)
at=lambda c,f=0:C[c]["start"]+f*(C[c]["end"]-C[c]["start"])
put(fx,whoosh(),C["s1c"]["end"]+.3,.5)
for s in"AB2345678":put(fx,whoosh(),C[f"s{s}a"]["start"]-.5,.42)
put(fx,whoosh(),at("s8b",.86),.4)
for c,f in[("s1a",.35),("sAb",0.2),("sAb",0.27),("sAb",0.34),("sAb",0.42),("sAb",0.5),("sAc",0.12),("sAc",0.55),("sAd",0),("sAd",0.09),("sAd",0.18),("sAd",0.27),("sBa",0.42),("sBb",0.1),("sBb",0.32),("sBb",0.6),("sBb",0.8),("s1c",.78),("s2b",.1),("s3b",.72),("s3c",.4),("s3c",.8),("s4b",.02),("s4b",.42),("s5b",.5),("s5c",.5),("s5d",.12),("s5d",.33),("s5d",.5),("s5d",.66),("s5e",.72),("s6b",.18),("s6b",.5),("s6b",.8),("s7a",.25),("s7b",.12),("s7b",.25),("s7b",.36),("s7b",.52),("s7c",.12),("s7c",.52),("s8b",.36),("s8b",.52)]:put(fx,popp(430+rng.integers(0,5)*60),at(c,f),.17)
for k in range(3):put(fx,popp(500+k*140),C["s1c"]["end"]+.7+k*.16,.2)
q=np.arange(int(.5*SR))/SR;put(fx,np.sin(2*np.pi*(150*q+260*q*q))*np.exp(-q*7)*(1+.5*np.sin(2*np.pi*22*q)),at("s4a",.78),.3) # Loslassen
def rumble(a,b,g):
    n=int((b-a)*SR);x=lp(rng.standard_normal(n),90);x/=np.abs(x).max();tt=np.arange(n)/SR;put(fx,x*np.minimum(1,tt/1.5)*np.clip((b-a-tt)/1.2,0,1)*(.6+.4*np.sin(2*np.pi*tt)),a,g)
rumble(at("s1c",.12),at("s1c",.6),.35);rumble(s6+.9,s7-.3,.4)
ir=rng.standard_normal((int(1.8*SR),2))*np.exp(-np.arange(int(1.8*SR))/SR*3.8)[:,None]
wet=np.stack([fftconvolve(mus[:,c],ir[:,c])[:len(mus)] for c in(0,1)],1);mus+=wet*.5*np.abs(mus).max()/np.abs(wet).max()
for k,c in C.items():
    x,sr=sf.read(f"build/v/{k}.wav");x[-480:]*=np.linspace(1,0,480);x=resample_poly(x,SR,sr);x=lp(x,70,"high");act=np.abs(x)>.02;x*=.09/np.sqrt((x[act]**2).mean());i=int(c["start"]*SR);vo[i:i+len(x)]+=x
env=np.convolve((np.abs(vo)>.012).astype(float)[::480],np.ones(45)/45,"same");duck=1-.55*np.clip(np.interp(np.arange(len(vo)),np.arange(len(env))*480,env)*1.6,0,1)
mus*=.17/np.abs(mus).max();out=(mus*duck[:,None]+fx*.38)+vo[:,None]*1.35
out=out[:N];out[-3*SR:]*=np.linspace(1,0,3*SR)[:,None]**1.5;out=np.tanh(out*1.05);sf.write("build/mix.wav",out*.95/np.abs(out).max(),SR)
