"""Baut aus den Sprachdateien den Zeitplan (timeline.js) und Untertitel (.srt)."""
import json,os,sys,wave
S=json.load(open("script.json"));t=1.0;c={};prev=None
def dur(s):
    f=f"build/v/{s['id']}.wav"
    if os.path.exists(f):
        w=wave.open(f);return w.getnframes()/w.getframerate()
    print("fehlt, geschätzt:",s["id"],file=sys.stderr);return len(s["t"])/14.5
for s in S:
    if prev: t+= .55 if prev[1]==s["id"][1] else (3.6 if s["id"]=="sAa" else 1.15)
    d=dur(s);c[s["id"]]={"start":round(t,3),"end":round(t+d,3)};t+=d;prev=s["id"]
D=round(t+3.6,2);open("timeline.js","w").write("const TIMELINE="+json.dumps({"cues":c,"duration":D})+";\n")
f=lambda x:"%02d:%02d:%02d,%03d"%(x//3600,x//60%60,x%60,x*1000%1000)
open("untertitel_de.srt","w").write("\n".join(f"{i+1}\n{f(c[s['id']]['start'])} --> {f(c[s['id']]['end'])}\n{s['t']}\n" for i,s in enumerate(S)));print("Dauer",D)
