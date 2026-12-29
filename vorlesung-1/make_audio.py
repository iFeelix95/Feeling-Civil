"""Geheimnisvolle Musik ohne Schlagzeug (Pilot G1, komplett synthetisiert, folgt der Dramaturgie) + Effekte + Stimme -> build/mix.wav"""
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;TL=json.loads(re.search(r"=(.*);",open("timeline.js").read(),re.S)[1]);C=TL["cues"];D=TL["duration"];N=int(D*SR);r=np.random.default_rng(3)
def w(i,s,n=0):
    c=C[i];return [c["start"]+f*(c["end"]-c["start"]) for a,f in c["w"] if a.lower().startswith(s)][n]
st=lambda i:C[i]["start"]
en=lambda i:C[i]["end"]
snap=w("a1","kappen")+.25
# Dramaturgie: (Zeit, Stufe). 0 Flächen und wenige Töne (Herleitung), 1 Marimba-Muster, 2 dazu Streicher und Glocken, P Denkpause mit Ticken, A Aufbau
M=[(0,"A"),(snap,2),(en("a3")+.8,1),(st("b3")-.2,0),(w("b5","freiheitsgrad"),2),(st("c1")-.4,1),(w("c1","kraft"),0),(w("c3","achtmal"),2),(st("c4")-.2,0),
 (st("d1")-.4,2),(st("d2")-.2,0),(w("d5","da"),2),(st("e1")-.4,1),(en("e1"),"P"),(st("e2")-.1,1),(st("f1")-.4,1),(st("f2")-.2,0),(w("f3","kürzt"),1),
 (st("g1")-.4,1),(st("g2")-.2,0),(w("g3","genau"),1),(st("g4")-.2,0),(st("g5")-.1,2),(st("h1")-.4,1),(st("h2")-.2,0),(w("h3","amplitude"),1),
 (st("i1")-.4,1),(st("i2")-.2,0),(w("i3","eins"),1),(st("j1")-.4,2),(st("j2")-.2,1),(st("j3")-.2,1),(w("j3","zehn"),2),(st("j4")-.1,1),(w("j4","schwingung"),2),(st("j5")-.3,0),(st("j6")-.1,1),(w("j7","fünfhundert"),1),(w("j7","bemessungs"),2),
 (st("k1")-.4,1),(en("k1"),"P"),(st("k2")-.05,2),(st("k3")-.3,0),(st("l1")-.4,2),(w("l1","erstens"),1),(st("m1")-.4,2),(st("m2")-.3,1),(w("m2","lange"),0),(st("m3")-.2,1),(w("m3","warum"),2)]
BPM=76;b=60/BPM;bar=4*b;t0=snap%bar-bar
grid=lambda t:t0+round((t-t0)/b)*b # Wechsel sitzen auf einem Schlag
M=[(m if i<2 else grid(m),x) for i,(m,x) in enumerate(M)]
def lvl(t):
    x="A"
    for m,y in M:
        if t>=m-.02:x=y
    return x
hz=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(d*SR))/SR
F=lambda x,f,ty="low",o=2:sosfilt(butter(o,f,ty,fs=SR,output="sos"),x)
Z=N+SR*8;BUS={k:np.zeros((2,Z)) for k in("syn","fx")}
def put(x,t,g=1,p=0,bus="syn"):
    j=int(t*SR)
    if j<0:x=x[-j:];j=0
    if j>=N:return
    x=x[:Z-j];B=BUS[bus];B[0,j:j+len(x)]+=x*g*(1-max(0,p));B[1,j:j+len(x)]+=x*g*(1+min(0,p))
MEM={}
def memo(f):
    def h(*a):
        k=(f.__name__,)+a
        if k not in MEM:MEM[k]=f(*a)
        return MEM[k]
    return h
@memo
def warm(m,d):
    q=T(d);y=sum(a*np.sin(2*np.pi*hz(m)*h*c*q+p+.6*np.sin(2*np.pi*.23*q+p)) for a,h in((1,1),(.42,2),(.2,3),(.09,4)) for c,p in((.9975,0),(1,2.1),(1.0025,4.2)));return y*np.minimum(1,q/1.6)**1.5*np.clip((d-q)/1.8,0,1)
@memo
def geige(m,d):
    q=T(d);y=np.zeros(len(q))
    for c,p in((.9965,.2),(1,1.9),(1.004,4.1)):
        ph=2*np.pi*np.cumsum(hz(m)*c*(1+.0024*np.sin(2*np.pi*(4.9+p*.13)*q+p)*np.minimum(1,q/1.2)))/SR;y+=sum(np.sin(ph*i+p*i)/i for i in range(1,14) if hz(m)*i<7000)
    return F(y,1900)*np.minimum(1,q/(d*.45))**1.4*np.clip((d-q)/(d*.4),0,1)
