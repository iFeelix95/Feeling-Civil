"""Drei Tonpiloten: Stimme je Variante entwerfen (VoiceDesign), Clips klonen (Base). HF_HUB_DISABLE_XET=1 python stimmen.py ref|clips"""
import json,os,sys,time,torch,numpy as np,soundfile as sf,librosa
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
V=json.load(open("varianten.json"));load=lambda n:Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-"+n,device_map="cpu",dtype=torch.float32)
def mess(f,n):
    x,sr=librosa.load(f,sr=16000);p,v,_=librosa.pyin(x,fmin=65,fmax=450,sr=sr);p=p[v];st=12*np.log2(p/np.median(p));return f"{len(x)/sr:.1f}s {n/(len(x)/sr):.1f} Zeichen/s, Tonhöhe {np.median(p):.0f} Hz, Melodie ±{st.std():.1f} Halbtöne"
if sys.argv[1]=="ref":
    m=load("VoiceDesign")
    for k,v in V.items():
        for s in(1,2,3):
            f=f"ref/{k}{s}.wav"
            if os.path.exists(f):continue
            torch.manual_seed(s);w,sr=m.generate_voice_design(text=v["ref"],language="German",instruct=v["stimme"]);sf.write(f,w[0],sr);print(k,s,mess(f,len(v["ref"])),flush=True)
else:
    m=load("Base")
    for k,v in V.items():
        p=m.create_voice_clone_prompt(ref_audio=f"ref/{v.get('stimme_von',k)}{v['wahl']}.wav",ref_text=v["ref"]);os.makedirs(k+"/voice",exist_ok=True)
        for i,t in v["text"].items():
            f=f"{k}/voice/{i}.wav"
            if os.path.exists(f):continue
            torch.manual_seed(11+v.get("seed",{}).get(i,0));w,sr=m.generate_voice_clone(text=v.get("say",{}).get(i,t),language="German",voice_clone_prompt=p);sf.write(f,w[0],sr);print(k,i,mess(f,len(t)),flush=True)
