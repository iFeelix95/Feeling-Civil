"""python korrektur/hoerprobe.py ALT -> hoerprobe.mp4: jede Stelle mit Satz davor und danach, Text im Bild"""
import subprocess,textwrap
from bauen import *;from wahl import B
from PIL import Image,ImageDraw,ImageFont
import glob
ids=[s["id"] for s in json.load(open("script.json"))];OUT=[];T=0;sr=24000
# Nummer: Clip, Teile (Index in P), nur Buchstaben?
PKT=[("a1",[1]),("a2",[1]),("a3",[0]),("b2",[0]),("c3",[1]),("d2",[0]),("d5",[1,2]),("f1",[0,1]),("j3",[0,1]),("j5",[0]),("j5",[2]),("j7",[0,1]),("m3",[0]),
     ("b3",[1]),("c1",[1]),("c2",[1]),("c4",[1,2]),("g2",[1,2]),("g4",[1]),("g5",[1]),("j1",[1]),("j2",[1]),("m1",[1])]
from plan import P
HOLD=eval(re.search(r"HOLD=(\{.*?\})",open("timeline.py").read())[1])
def fenster(i,teile,var):
    L,_=saetze(i,var)
    pos=[];n=0
    for k,s in enumerate(P[i]): # Satzindizes je Teil
        if "alt" in s:
            a,e=s["alt"];w=TX[i];e=len(w) if e is None else e;m=1+sum(w[q][-1] in ".!?" for q in range(a,e-1))
        else:m=1
        pos.append(range(n,n+m));n+=m
    lo=pos[teile[0]][-1 if i=="d2" else 0];hi=pos[teile[-1]][-1];W=[list(x) for x in L[max(0,lo-1):hi+2]]
    if i=="d2":
        for x in W:x[3]=x[0].startswith("Der Trick")
    if hi+1>=len(L): # Folgesatz aus dem nächsten Abschnitt
        nx=ids[ids.index(i)+1];gap=HOLD.get(i,0)+(.45 if nx[0]==i[0] else .95);W[-1][2]=min(gap,1.6)/1;f,_=saetze(nx);W.append(list(f[0]));
        if len(f)>1 and len(f[0][1])/sr<1.2:W[-1][2]=f[0][2];W.append(list(f[1]))
        for x in W[-2:]:
            if x[0] in(f[0][0],f[1][0] if len(f)>1 else ""):x[3]=False
    return W
fo=lambda z,w=700:(lambda f:(f.set_variation_by_axes([w]) if hasattr(f,"set_variation_by_axes") and "wght" in open(FT,"rb").read(20000).decode("latin1") else 0,f)[1])(ImageFont.truetype(FT,z))
FT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf";FT=FT if os.path.exists(FT) else sorted(glob.glob("/usr/share/fonts/**/*.ttf",recursive=True))[0]
os.makedirs("build/hp",exist_ok=True);audio=[];bild=[]
def karte(titel,unter,W=None):
    im=Image.new("RGB",(1280,720),"#0b1530");d=ImageDraw.Draw(im);f=lambda z:ImageFont.truetype(FT,z);d.text((70,60),titel,font=f(54),fill="#ffc83d");d.text((70,135),unter,font=f(28),fill="#b9c6e6");y=230
    for t,_,_,neu in W or []:
        for z in textwrap.wrap(t,46):d.text((70,y),z,font=f(38),fill="#ffffff" if neu else "#7f8db5");y+=52
        y+=26
    n=f"build/hp/{len(bild)}.png";im.save(n);return n
liste=[]
for n,(i,t) in enumerate(PKT,1):
    for v in "AB":
        var={k:B[k] for k in B if k[0]==i and k[1] in t}
        if v=="B" and not var:continue
        W=fenster(i,t,var if v=="B" else {});x=fuegen(W,sr);sf.write("build/hp/x.wav",x,sr);subprocess.run(["ffmpeg","-y","-loglevel","error","-i","build/hp/x.wav","-af","atempo=1.08","build/hp/y.wav"],check=True);x,_=sf.read("build/hp/y.wav")
        hat=any(k[0]==i and k[1] in t for k in B);x=np.concatenate([np.zeros(int(.7*sr)),x*.13/rms(x),np.zeros(int(.6*sr))])
        bild.append((karte(f"Stelle {n}"+(f"  Variante {v}" if hat else ""),"Weiß = korrigiert, grau = Satz davor oder danach",W),len(x)/sr));audio.append(x);liste.append(f"{int(T//60)}:{int(T%60):02d}  {n}{v if hat else ''}  "+" ".join(x[0] for x in W if x[3]));T+=len(x)/sr
sf.write("build/hp/a.wav",np.concatenate(audio),sr);open("build/hp/l.txt","w").write("".join(f"file '{os.path.abspath(p)}'\nduration {d:.3f}\n" for p,d in bild)+f"file '{os.path.abspath(bild[-1][0])}'\n")
subprocess.run("ffmpeg -y -loglevel error -f concat -safe 0 -i build/hp/l.txt -i build/hp/a.wav -vf fps=10,format=yuv420p -c:v libx264 -crf 26 -af loudnorm=I=-16:TP=-1.5 -ar 48000 -c:a aac -b:a 96k -shortest -movflags +faststart build/hoerprobe.mp4".split(),check=True)
print("\n".join(liste));print("Gesamt",round(T),"s")