@memo
def marimba(m):q=T(.9);f=hz(m);return (np.sin(2*np.pi*f*q)*np.exp(-q*6)+.22*np.sin(2*np.pi*3.93*f*q)*np.exp(-q*22)+.06*np.sin(2*np.pi*9.2*f*q)*np.exp(-q*50))*np.minimum(1,q*350)
@memo
def spiel(m):q=T(2.6);f=hz(m);return (np.sin(2*np.pi*f*q)*np.exp(-q*2.1)+.35*np.sin(2*np.pi*2.756*f*q)*np.exp(-q*5)+.12*np.sin(2*np.pi*5.4*f*q)*np.exp(-q*9))*np.minimum(1,q*300)
@memo
def filz(m):q=T(3.2);f=hz(m);y=sum(a*np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*q)*np.exp(-q*(1.1+.7*h)) for h,a in enumerate((1,.5,.22,.1,.05),1));return F(y,1500)*np.minimum(1,q*140)
@memo
def sub(m,d):q=T(d);return (np.sin(2*np.pi*hz(m)*q)+.25*np.sin(4*np.pi*hz(m)*q))*np.minimum(1,q/.5)*np.clip((d-q)/1.0,0,1)
q=T(.06);tick=np.sin(2*np.pi*2300*q)*np.exp(-q*130)+.5*np.sin(2*np.pi*3700*q)*np.exp(-q*180)
# Harmoniefolgen (Bass, vier Töne) und Marimba-Muster wechseln kapitelweise, damit sich über neun Minuten nichts totläuft
PRO=[[(38,[53,57,60,64]),(34,[50,57,62,65]),(41,[52,57,60,67]),(33,[52,55,60,64])],  # d-Moll
     [(33,[55,60,64,67]),(41,[52,57,60,64]),(38,[53,57,60,65]),(40,[52,55,59,62])],  # a-Moll
     [(43,[53,58,62,65]),(39,[50,55,58,63]),(34,[50,57,62,65]),(41,[53,57,60,67])],  # g-Moll
     [(41,[52,57,60,64]),(36,[52,55,59,64]),(38,[53,57,60,64]),(34,[50,57,60,65])]]  # F-Dur, für die Auflösungen
FOL=[0,1,0,2,1,2,0,3,1,0,2,1,3];MUS=[[0,2,1,3,2,4,3,1],[0,1,3,2,4,2,1,3],[2,0,3,1,4,3,1,2]]
kap=lambda t:max([k for k in range(13) if t>=st("abcdefghijklm"[k]+"1")-.9] or [0])
nb=int((D-t0)/bar)+2;AK=[PRO[FOL[kap(t0+(n+.5)*bar)]][n%4] for n in range(nb)]
def ech(x,t,g,p):
    for e,(v_,z_) in enumerate(((1,1),(.36,-1),(.14,.7))):put(x,t+e*b*.75,g*v_,p*z_)
