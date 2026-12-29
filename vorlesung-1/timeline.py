"""Sprachdauer + Wortzeiten -> timeline.js und Untertitel je Satz."""
import json,os,re,wave,glob
S=json.load(open("script.json"));t=2.2;c={};prev=None;wd={}
for f in glob.glob("build/words[0-9].json"):wd.update(json.load(open(f)))
if wd:json.dump(wd,open("words.json","w"))
elif os.path.exists("words.json"):wd=json.load(open("words.json"))
HOLD={"a1":1.2,"a2":.8,"b5":.8,"c2":.6,"d5":1.2,"d6":1,"e1":5.2,"f3":1.5,"g3":.6,"g5":1.6,"g6":1.2,"h3":2,"i3":1.2,"j1":1,"j2":.9,"j3":1.2,"j4":2.4,"j5":.6,"j6":.8,"j7":2,"k1":3.2,"k2":1.5,"k3":1,"l1":.8,"l2":.8,"l3":1,"m1":.6,"m2":3.5}
def dur(s):
    f=f"build/v/{s['id']}.wav"
    if os.path.exists(f):
        w=wave.open(f);return w.getnframes()/w.getframerate()
    return len(s["t"])/14.5
sub=[]
for s in S:
    if prev: t+=.6 if prev[0]==s["id"][0] else 1.1
    d=dur(s);i=s["id"];T=s["t"].split();L=len(s["t"]);n=0;fr=wd.get(i)
    if not fr:
        fr=[]
        for w in T:fr.append(round(n/L,3));n+=len(w)+1
    c[i]={"start":round(t,3),"end":round(t+d,3),"w":[[re.sub(r"[^\wäöüÄÖÜß]","",w),f] for w,f in zip(T,fr)]}
    a=0
    for k,w in enumerate(T):
        if k==len(T)-1 or (w[-1] in ".?!:" and k-a>=3 and len(T)-k>3):
            sub.append((t+fr[a]*d,t+(fr[k+1]*d-.05 if k<len(T)-1 else d)," ".join(T[a:k+1])));a=k+1
    t+=d+HOLD.get(i,0);prev=i
D=round(t+5.5,2);open("timeline.js","w").write("const TIMELINE="+json.dumps({"cues":c,"duration":D},ensure_ascii=False)+";\n")
f=lambda x:"%02d:%02d:%02d,%03d"%(x//3600,x//60%60,x%60,x*1000%1000)
def wrap(s):
    if len(s)<=42:return s
    k=min((i for i,ch in enumerate(s) if ch==" "),key=lambda i:abs(i-len(s)/2));return s[:k]+"\n"+s[k+1:]
open("untertitel_de.srt","w").write("\n".join(f"{i+1}\n{f(a)} --> {f(b)}\n{wrap(x)}\n" for i,(a,b,x) in enumerate(sub)));print("Dauer",D)
