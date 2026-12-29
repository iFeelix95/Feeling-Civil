"""Cyberpunk-Musik (komplett synthetisiert, folgt der Dramaturgie) + Effekte + Stimme -> build/mix.wav"""
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;TL=json.loads(re.search(r"=(.*);",open("timeline.js").read(),re.S)[1]);C=TL["cues"];D=TL["duration"];N=int(D*SR);r=np.random.default_rng(3)
def w(i,s,n=0):
    c=C[i];return [c["start"]+f*(c["end"]-c["start"]) for a,f in c["w"] if a.lower().startswith(s)][n]
st=lambda i:C[i]["start"]
en=lambda i:C[i]["end"]
snap=w("a1","kappen")+.25
# Dramaturgie: (Zeit, Stufe). 0 nur Flächen und leiser Puls (Herleitung), 1 gedämpfter Beat, 2 voller Beat, P Denkpause mit Ticken, A Aufbau
M=[(0,"A"),(snap,2),(en("a3")+.8,1),(st("b3")-.2,0),(w("b5","freiheitsgrad"),2),(st("c1")-.4,1),(w("c1","kraft"),0),(w("c3","achtmal"),2),(st("c4")-.2,0),
 (st("d1")-.4,2),(st("d2")-.2,0),(w("d5","da"),2),(st("e1")-.4,1),(en("e1"),"P"),(st("e2")-.1,1),(st("f1")-.4,1),(st("f2")-.2,0),(w("f3","kürzt"),1),
 (st("g1")-.4,1),(st("g2")-.2,0),(w("g3","genau"),1),(st("g4")-.2,0),(st("g5")-.1,2),(st("h1")-.4,1),(st("h2")-.2,0),(w("h3","amplitude"),1),
 (st("i1")-.4,1),(st("i2")-.2,0),(w("i3","eins"),1),(st("j1")-.4,2),(st("j2")-.2,1),(st("j3")-.2,1),(w("j3","zehn"),2),(st("j4")-.1,1),(w("j4","schwingung"),2),(st("j5")-.3,0),(st("j6")-.1,1),(w("j7","fünfhundert"),1),(w("j7","bemessungs"),2),
 (st("k1")-.4,1),(en("k1"),"P"),(st("k2")-.05,2),(st("k3")-.3,0),(st("l1")-.4,2),(w("l1","erstens"),1),(st("m1")-.4,2),(st("m2")-.3,1),(w("m2","lange"),0),(st("m3")-.2,1),(w("m3","warum"),2)]
BPM=108;b=60/BPM;bar=4*b;t0=snap%bar-bar
grid=lambda t:t0+round((t-t0)/b)*b # Wechsel sitzen auf einem Schlag
M=[(m if i<2 else grid(m),x) for i,(m,x) in enumerate(M)]
def lvl(t):
    x="A"
    for m,y in M:
        if t>=m-.02:x=y
    return x
hz=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(d*SR))/SR
F=lambda x,f,ty="low",o=2:sosfilt(butter(o,f,ty,fs=SR,output="sos"),x)
Z=N+SR*8;BUS={k:np.zeros((2,Z)) for k in("drum","syn","fx")}
def put(x,t,g=1,p=0,bus="syn"):
    j=int(t*SR)
    if j<0:x=x[-j:];j=0
    if j>=N:return
    x=x[:Z-j];B=BUS[bus];B[0,j:j+len(x)]+=x*g*(1-max(0,p));B[1,j:j+len(x)]+=x*g*(1+min(0,p))
saw=lambda f,q,n=14:sum(np.sin(2*np.pi*f*i*q)/i for i in range(1,n) if f*i<9000)
MEM={}
def memo(f):
    def h(*a):
        k=(f.__name__,)+a
        if k not in MEM:MEM[k]=f(*a)
        return MEM[k]
    return h
@memo
def rbass(m,d,cut):
    q=T(d);x=saw(hz(m),q,30)+.8*saw(hz(m)*1.006,q+.3,30)+.9*np.sin(2*np.pi*hz(m)*q);e=np.exp(-q*16)
    return np.tanh((F(x,cut*.45)*(1-e)+F(x,cut)*e)*1.3)*np.minimum(1,q*400)*np.clip((d-q)*60,0,1)
