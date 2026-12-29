"""HF_HUB_DISABLE_XET=1 python make_voice.py. Klont die im Tonpiloten gewählte Stimme A für alle Zeilen. Qwen3-TTS, Apache-2.0."""
import json, os, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
V=json.load(open("pilot-ton/varianten.json"))["A"];R="pilot-ton/ref/A2.wav";RT=V["ref"]
def load(n): return Qwen3TTSModel.from_pretrained(n, device_map="cpu", dtype=torch.bfloat16 if os.environ.get("BF16") else torch.float32)
m=load("Qwen/Qwen3-TTS-12Hz-1.7B-Base")
p=m.create_voice_clone_prompt(ref_audio=R,ref_text=RT)
for s in json.load(open("script.json")):
    f=f"voice/{s['id']}.wav"
    if os.path.exists(f): continue
    t=time.time(); torch.manual_seed(11+s.get("seed",0))
    w,sr=m.generate_voice_clone(text=s.get("say",s["t"]),language="German",voice_clone_prompt=p)
    sf.write(f,w[0],sr); print(s["id"],round(len(w[0])/sr,2),"s audio in",round(time.time()-t),flush=True)
