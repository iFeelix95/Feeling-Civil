"""python korrektur/bauen.py voice  -> setzt die gewählten Sätze in voice/ ein | hoerprobe -> build/hp/*.wav + Liste. Alte Aufnahmen: ALT-Ordner als 2. Argument."""
import sys,os,json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
sys.path.insert(0,"korrektur");from plan import P;from wahl import W
ALT=sys.argv[-1];wd=json.load(open(ALT+"/words.json"));TX={s["id"]:s["t"].split() for s in json.load(open(ALT+"/script.json"))}
def rms(x):a=np.abs(x)>.02;return np.sqrt((x[a]**2).mean()) if a.any() else 1
def trim(x,sr,v=.03,h=.10,pos=False):
    e=np.sqrt(np.convolve(x**2,np.ones(int(.01*sr))/int(.01*sr),"same"));k=np.where(e>max(.006,e.max()*.018))[0];lr=(k[0]/sr,(len(x)-k[-1])/sr);x=x[max(0,k[0]-int(v*sr)):k[-1]+int(h*sr)].copy();f=int(.012*sr);x[:f]*=np.linspace(0,1,f);x[-f*3:]*=np.linspace(1,0,f*3);return (x,lr) if pos else x
def schnitt(x,sr,t): # leiseste Stelle kurz vor dem Wortanfang
    e=np.sqrt(np.convolve(x**2,np.ones(int(.05*sr))/int(.05*sr),"same"));a,b=int(max(0,t-.45)*sr),int((t+.12)*sr);return a+int(np.argmin(e[a:b])),e[a:b].min()
def saetze(i,varianten={}):
    """Liste (Text, Audio, Pause danach, neu?) je Satz"""
    x,sr=sf.read(f"{ALT}/{i}.wav");D=len(x)/sr;ref=rms(x);out=[]
    for k,s in enumerate(P.get(i,[{"alt":(0,None),"pause":None}])):
        if "alt" in s:
            a,b=s["alt"];w=TX[i];b=len(w) if b is None else b;g=[a]+[n+1 for n in range(a,b-1) if w[n][-1] in ".!?"]+[b];p=[0 if n==0 else len(x) if n==len(w) else schnitt(x,sr,wd[i][n]*D) for n in g];q=[z if isinstance(z,int) else z[0] for z in p]
            for z in p:
                if not isinstance(z,int) and z[1]>.02:print("Warnung: Schnitt nicht in Stille",i,round(float(z[1]),3))
            for n in range(len(g)-1):
                y,lr=trim(x[q[n]:q[n+1]],sr,pos=True);letzter=n==len(g)-2
                # natürliche Pause innerhalb des alten Teils erhalten
                nx=trim(x[q[n+1]:q[n+2]],sr,pos=True)[1][0] if not letzter else 0
                pz=s["pause"] if letzter else max(.05,lr[1]+nx-.13)/1.08
                out.append((" ".join(w[g[n]:g[n+1]]),y,pz or 0,False))
        else:
            j=varianten.get((i,k),W[i,k]);y,_=sf.read(f"build/takes/{j if isinstance(j,str) else f'{i}_{k}_{j}'}.wav");y=trim(y,sr);out.append((s["t"],y*ref/rms(y),s["pause"],True))
    return out,sr
def fuegen(L,sr):
    r=[]
    for n,(t,y,p,_) in enumerate(L):r.append(y);n<len(L)-1 and r.append(np.zeros(int(p*1.08*sr)))
    return np.concatenate(r)
if __name__=="__main__" and sys.argv[1]=="voice":
    for i in P:L,sr=saetze(i);sf.write(f"voice/{i}.wav",fuegen(L,sr),sr);print(i,round(len(fuegen(L,sr))/sr,1),"s"," / ".join(t for t,*_ in L))