@memo
def arp(m,bright):
    q=T(.22);x=np.sign(np.sin(2*np.pi*hz(m)*q))*.5+saw(hz(m)*1.004,q,20)*.4;return F(F(x,bright),250,"high")*np.exp(-q*11)*np.minimum(1,q*600)
@memo
def flaeche(m,d,a):
    q=T(d);x=sum(saw(hz(m)*y,q+p,24) for y,p in((.992,.1),(.997,.27),(1.003,.43),(1.008,.61)));u=.5-.5*np.cos(2*np.pi*q/d);return (F(x,500)*(1-u)+F(x,a)*u)*np.minimum(1,q*2.5)*np.clip((d-q)*3,0,1)
def blade(m,d):
    q=T(d);f=hz(m)*(1-.03*np.exp(-q*9))*(1+.004*np.sin(2*np.pi*5.1*q)*np.minimum(1,q));ph=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(ph*i*c)/i for i in range(1,18) for c in(.998,1.003));u=np.minimum(1,q*3.5)*np.exp(-q*.5);return (F(x,700)*(1-u)+F(x,2800)*u)*np.minimum(1,q*9)*np.clip((d-q)*3,0,1)
hat=[(lambda q:F(r.normal(size=len(q)),7500,"high")*np.exp(-q*dd))(T(.2)) for dd in(85,85,85,26)]
q=T(.6);gs=F(r.normal(size=len(q)),[350,7000],"band");gs/=abs(gs).max();gate=np.where(q<.24,.45+.55*np.exp(-q*22),.45*np.exp(-(q-.24)*45));gsn=gs*gate+.7*np.sin(2*np.pi*(185*q+4*(1-np.exp(-q*30))))*np.exp(-q*16)
q=T(.4);ki=np.tanh(1.8*np.sin(2*np.pi*(46*q+11*(1-np.exp(-q*40))))*np.exp(-q*8))
q=T(.06);tick=np.sin(2*np.pi*2300*q)*np.exp(-q*130)+.5*np.sin(2*np.pi*3700*q)*np.exp(-q*180)
# Drei Harmoniefolgen (e-Moll, a-Moll, h-Moll) wechseln kapitelweise, damit sich über neun Minuten nichts totläuft
PRO=[[(28,[52,55,59,64]),(24,[48,55,60,64]),(26,[50,57,62,66]),(23,[47,54,59,62])],
     [(33,[52,57,60,64]),(29,[53,57,60,65]),(24,[52,55,60,64]),(31,[50,55,59,62])],
     [(23,[50,54,59,62]),(31,[50,55,59,62]),(26,[50,54,57,62]),(33,[49,52,57,61])]]