for n in range(nb):
    B=t0+n*bar;l=lvl(max(0,B+.05));ro,ch=AK[n];mu_=MUS[(kap(max(0,B))+n//8)%3];tn=ch+[ch[0]+12]
    if B>D-2:break
    for i,m in enumerate(ch):put(warm(m,round(bar*1.45,3)),B-.4,.050,(i-1.5)*.45)
    put(sub(ro,round(bar*1.45,3)),B-.2,.10)
    if l==2:put(geige(ch[3]+12,round(bar*1.6,3)),B-.3,.020,.35);put(geige(ch[1]+12,round(bar*1.6,3)),B-.3,.016,-.4)
    for s in range(8):
        t=B+s*b/2;l=lvl(t)
        if t<0 or t>D-2.5 or snap-b*1.2<t<snap-.02:continue
        if l=="P":
            if s%2==0:put(tick,t,.13 if s%4==0 else .08,.2)
            continue
        if s in {"A":(2,7) if n%2==0 else (4,),0:(0,5) if n%2==0 else (3,),1:(0,3,6),2:(0,2,3,5,6)}[l]:ech(marimba(tn[mu_[(s+2*(n%2))%8]]+12),t,(.075 if s%4==0 else .052)*(.8 if l==1 else 1),.3*(-1)**s)
        if s==0:put(filz(ch[0]),t,.075,-.15)
        if s==5 and n%2:put(filz(ch[2]+12),t,.055,.2)
    t=B+b*(2.5 if n%2 else 1.5);l=lvl(t)
    if 0<t<D-3 and l!="P" and not snap-b*1.5<t<snap and (l in("A",2) or n%2==0):
        c=ch[[3,2,1,2,3,1,2,3][n%8]];ech(spiel(c+24 if ch[3]>64 else c+24),t,.028,.55)
# Auflösungen: aufsteigende Glockentöne aus dem gerade klingenden Akkord statt eines Schlags
def auf(z,k,g=.050):
    ch=AK[min(nb-1,int((z-t0)/bar))][1]
    for j,m in enumerate([c+o for o in(12,24,36) for c in ch][1:1+k]):ech(spiel(m),z+j*b/4,g,(j%3-1)*.5)
auf(snap+.05,5);put(sub(26,3.2),snap,.30)
for z,k in((en("a3")-.05,3),(w("b5","freiheitsgrad"),3),(w("c3","achtmal"),3),(w("d5","da"),5),(w("f3","heraus"),3),(st("g5")-.05,6),(w("h3","pythagoras"),3),(w("i3","eins"),3),(w("j3","zehn"),3),(w("j4","schwingung"),6),(w("j7","bemessungs"),4),(st("k2")-.05,4),(w("m1","takt"),4),(en("m3")-.05,7)):auf(z,k)
# --- Effekte auf den Schnitt
fxp=lambda x,t,g:put(x,t,g,0,"fx")
def woosh(d=.7):q=T(d);x=r.normal(size=len(q));e=np.sin(np.pi*np.clip(q/d,0,1))**2;return (F(x,[300,1400],"band")*(1-q/d)+F(x,[1200,5000],"band")*(q/d))*e
def riser(d):q=T(d);return F(r.normal(size=len(q)),[500,4500],"band")*(q/d)**3+.25*np.sin(2*np.pi*(120*q+70*q*q/d))*(q/d)**2
pop=(lambda q:np.sin(2*np.pi*(420*q+900*q*q))*np.exp(-q*38))(T(.12))
d=min(2.2,snap-.3);fxp(riser(d),snap-d,.30);
q=T(.25);sn=F(r.normal(size=len(q))*np.exp(-q*70),900,"high")+.6*np.sin(2*np.pi*(300*q-420*q*q))*np.exp(-q*30);fxp(sn,snap+.1,.34)
for k in "bcdefghijklm":fxp(woosh(),st(k+"1")-.95,.17)
for i,s in(("b2","fassen"),("b3","feder"),("b4","dämpfer"),("d2","last"),("d2","federkraft"),("d2","dämpfungskraft"),("g1","null"),("j1","behälter"),("j1","schaft"),("j1","stahlbeton"),("j3","zwanzig"),("j4","zehn"),("j5","zentimeter"),("j5","fünfzehn"),("m1","tragwerk"),("m1","modell"),("m1","newton"),("m1","lösung"),("m2","vierzig"),("m2","steifigkeit")):fxp(pop,w(i,s)-.05,.16)
for i,s in(("c2","drei"),("e2","ruhelage"),("e2","umkehrpunkten"),("g4","quadrat"),("j2","rund"),("j6","zwei"),("j7","fünfhundert"),("j7","zehntausend"),("l1","nimm"),("l2","faktor"),("l3","wurzel")):auf(w(i,s),1,.06)
# --- Raum, Sidechain, Ducking, Mischung
h=np.exp(-T(1.1)*6)*r.normal(size=int(1.1*SR));h/=np.sqrt((h**2).sum());h=F(h,5000);mu=[]
for c in(0,1):
    s=BUS["syn"][c];s=s+.30*fftconvolve(s,h)[:Z];mu.append(s[:N])
mu=np.array(mu);vo=np.zeros(N+SR*2)
for i,c in C.items():
    x,sr=sf.read(f"build/v/{i}.wav");x[-480:]*=np.linspace(1,0,480);x=resample_poly(x,SR,sr);x=F(x,80,"high");x=x+.35*F(x,3200,"high");a=np.abs(x)>.02;x*=.13/np.sqrt((x[a]**2).mean());x=np.tanh(x*2.2)/2.2*1.12;j=int(c["start"]*SR);vo[j:j+len(x)]+=x
vo=vo[:N];e=np.convolve((np.abs(vo[::48])>.012).astype(float),np.ones(220)/220,"same");e=np.clip(e*2.2,0,1);e=F(np.interp(np.arange(N),np.arange(len(e))*48,e),6,o=1)
vm=np.zeros(N)
for m,x in M:vm[int(m*SR):]=1 if x in("A",2) else 0
voll=vm>.5;mu*=.066/np.sqrt((mu[:,voll]**2).mean())
gl=np.ones(N)
for m,x in M:gl[int(m*SR):]={0:.95,1:1.05,2:1.35}.get(x,1)
mu*=F(gl-1,3,o=1)+1 # Aha-Momente gehen auf
duck=1-.52*e;f=np.ones(N);f[-int(1.8*SR):]=np.linspace(1,0,int(1.8*SR))
out=(vo+mu*duck+BUS["fx"][:,:N]*.42*(1-.25*e))*f;out*=.93/max(.93,np.abs(out).max());sf.write("build/mix.wav",out.T,SR)
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);z=e>.9;L=np.empty(N,"<U1")
for m,x in M:L[int(m*SR):]=str(x)
print("Stimme",db(vo[z]),"dB; Musik unter Stimme je Stufe",{k:db((mu[0]*duck)[z&(L==k)]) for k in "A012"},"frei",{k:db(mu[0][(e<.1)&(L==k)]) for k in "A012P"},"Anteil",{k:round(float((L==k).mean()),2) for k in "A012P"})
