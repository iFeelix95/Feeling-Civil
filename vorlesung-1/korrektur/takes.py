"""Vier Varianten je neuem Satz. HF_HUB_DISABLE_XET=1 python korrektur/takes.py (aus vorlesung-1)"""
import sys,os,json,time,torch,soundfile as sf
sys.path.insert(0,"korrektur");from plan import P
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4);V=json.load(open("pilot-ton/varianten.json"))["A"];m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map="cpu",dtype=torch.float32)
p=m.create_voice_clone_prompt(ref_audio="pilot-ton/ref/A2.wav",ref_text=V["ref"]);os.makedirs("build/takes",exist_ok=True)
for i,S in P.items():
    for k,s in enumerate(S):
        if "t" not in s or os.path.exists(f"build/takes/{i}_{k}_3.wav"):continue
        t=time.time();torch.manual_seed(21);w,sr=m.generate_voice_clone(text=[s["say"]]*4,language=["German"]*4,voice_clone_prompt=p*4 if isinstance(p,list) else p)
        for j,x in enumerate(w):sf.write(f"build/takes/{i}_{k}_{j}.wav",x,sr)
        print("satz",i,k,[round(len(x)/sr,1) for x in w],round(time.time()-t),"s",flush=True)