ARP=[[0,2,3,5,7,5,3,2,1,3,4,6,7,6,4,3],[0,3,5,7,3,5,7,5,1,3,6,7,4,6,3,1],[7,5,3,5,6,4,2,4,5,3,1,3,4,2,0,2]]
kap=lambda t:max([k for k in range(13) if t>=st("abcdefghijklm"[k]+"1")-.9] or [0])
nb=int((D-t0)/bar)+2;letzter=None
for n in range(nb):
    B=t0+n*bar
    if B>D-.5:break
    kp=kap(B+bar/2);PR=PRO[[0,1,0,2,2,1,0,1,2,0,1,2,0][kp]];ar=ARP[(kp+n//8)%3];ro,ch=PR[n%4];tp=0
    l=lvl(max(0,B+.05));g={"A":.020,0:.021,1:.017,2:.018,"P":.012}[l]
    for i,m in enumerate(ch):put(flaeche(m,round(bar*1.06,4),{"A":1500,0:1100,1:900,2:1500,"P":700}[l]),B,g,(i-1.5)*.5)
    for s in range(16):
        t=B+s*b/4;l=lvl(t)
        if t<0 or t>D-.4 or snap-b<t<snap-.02:continue
        nxt=lvl(t+b/2) # halber Schlag Luft, bevor der volle Beat kommt
        if nxt==2 and l!=2 and t>snap:continue
        wob=round((.5+.5*np.sin(2*np.pi*(t-t0)/(bar*4)))*6)/6
        if l=="P":
            if s%4==0:put(tick,t,.20 if (s//4)%2==0 else .13,.2)
            if s in(0,8):put(ki,t,.22,bus="drum")
            continue
        cut={"A":300+round(9*max(0,t/snap)**2)*100,0:340,1:460,2:1000+900*wob}[l]
        if l=="A" or (l==0 and s in(0,3,6,8,11,14)) or (l==1 and s%2==0 and s%8) or (l==2 and s%4):put(rbass(ro+12+(12 if s in(3,11) and l==2 else 0)+(12 if ro<24 else 0),round(b/4*(.92 if l in("A",2) else 1.7),4),cut),t,{"A":.17,0:.12,1:.15,2:.17}[l])
        if l in(1,2) and s in((0,8,10) if l==2 else (0,8)):put(ki,t,.62 if l==2 else .42,bus="drum")
        if s in(4,12) and l in(1,2):put(gsn,t,.38 if l==2 else .11,bus="drum")
        if l==2 or (l==1 and s%4==2):put(hat[s%4 if s%4!=2 else 3],t,.085 if s%4==2 and l==2 else .04,.3,"drum")
        if l==2 and n%8==7 and s in(13,14,15):put(gsn,t,.16+.05*(s-13),bus="drum") # Übergang alle acht Takte
        if l in("A",2) or (l==1 and s%2==0) or (l==0 and s%4==0):
            m=(ch+[c+12 for c in ch])[ar[s]]+12
            for e,(gg,pp) in enumerate(((.06,-.4),(.026,.6),(.012,-.7))):put(arp(m,3600 if l==2 else 2000),t+e*b*.75,gg*{"A":.6,0:.5,1:.6,2:.9}[l],pp)
# Bläser-Melodie an den großen Momenten, nur in Sprechpausen
def mel(t,ms):
    for m,d in ms:put(blade(m,d*1.25),t,.055);put(blade(m-12,d*1.25),t,.035);t+=d
mel(en("a3")-.1,((71,.6),(74,.5)));mel(en("g5")-.05,((71,.6),(76,1.2)));mel(en("j4")-.05,((71,.75),(76,1.7)));mel(en("j7")-.05,((69,.6),(74,1.0)));mel(en("m3")-.05,((71,1.1),(74,1.1),(76,3.0)))
# --- Effekte auf den Schnitt
fxp=lambda x,t,g:put(x,t,g,0,"fx")
def woosh(d=.7):q=T(d);x=r.normal(size=len(q));e=np.sin(np.pi*np.clip(q/d,0,1))**2;return (F(x,[300,1400],"band")*(1-q/d)+F(x,[1200,5000],"band")*(q/d))*e
def riser(d):q=T(d);return F(r.normal(size=len(q)),[500,4500],"band")*(q/d)**3+.25*np.sin(2*np.pi*(120*q+70*q*q/d))*(q/d)**2
def ding(m):q=T(1.4);return sum(a*np.sin(2*np.pi*hz(m)*h*q)*np.exp(-q*z) for a,h,z in((1,1,4),(.5,2.0,6),(.25,3.01,9)))
pop=(lambda q:np.sin(2*np.pi*(420*q+900*q*q))*np.exp(-q*38))(T(.12))
def drop(t,g):q=T(1.5);put(np.tanh(2*np.sin(2*np.pi*np.cumsum(38+150*np.exp(-q*5))/SR))*np.exp(-q*2.4),t,g,bus="drum")
d=min(2.2,snap-.3);fxp(riser(d),snap-d,.30);drop(snap,.38)
q=T(.25);sn=F(r.normal(size=len(q))*np.exp(-q*70),900,"high")+.6*np.sin(2*np.pi*(300*q-420*q*q))*np.exp(-q*30);fxp(sn,snap+.1,.34)
for t in [grid(st("g5")-.1),grid(w("j4","schwingung")),grid(w("d5","da")),grid(st("k2")-.05),grid(w("m3","warum"))]:drop(t,.24);fxp(riser(1.3),t-1.3,.13)
for k in "bcdefghijklm":fxp(woosh(),st(k+"1")-.95,.17)
for i,s in(("b2","fassen"),("b3","feder"),("b4","dämpfer"),("d2","last"),("d2","federkraft"),("d2","dämpfungskraft"),("g1","null"),("j1","behälter"),("j1","schaft"),("j1","stahlbeton"),("j3","zwanzig"),("j4","zehn"),("j5","zentimeter"),("j5","fünfzehn"),("m1","tragwerk"),("m1","modell"),("m1","newton"),("m1","lösung"),("m2","vierzig"),("m2","steifigkeit")):fxp(pop,w(i,s)-.05,.16)
for i,s,m in(("b5","freiheitsgrad",79),("c2","drei",79),("d5","da",83),("e2","ruhelage",79),("e2","umkehrpunkten",83),("f3","heraus",79),("g4","quadrat",79),("g5","eigenkreisfrequenz",88),("i3","eins",79),("j2","rund",79),("j3","zehn",81),("j4","schwingung",88),("j6","zwei",83),("j7","fünfhundert",79),("j7","zehntausend",83),("k2","schneller",83),("l1","nimm",79),("l2","faktor",79),("l3","wurzel",79)):fxp(ding(m),w(i,s),.085)
# --- Raum, Sidechain, Ducking, Mischung
h=np.exp(-T(1.1)*6)*r.normal(size=int(1.1*SR));h/=np.sqrt((h**2).sum());h=F(h,5000);ta=np.arange(N)/SR;auf=np.zeros(N)
for i,(m,x) in enumerate(M):
    if x in(1,2):auf[int(m*SR):int((M[i+1][0] if i+1<len(M) else D)*SR)]=.4 if x==2 else .22
ph=((ta-t0)%b)/b;pump=1-auf*(1-np.minimum(1,ph*2.6));mu=[]
for c in(0,1):
    s=BUS["syn"][c];s=s+.17*fftconvolve(s,h)[:Z];dr=BUS["drum"][c];dr=dr+.05*fftconvolve(dr,h)[:Z];mu.append(s[:N]*pump+dr[:N])
mu=np.array(mu);vo=np.zeros(N+SR*2)
for i,c in C.items():
    x,sr=sf.read(f"build/v/{i}.wav");x[-480:]*=np.linspace(1,0,480);x=resample_poly(x,SR,sr);x=F(x,80,"high");x=x+.35*F(x,3200,"high");a=np.abs(x)>.02;x*=.13/np.sqrt((x[a]**2).mean());x=np.tanh(x*2.2)/2.2*1.12;j=int(c["start"]*SR);vo[j:j+len(x)]+=x
vo=vo[:N];e=np.convolve((np.abs(vo[::48])>.012).astype(float),np.ones(220)/220,"same");e=np.clip(e*2.2,0,1);e=F(np.interp(np.arange(N),np.arange(len(e))*48,e),6,o=1)
vm=np.zeros(N)
for m,x in M:vm[int(m*SR):]=1 if x in("A",2) else 0
voll=vm>.5;mu*=.080/np.sqrt((mu[:,voll]**2).mean())
gl=np.ones(N)
for m,x in M:gl[int(m*SR):]={0:1.4,1:1.25,"P":1.3}.get(x,1)
mu*=F(gl-1,3,o=1)+1 # ruhige Teile nicht absacken lassen
duck=1-.52*e;f=np.ones(N);f[-int(1.8*SR):]=np.linspace(1,0,int(1.8*SR))
out=(vo+mu*duck+BUS["fx"][:,:N]*.8*(1-.25*e))*f;out*=.93/max(.93,np.abs(out).max());sf.write("build/mix.wav",out.T,SR)
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);z=e>.9;L=np.empty(N,"<U1")
for m,x in M:L[int(m*SR):]=str(x)
print("Stimme",db(vo[z]),"dB; Musik unter Stimme je Stufe",{k:db((mu[0]*duck)[z&(L==k)]) for k in "A012"},"frei",{k:db(mu[0][(e<.1)&(L==k)]) for k in "A012P"},"Anteil",{k:round(float((L==k).mean()),2) for k in "A012P"})
