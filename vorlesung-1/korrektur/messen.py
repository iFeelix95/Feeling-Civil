"""Misst alle Varianten: Verständlichkeit (Spracherkennung), Tonhöhe am Satzende gegen den Satz, Betonung. -> build/takes0.json, takes1.json. Aufruf mit 0 und 1"""
import sys,os,re,json,glob,difflib,numpy as np,librosa
sys.path.insert(0,"korrektur");from plan import P
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2);R={};T=int(sys.argv[1])
nz=lambda s:re.sub(r"[^a-zäöüß0-9]","",s.lower())
for i,S in list(P.items())[T::2]:
    for k,s in enumerate(S):
        for f in sorted(glob.glob(f"build/takes/{i}_{k}_?.wav")):
            j=os.path.basename(f)[:-4]
            if j in R or "t" not in s:continue
            x,_=librosa.load(f,sr=16000);y,_=librosa.effects.trim(x,top_db=35);g=list(m.transcribe(x,language="de",word_timestamps=True)[0]);tx="".join(q.text for q in g).strip()
            h,v,_=librosa.pyin(y,fmin=60,fmax=420,sr=16000,hop_length=160);n_=int(np.isfinite(h).sum())
            if n_<20:print(j,"stimmlos, aussortiert");continue
            st=12*np.log2(h/np.nanmedian(h));q=st[~np.isnan(st)];e=q[-22:]
            d={"ziel":s["ziel"],"s":round(len(y)/16000,2),"ende":round(float(np.median(e[-10:])),1),"verlauf":round(float(np.median(e[-8:])-np.median(e[:8])),1),"hz":int(np.nanmedian(h)),"mel":round(float(q.std()),1),"asr":round(difflib.SequenceMatcher(None,nz(s["t"]),nz(tx)).ratio(),2),"text":tx}
            if s["ziel"]=="frage_weiß":
                H,_,_=librosa.pyin(x,fmin=60,fmax=420,sr=16000,hop_length=160);rm=librosa.feature.rms(y=x,hop_length=160)[0]
                for w in [w for q in g for w in q.words]:
                    a,b=int(w.start*100),int(w.end*100)+1;z=H[a:b]
                    if np.isfinite(z).any():d[nz(w.word)]=[round(float(12*np.log2(np.nanpercentile(z,85)/np.nanmedian(H))),1),round(float(20*np.log10(rm[a:b].max())),1)]
            R[j]=d
json.dump(R,open(f"build/takes{T}.json","w"),ensure_ascii=False,indent=0)
for j,d in R.items():print(j,{a:b for a,b in d.items() if a!="text"},"|",d["text"])
