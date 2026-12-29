"""python musik.py A tempo -> A/build/mix.wav. Musik und Effekte sind komplett synthetisiert und auf den Schnitt gelegt."""
import json,re,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;k=sys.argv[1];TL=json.loads(re.search(r"=(.*);",open(f"{k}/timeline.js").read(),re.S)[1]);C=TL["cues"];D=TL["duration"];N=int(D*SR);r=np.random.default_rng(3)
def w(i,s):
    c=C[i];return next(c["start"]+f*(c["end"]-c["start"]) for a,f in c["w"] if a.lower().startswith(s))
snap=w("a1","kappen")+.25;calc=C["j1"]["start"]-.55;res=w("j3","zehn");fin=w("j4","schwingung" if k!="A" else "schwingung")
BPM={"A":104,"B":124,"C":112}[k];b=60/BPM;bar=4*b;t0=snap%bar-bar
hz=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(d*SR))/SR
F=lambda x,f,ty="low",o=2:sosfilt(butter(o,f,ty,fs=SR,output="sos"),x)
L=np.zeros(N+SR*6);Rr=np.zeros(N+SR*6)
def put(x,t,g=1,p=0):
    j=int(t*SR)
    if j<0:x=x[-j:];j=0
    if j>=N:return
    x=x[:len(L)-j];L[j:j+len(x)]+=x*g*(1-max(0,p));Rr[j:j+len(x)]+=x*g*(1+min(0,p))
q=T(.35);kick=np.sin(2*np.pi*(48*q+9*(1-np.exp(-q*32))))*np.exp(-q*11);kick[:200]+=np.linspace(.4,0,200)
q=T(.28);clap=F(r.normal(size=len(q)),[900,6000],"band")*(np.exp(-q*24)+.7*np.exp(-np.abs(q-.012)*400)+.6*np.exp(-np.abs(q-.024)*400));clap/=abs(clap).max()
q=T(.12);snp=F(r.normal(size=len(q)),[1500,4200],"band")*np.exp(-q*55);snp/=abs(snp).max()
hat=lambda d:(lambda q:F(r.normal(size=len(q)),7500,"high")*np.exp(-q*d))(T(.2))
q=T(.8);tom=np.sin(2*np.pi*(62*q+4*(1-np.exp(-q*18))))*np.exp(-q*5.5)+.25*F(r.normal(size=len(q)),500)*np.exp(-q*22)
q=T(.06);tick=np.sin(2*np.pi*2300*q)*np.exp(-q*130)+.5*np.sin(2*np.pi*3700*q)*np.exp(-q*180)
saw=lambda f,q,n=14:sum(np.sin(2*np.pi*f*i*q)/i for i in range(1,n) if f*i<9000)
def bass(m,d):q=T(d);return F(saw(hz(m),q,8),520)*np.minimum(1,q*200)*np.clip((d-q)*40,0,1)*np.exp(-q*1.8)
def ep(m,d=.9):q=T(d);f=hz(m);return (np.sin(2*np.pi*f*q+1.6*np.exp(-q*7)*np.sin(2*np.pi*f*q))+.25*np.sin(2*np.pi*4*f*q)*np.exp(-q*18))*np.exp(-q*4)*np.minimum(1,q*300)
def sup(m,d):q=T(d);return F(sum(saw(hz(m)*x,q+p,16) for x,p in((.994,.1),(1,.23),(1.006,.41))),2600)*np.minimum(1,q*60)*np.clip((d-q)*20,0,1)
def plk(m,d=.3):q=T(d);return F(saw(hz(m),q,18),3200)*np.exp(-q*13)*np.minimum(1,q*500)
def spc(m,d=.24):q=T(d);return F(sum(saw(hz(m)*x,q+p,16) for x,p in((.996,.0),(1.004,.3))),2100)*np.exp(-q*11)*np.minimum(1,q*160)
def lvl(t): # Dramaturgie: 0 Aufbau, 2 voll, 1 Rechnen, 3 Finale
    return 0 if t<snap-.02 else 2 if t<calc else 1 if t<fin-.2 else 3
