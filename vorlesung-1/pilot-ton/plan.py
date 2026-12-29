"""python plan.py A tempo -> A/timeline.js, film.html (nur Ausschnitt a1-a3, j3, j4)"""
import json,re,sys,wave,os,glob
k,tp=sys.argv[1],float(sys.argv[2]);V=json.load(open("varianten.json"))[k];full=json.load(open("../script.json"));I=list(V["text"])
wd={};[wd.update(json.load(open(f))) for f in glob.glob(f"{k}/build/words[0-9].json")]
def W(i,t):
    T=t.split();L=len(t);n=0;o=[]
    for j,w in enumerate(T):
        o.append([re.sub(r"[^\wäöüÄÖÜß]","",w),wd[i][j] if i in wd else n/L]);n+=len(w)+1
    return o
GAP={"a1":1.0,"a2":.45,"a3":2.3,"j3":.55,"j4":3.2};t=.9;c={}
for i in I:
    w=wave.open(f"{k}/voice/{i}.wav");d=w.getnframes()/w.getframerate()/tp
    c[i]={"start":round(t,3),"end":round(t+d,3),"w":W(i,V["text"][i])};t+=d+GAP[i]
D=round(t,2);z=c["a3"]["end"]+1.7
for s in full:
    if s["id"] not in c:
        x=z if s["id"][0]in"bcdefghij" and s["id"] not in("j5","j6","j7") else 9999
        c[s["id"]]={"start":x,"end":x+.01,"w":W("",s["t"])}
# in der Rechenszene ist der erste Schritt schon da
open(f"{k}/timeline.js","w").write("const TIMELINE="+json.dumps({"cues":c,"duration":D},ensure_ascii=False)+";\n")
json.dump([{"id":i,"t":V["text"][i]} for i in I],open(f"{k}/script.json","w"),ensure_ascii=False)
h=open("../film.html").read().replace("<!doctype html>","<!doctype html><base href=\"../../\">").replace('src="timeline.js"',f'src="pilot-ton/{k}/timeline.js"');open(f"{k}/film.html","w").write(h);print(k,"Dauer",D)
