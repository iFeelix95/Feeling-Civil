"""Wortzeiten je Clip (faster-whisper), auf den Skripttext abgebildet -> words.json. Aufruf: python words.py i n (Teil i von n)"""
import json,sys,re,difflib,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
i,n=map(int,sys.argv[1:]);S=json.load(open("script.json"))[i::n];m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2);o={}
nz=lambda w:re.sub(r"[^a-zäöüß0-9]","",w.lower())
for s in S:
    x,sr=sf.read(f"voice/{s['id']}.wav");D=len(x)/sr;x16=librosa.resample(x.astype("float32"),orig_sr=sr,target_sr=16000)
    g=list(m.transcribe(x16,language="de",word_timestamps=True)[0]);W=[(nz(w.word),w.start/D) for q in g for w in q.words];T=s["t"].split();N=[nz(w) for w in T]
    p=[None]*len(T)
    for b in difflib.SequenceMatcher(None,N,[w for w,_ in W],autojunk=False).get_matching_blocks():
        for k in range(b.size):p[b.a+k]=W[b.b+k][1]
    L=np.cumsum([0]+[len(w)+1 for w in T])[:-1];ok=[k for k in range(len(T)) if p[k] is not None]
    f=np.interp(L,[-1]+[L[k] for k in ok]+[L[-1]+len(T[-1])],[0]+[p[k] for k in ok]+[1])
    o[s["id"]]=[round(float(v),3) for v in f];r=len(ok)/len(T)
    print(s["id"],round(D,1),"s",round(len(s["t"])/D,1),"cps",f"{r:.0%}","" if r>.93 else "| "+" ".join(q.text.strip() for q in g),flush=True)
json.dump(o,open(f"build/words{i}.json","w"))
