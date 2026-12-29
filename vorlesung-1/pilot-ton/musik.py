"""python musik.py A tempo -> A/build/mix.wav. Musik und Effekte sind komplett synthetisiert und auf den Schnitt gelegt."""
import json,re,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;k=sys.argv[1];S=k[0];TL=json.loads(re.search(r"=(.*);",open(f"{k}/timeline.js").read(),re.S)[1]);C=TL["cues"];D=TL["duration"];N=int(D*SR);r=np.random.default_rng(3)
def w(i,s):
    c=C[i];return next(c["start"]+f*(c["end"]-c["start"]) for a,f in c["w"] if a.lower().startswith(s))
snap=w("a1","kappen")+.25;calc=C["j1"]["start"]-.55;res=w("j3","zehn");fin=w("j4","schwingung")
BPM={"A":104,"B":124,"C":112,"D":108,"E":84,"G":{"G1":76,"G2":88}.get(k)}[S];b=60/BPM;bar=4*b;t0=snap%bar-bar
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
        if S=="A":
            ch=[[57,60,64,67],[62,66,69,72],[55,59,62,66],[60,64,67,71]][n%4];ro=[33,38,31,36][n%4]
            if s in(0,3,6,10,14) and (l!=1 or s in(0,6)):[put(ep(m),t+.004*i,.13 if s==0 else .1,(i-1.5)*.25) for i,m in enumerate(ch)]
            if s in(0,3,7,8,11,14) and l>0:put(bass(ro+(12 if s in(7,14) else 0),b*.6),t,.30)
            if s in(0,10) and l>0 or (s==8 and l>=2):put(kick,t,.75)
            if s in(4,12):put(snp,t,.55,.1);l>=2 and put(clap,t,.22)
            if l>0 or s%4==2:put(hat(70),t+(b*.03 if s%2 else 0),.055 if s%2 else .10,.35)
        if S=="B":
            ch=[[57,60,64,69],[53,57,60,65],[60,64,67,72],[55,59,62,67]][n%4];ro=[33,29,36,31][n%4]
            if s%4==0 and l>0:put(kick,t,.85)
            if s in(4,12) and l>=1:put(clap,t,.42)
            if s%4==2 and l>0:put(hat(22),t,.15,.2)
            if l>=2 and s%2:put(hat(80),t,.06,-.3)
            if s%4!=0 and l>0:put(bass(ro+(12 if s%4==3 else 0),b/4),t,.34)
            if s%4==2 and l>=2:[put(sup(m,b*.5),t,.032,(i-1.5)*.4) for i,m in enumerate(ch)]
            if l!=1 or s%2==0:put(plk(ch[[0,2,1,3,2,0,3,1][s%8]]+12),t,.09 if l>=2 else .07,.5*(-1)**s)
        if S=="C":
            ro=[38,34,41,36][n%4];th=[[62,65,69],[62,65,70],[60,65,69],[60,64,67]][n%4]
            put(spc(ro+12+(0 if s%4 else 0)),t,.17 if s%4==0 else .10,-.2)
            if l>=2 and s%2==0:put(spc(th[(s//2)%3]+0),t,.11,.35)
            if l>=2 and s in(0,3,6,8,11,14):put(tom,t,.75 if s in(0,8) else .42,.1)
            if l in(1,) and s in(0,8):put(tom,t,.45)
            if s%4==0:put(tick,t,.16 if (s//4)%2==0 else .10,.4)
            if s in(4,12) and l>=2:put(clap,t,.22)
            if s==0:put(bass(ro-12+12,bar*.9),t,.30 if l else .2)
# --- D: Cyberpunk (e-Moll, Darksynth)
def rbass(m,d,cut):
    q=T(d);x=saw(hz(m),q,30)+.8*saw(hz(m)*1.006,q+.3,30)+.9*np.sin(2*np.pi*hz(m)*q);lo=F(x,cut*.45);hi=F(x,cut,o=2);e=np.exp(-q*16)
    return np.tanh((lo*(1-e)+hi*e)*1.3)*np.minimum(1,q*400)*np.clip((d-q)*60,0,1)
def arp(m,d=.22):q=T(d);x=np.sign(np.sin(2*np.pi*hz(m)*q))*.5+saw(hz(m)*1.004,q,20)*.4;return F(F(x,3600),250,"high")*np.exp(-q*11)*np.minimum(1,q*600)
def flaeche(m,d,a=1400):
    q=T(d);x=sum(saw(hz(m)*y,q+p,24) for y,p in((.992,.1),(.997,.27),(1.003,.43),(1.008,.61)));u=.5-.5*np.cos(2*np.pi*q/d);return (F(x,500)*(1-u)+F(x,a)*u)*np.minimum(1,q*2.5)*np.clip((d-q)*3,0,1)
def blade(m,d): # Bläser-Synthie mit Vibrato und leichtem Anschleifen
    q=T(d);f=hz(m)*(1-.03*np.exp(-q*9))*(1+.004*np.sin(2*np.pi*5.1*q)*np.minimum(1,q));ph=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(ph*i*c)/i for i in range(1,18) for c in(.998,1.003));u=np.minimum(1,q*3.5)*np.exp(-q*.5);return (F(x,700)*(1-u)+F(x,2800)*u)*np.minimum(1,q*9)*np.clip((d-q)*3,0,1)
q=T(.6);gs=F(r.normal(size=len(q)),[350,7000],"band");gs/=abs(gs).max();gate=np.where(q<.24,.45+.55*np.exp(-q*22),.45*np.exp(-(q-.24)*45));gsn=gs*gate+.7*np.sin(2*np.pi*(185*q+4*(1-np.exp(-q*30))))*np.exp(-q*16)
q=T(.4);ki=np.tanh(1.8*np.sin(2*np.pi*(46*q+11*(1-np.exp(-q*40))))*np.exp(-q*8))
if S=="D":
    CH=[(28,[52,55,59,64]),(24,[48,55,60,64]),(26,[50,57,62,66]),(23,[47,54,59,62])]
    for n in range(nb):
        B=t0+n*bar;ro,ch=CH[n%4]
        if B<D-.5:
            l=lvl(max(0,B+.05));[put(flaeche(m,min(bar*1.06,D-B) if B+bar<=D+1 else D-B,1500 if l!=1 else 800),B,.020 if l!=1 else .015,(i-1.5)*.5) for i,m in enumerate(ch) if B>-bar+.1]
        for s in range(16):
            t=B+s*b/4;l=lvl(t)
            if t<0 or t>D-.35 or snap-b<t<snap-.02:continue
            wob=.5+.5*np.sin(2*np.pi*(t-t0)/(bar*4))
            if s%4!=0 or l==0:put(rbass(ro+12+(12 if s in(3,11) and l>=2 else 0),b/4*.92,{0:300+900*max(0,t/snap)**2,1:420,2:1000+900*wob,3:1500+900*wob}[l]),t,.17 if l!=1 else .15)
            if l>0 and s in((0,8,10) if l>=2 else (0,8)):put(ki,t,.62 if l>=2 else .45)
            if s in(4,12) and l>0:put(gsn,t,.40 if l>=2 else .13)
            if l>=2 or (l==1 and s%2==0):put(hat(85 if s%4!=2 else 26),t,.09 if s%4==2 else .04,.3)
            if l!=1 or s%2==0:
                m=(ch+[c+12 for c in ch])[[0,2,3,5,7,5,3,2,1,3,4,6,7,6,4,3][s]]+12
                for e,(g,pp) in enumerate(((.06,-.4),(.026,.6),(.012,-.7))):put(arp(m),t+e*b*.75,g*(.6 if l in(0,1) else 1),pp)
    # Melodie nur dort, wo niemand spricht oder der Moment groß ist
    for t,ms in((C["a3"]["end"]-.15,((71,1.0),(74,.7))),(C["j4"]["end"]-.05,((71,.75),(76,2.6)))):
        for m,d in ms:put(blade(m,min(d*1.25,max(.3,D-t))),t,.055);put(blade(m-12,min(d*1.25,max(.3,D-t))),t,.035);t+=d
    # Tiefer Abwärts-Drop beim Kappen
    q=T(1.5);put(np.tanh(2*np.sin(2*np.pi*np.cumsum(38+150*np.exp(-q*5))/SR))*np.exp(-q*2.4),snap,.38)
# --- E: Mysterium (d-Moll mit phrygischer Färbung): tiefer Bordun, dunkle Streicher, Glocken, Herzschlag
if S=="E":
    def streicher(m,d):
        q=T(d);y=np.zeros(len(q))
        for c,p in((.996,.0),(1.0,1.9),(1.005,4.1)):
            ph=2*np.pi*np.cumsum(hz(m)*c*(1+.0025*np.sin(2*np.pi*(4.6+p*.15)*q+p)*np.minimum(1,q/1.5)))/SR;y+=sum(np.sin(ph*i+p*i)/i for i in range(1,16) if hz(m)*i<6000)
        u=.5-.5*np.cos(2*np.pi*q/d);return (F(y,600)*(1-u)+F(y,1500)*u)*np.minimum(1,q/1.1)*np.clip((d-q)/1.2,0,1)
    def pizz(m):q=T(.5);return F(saw(hz(m),q,14),1300)*np.exp(-q*11)*np.minimum(1,q*400)
    def glocke(m,d=3.2):q=T(d);return sum(a*np.sin(2*np.pi*hz(m)*h*q+.4*h)*np.exp(-q*z) for a,h,z in((1,1,1.5),(.55,2.76,2.6),(.3,5.4,4.5),(.35,.5,1.2)))*np.minimum(1,q*250)
    q=T(.5);herz=np.sin(2*np.pi*(44*q+5*(1-np.exp(-q*26))))*np.exp(-q*8)*np.minimum(1,q*300)
    q=T(2.8);taiko=np.sin(2*np.pi*(49*q+6*(1-np.exp(-q*16))))*np.exp(-q*2.6)+.3*F(r.normal(size=len(q)),420)*np.exp(-q*14)
    dq=T(D+2);bordun=sum(a*np.sin(2*np.pi*f*dq+.7*np.sin(2*np.pi*.07*dq*k+k)) for k,(a,f) in enumerate(((1,36.71),(.8,73.42),(.35,110.1),(.22,146.8),(.10,220.2)),1))*np.minimum(1,dq/1.5)
    put(bordun,0,.085);hauch=F(r.normal(size=len(dq)),[250,900],"band")*(.5+.5*np.sin(2*np.pi*dq/9.5));put(hauch,0,.035,.4);put(np.roll(hauch,SR*3),0,.035,-.4)
    CH=[[50,57,62,65],[51,55,58,63],[50,53,58,62],[49,52,57,64]];ST=[62,69,65,68,62,70,69,65]
    for n in range(nb):
        B=t0+n*bar;l=lvl(max(0,B+.05))
        if B>D-.8:continue
        for i,m in enumerate(CH[n%4]):put(streicher(m,min(bar*1.35,D-B+1)),B-.3,.030 if l!=1 else .021,(i-1.5)*.5)
        for s in range(8):
            t=B+s*b/2;l=lvl(t)
            if t<0 or t>D-1 or snap-b<t<snap-.02:continue
            # Ostinato treibt voran, damit Dunkel nicht müde wird
            put(pizz(CH[n%4][0]+(12 if s in(3,6) else 0)),t,(.17 if s%4==0 else .11)*(1 if l else .8),-.25)
            if l>=2:put(pizz(CH[n%4][[1,2,3,2,1,3,2,1][s]]+12),t+b/4,.055,.4)
            if s%4==0:put(herz,t,.42);put(herz,t+b*.36,.26)
            if l>=2 and s==0:put(taiko,t,.5 if n%2==0 else .3)
            if s%2==0:put(tick,t,.05,.5)
            if s in((2,5) if n%2 else (2,)):
                m=ST[(n*2+s)%8]+12;[put(glocke(m),t+e*b*.75,.045*g_,p_) for e,(g_,p_) in enumerate(((1,.3),(.4,-.6),(.18,.6)))]
    for t,ms in((C["a3"]["end"]-.1,(74,77,76)),(C["j4"]["end"]-.05,(74,77,81))):
        for j,m in enumerate(ms):put(glocke(m),t+j*b*.5,.085,(j-1)*.4)
    q=T(3.5);put(np.sin(2*np.pi*np.cumsum(30+70*np.exp(-q*4))/SR)*np.exp(-q*1.3),snap,.55)
# --- G: Staunen. Warme Flächen, Marimba, Glockenspiel, Filzklavier, Streicher. Kein Schlagzeug, kein laufender Bass.
if S=="G":
    dk=k=="G1" # G1 geheimnisvoll (d-Moll), G2 heller (F-Dur)
    def warm(m,d):
        q=T(d);y=sum(a*np.sin(2*np.pi*hz(m)*h*c*q+p+.6*np.sin(2*np.pi*.23*q+p)) for a,h in((1,1),(.42,2),(.2,3),(.09,4)) for c,p in((.9975,0),(1,2.1),(1.0025,4.2)));return y*np.minimum(1,q/1.6)**1.5*np.clip((d-q)/1.8,0,1)
    def geige(m,d):
        q=T(d);y=np.zeros(len(q))
        for c,p in((.9965,.2),(1,1.9),(1.004,4.1)):
            ph=2*np.pi*np.cumsum(hz(m)*c*(1+.0024*np.sin(2*np.pi*(4.9+p*.13)*q+p)*np.minimum(1,q/1.2)))/SR;y+=sum(np.sin(ph*i+p*i)/i for i in range(1,14) if hz(m)*i<7000)
        return F(y,1900)*np.minimum(1,q/(d*.55))**1.4*np.clip((d-q)/(d*.4),0,1)
    def marimba(m):q=T(.9);f=hz(m);return (np.sin(2*np.pi*f*q)*np.exp(-q*6)+.22*np.sin(2*np.pi*3.93*f*q)*np.exp(-q*22)+.06*np.sin(2*np.pi*9.2*f*q)*np.exp(-q*50))*np.minimum(1,q*350)
    def spiel(m):q=T(2.6);f=hz(m);return (np.sin(2*np.pi*f*q)*np.exp(-q*2.1)+.35*np.sin(2*np.pi*2.756*f*q)*np.exp(-q*5)+.12*np.sin(2*np.pi*5.4*f*q)*np.exp(-q*9))*np.minimum(1,q*300)
    def filz(m):q=T(3.2);f=hz(m);y=sum(a*np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*q)*np.exp(-q*(1.1+.7*h)) for h,a in enumerate((1,.5,.22,.1,.05),1));return F(y,1500)*np.minimum(1,q*140)
    def sub(m,d):q=T(d);return (np.sin(2*np.pi*hz(m)*q)+.25*np.sin(4*np.pi*hz(m)*q))*np.minimum(1,q/.5)*np.clip((d-q)/1.0,0,1)
    PR=[(38,[53,57,60,64]),(34,[50,57,62,65]),(41,[52,57,60,67]),(33,[52,55,60,64])] if dk else [(41,[53,57,60,67]),(36,[52,55,60,64]),(38,[53,57,60,65]),(34,[50,57,60,65])]
    MU=[0,2,1,3,2,4,3,1] if dk else [0,1,2,3,4,3,2,1];last=None
    ech=lambda x,t,g,p:[put(x,t+e*b*.75,g*v_,p*z_) for e,(v_,z_) in enumerate(((1,1),(.36,-1),(.14,.7)))]
    for n in range(nb):
        B=t0+n*bar;l=lvl(max(0,B+.05));ro,ch=PR[n%4]
        if B>D-1:continue
        L_=min(bar*1.45,D-B+1.5)
        for i,m in enumerate(ch):put(warm(m,L_),B-.4,.050,(i-1.5)*.45)
        put(sub(ro,L_),B-.2,.10)
        if l>=2 and n%2==0:put(geige(ch[3]+12,bar*2),B,.020,.35);put(geige(ch[1]+12,bar*2),B,.016,-.4)
        tn=ch+[ch[0]+12]
        for s in range(8):
            t=B+s*b/2
            if t<0 or t>D-1.5 or snap-b*1.2<t<snap-.02:continue
            l=lvl(t) # Marimba: beim Rechnen nur jede zweite Note, sonst ein leises Muster mit Lücken
            if (l==1 and s in(0,3,6)) or (l in(0,2,3) and s not in((4,) if n%2 else (2,7))):ech(marimba(tn[MU[(s+2*(n%2))%8]]+12),t,(.075 if s%4==0 else .052)*(.8 if l==1 else 1),.3*(-1)**s)
            if s==0:put(filz(ch[0]+(0 if dk else 12)),t,.075,-.15)
            if s==5 and n%2:put(filz(ch[2]+12),t,.055,.2)
        t=B+b*(2.5 if n%2 else 1.5)
        if 0<t<D-3 and not snap-b*1.5<t<snap and n%(2 if lvl(t)==1 else 1)==0:ech(spiel(ch[[3,2,1,2,3,1,2,3][n%8]]+(12 if ch[3]>64 else 24)-(0 if ch[3]>64 else 12)+12),t,.028,.55)
    # Beim Kappen und bei der Auflösung geht der Himmel auf: aufsteigende Töne statt Schlag
    for z_,m_ in((snap+.05,5),(C["a3"]["end"]-.05,3),(fin,6)):
        ch=PR[int((z_-t0)/bar)%4][1];lt=[c+o for o in(12,24,36) for c in ch][1:1+m_]
        for j,m in enumerate(lt):ech(spiel(m),z_+j*b/4,.050,(j%3-1)*.5)
    put(sub(26,3.2),snap,.30)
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
fxp(ding(81 if S not in "CDEG" else 74),res,.10);fxp(ding(88 if S not in "CDEG" else 81),fin,.10)
# --- Raum, Ducking, Mischung
h=np.exp(-T(1.1)*6)*r.normal(size=int(1.1*SR));h/=np.sqrt((h**2).sum());h=F(h,5000)
M=[]
for x in(L,Rr):
    y=x+(.30 if S=="G" else .13)*fftconvolve(x,h)[:len(x)]
    if S=="B": # Pumpen im Takt
        ph=((np.arange(len(y))/SR-t0)%b)/b;y*=np.where(np.arange(len(y))/SR>snap,.55+.45*np.minimum(1,ph*2.2),1)
    if S=="D": # Sidechain auf die Viertel
        ta=np.arange(len(y))/SR;ph=((ta-t0)%b)/b;y*=np.where(ta>snap,.6+.4*np.minimum(1,ph*2.6),1)
    M.append(y[:N])
vo=np.zeros(N+SR)
for i,c in C.items():
    if c["start"]>5000 or i not in("a1","a2","a3","j3","j4"):continue
    x,sr=sf.read(f"{k}/build/v/{i}.wav");x=resample_poly(x,SR,sr);x=F(x,80,"high");x=x+.35*F(x,3200,"high") # Präsenz
    a=np.abs(x)>.02;x*=.13/np.sqrt((x[a]**2).mean());x=np.tanh(x*2.2)/2.2*1.12;j=int(c["start"]*SR);vo[j:j+len(x)]+=x
vo=vo[:N];e=np.convolve((np.abs(vo[::48])>.012).astype(float),np.ones(220)/220,"same");e=np.interp(np.arange(N),np.arange(len(e))*48,np.clip(e*2.2,0,1));e=F(e,6,o=1)
g0={"A":.075,"B":.075,"C":.080,"D":.080,"E":.080,"G":.066}[S]/np.sqrt((np.array(M)**2).mean());duck=1-.52*e
f=np.ones(N);f[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR))
out=np.array([vo+m*g0*duck+fx[0][:N]*(.42 if S=="G" else .8)*(1-.25*e) for m in M])*f;out*=.93/max(.93,np.abs(out).max());sf.write(f"{k}/build/mix.wav",out.T,SR)
z=e>.9;rm=lambda x:20*np.log10(np.sqrt((x**2).mean()));print(k,"Stimme",round(rm(vo[z]),1),"dB, Musik darunter",round(rm((M[0]*g0*duck)[z]),1),"dB, Musik frei",round(rm((M[0]*g0)[e<.1]),1),"dB; snap",round(snap,2),"calc",round(calc,2))