nb=int((D-t0)/bar)+2
for n in range(nb):
    B=t0+n*bar
    for s in range(16):
        t=B+s*b/4;l=lvl(t)
        if t<0 or t>D-.4:continue
        # kurze Pause direkt vor dem Kappen: Spannung
        if snap-b*1.0<t<snap-.02:continue
        if k=="A":
            ch=[[57,60,64,67],[62,66,69,72],[55,59,62,66],[60,64,67,71]][n%4];ro=[33,38,31,36][n%4]
            if s in(0,3,6,10,14) and (l!=1 or s in(0,6)):[put(ep(m),t+.004*i,.13 if s==0 else .1,(i-1.5)*.25) for i,m in enumerate(ch)]
            if s in(0,3,7,8,11,14) and l>0:put(bass(ro+(12 if s in(7,14) else 0),b*.6),t,.30)
            if s in(0,10) and l>0 or (s==8 and l>=2):put(kick,t,.75)
            if s in(4,12):put(snp,t,.55,.1);l>=2 and put(clap,t,.22)
            if l>0 or s%4==2:put(hat(70),t+(b*.03 if s%2 else 0),.055 if s%2 else .10,.35)
        if k=="B":
            ch=[[57,60,64,69],[53,57,60,65],[60,64,67,72],[55,59,62,67]][n%4];ro=[33,29,36,31][n%4]
            if s%4==0 and l>0:put(kick,t,.85)
            if s in(4,12) and l>=1:put(clap,t,.42)
            if s%4==2 and l>0:put(hat(22),t,.15,.2)
            if l>=2 and s%2:put(hat(80),t,.06,-.3)
            if s%4!=0 and l>0:put(bass(ro+(12 if s%4==3 else 0),b/4),t,.34)
            if s%4==2 and l>=2:[put(sup(m,b*.5),t,.032,(i-1.5)*.4) for i,m in enumerate(ch)]
            if l!=1 or s%2==0:put(plk(ch[[0,2,1,3,2,0,3,1][s%8]]+12),t,.09 if l>=2 else .07,.5*(-1)**s)
        if k=="C":
            ro=[38,34,41,36][n%4];th=[[62,65,69],[62,65,70],[60,65,69],[60,64,67]][n%4]
            put(spc(ro+12+(0 if s%4 else 0)),t,.17 if s%4==0 else .10,-.2)
            if l>=2 and s%2==0:put(spc(th[(s//2)%3]+0),t,.11,.35)
            if l>=2 and s in(0,3,6,8,11,14):put(tom,t,.75 if s in(0,8) else .42,.1)
            if l in(1,) and s in(0,8):put(tom,t,.45)
            if s%4==0:put(tick,t,.16 if (s//4)%2==0 else .10,.4)
            if s in(4,12) and l>=2:put(clap,t,.22)
            if s==0:put(bass(ro-12+12,bar*.9),t,.30 if l else .2)
# --- Effekte auf den Schnitt
fx=[np.zeros(N+SR*6)]
def fxp(x,t,g):j=max(0,int(t*SR));x=x[:len(fx[0])-j];fx[0][j:j+len(x)]+=x*g
def woosh(d=.7):
    q=T(d);x=r.normal(size=len(q));e=np.sin(np.pi*np.clip(q/d,0,1))**2;return (F(x,[300,1400],"band")*(1-q/d)+F(x,[1200,5000],"band")*(q/d))*e
d=min(2.2,snap-.3);q=T(d);x=F(r.normal(size=len(q)),[500,4500],"band")*(q/d)**3;x+=.25*np.sin(2*np.pi*(120*q+70*q*q/d))*(q/d)**2;fxp(x,snap-d,.30)
q=T(.25);sn=r.normal(size=len(q))*np.exp(-q*70);sn=F(sn,900,"high")+.6*np.sin(2*np.pi*(300*q-420*q*q))*np.exp(-q*30);fxp(sn,snap+.1,.34)
q=T(1.6);imp=np.sin(2*np.pi*(42*q+7*(1-np.exp(-q*14))))*np.exp(-q*3.2);fxp(imp,snap+.1,.55)
fxp(woosh(),C["a3"]["start"]-.45,.22);fxp(woosh(),calc-.25,.25)
def ding(m):q=T(1.4);return sum(a*np.sin(2*np.pi*hz(m)*h*q)*np.exp(-q*z) for a,h,z in((1,1,4),(.5,2.0,6),(.25,3.01,9)))
pop=lambda:(lambda q:np.sin(2*np.pi*(420*q+900*q*q))*np.exp(-q*38))(T(.12))
for t in(w("a3","zwei"),w("a3","zwei")+.45,w("j3","zwanzig"),w("j4","zehn")):fxp(pop(),t-.05,.22)
fxp(ding(81 if k!="C" else 74),res,.10);fxp(ding(88 if k!="C" else 81),fin,.10)
# --- Raum, Ducking, Mischung
h=np.exp(-T(1.1)*6)*r.normal(size=int(1.1*SR));h/=np.sqrt((h**2).sum());h=F(h,5000)
M=[]
for x in(L,Rr):
    y=x+.13*fftconvolve(x,h)[:len(x)]
    if k=="B": # Pumpen im Takt
        ph=((np.arange(len(y))/SR-t0)%b)/b;y*=np.where(np.arange(len(y))/SR>snap,.55+.45*np.minimum(1,ph*2.2),1)
    M.append(y[:N])
vo=np.zeros(N+SR)
for i,c in C.items():
    if c["start"]>5000 or i not in("a1","a2","a3","j3","j4"):continue
    x,sr=sf.read(f"{k}/build/v/{i}.wav");x=resample_poly(x,SR,sr);x=F(x,80,"high");x=x+.35*F(x,3200,"high") # Präsenz
    a=np.abs(x)>.02;x*=.13/np.sqrt((x[a]**2).mean());x=np.tanh(x*2.2)/2.2*1.12;j=int(c["start"]*SR);vo[j:j+len(x)]+=x
vo=vo[:N];e=np.convolve((np.abs(vo[::48])>.012).astype(float),np.ones(220)/220,"same");e=np.interp(np.arange(N),np.arange(len(e))*48,np.clip(e*2.2,0,1));e=F(e,6,o=1)
g0={"A":.075,"B":.075,"C":.080}[k]/np.sqrt((np.array(M)**2).mean());duck=1-.52*e
f=np.ones(N);f[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR))
out=np.array([vo+m*g0*duck+fx[0][:N]*.8*(1-.25*e) for m in M])*f;out*=.93/max(.93,np.abs(out).max());sf.write(f"{k}/build/mix.wav",out.T,SR)
z=e>.9;rm=lambda x:20*np.log10(np.sqrt((x**2).mean()));print(k,"Stimme",round(rm(vo[z]),1),"dB, Musik darunter",round(rm((M[0]*g0*duck)[z]),1),"dB, Musik frei",round(rm((M[0]*g0)[e<.1]),1),"dB; snap",round(snap,2),"calc",round(calc,2))
