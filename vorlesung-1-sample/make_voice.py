"""HF_HUB_DISABLE_XET=1 python make_voice.py. Erzählerstimme: Stimme einmal entwerfen (VoiceDesign), dann für alle Zeilen klonen (Base). Qwen3-TTS, Apache-2.0."""
import json, os, gc, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
R="../pilot-resonanz/voice-ref/ref.wav"
RT="Hallo und herzlich willkommen! Schön, dass du da bist. Heute erzähle ich dir eine kleine Geschichte über Häuser, Brücken und die Kräfte, die sie bewegen."
def load(n): return Qwen3TTSModel.from_pretrained(n, device_map="cpu", dtype=torch.bfloat16 if os.environ.get("BF16") else torch.float32)
if not os.path.exists(R):
    m=load("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"); torch.manual_seed(7)
    w,sr=m.generate_voice_design(text=RT,language="German",instruct="Native German male narrator, about 40 years old, warm, calm, deep and friendly voice. Speaks clear accent-free standard High German like the narrator of a high-quality animated science documentary. Gentle smile, curious, relaxed but lively pace, studio recording.")
    sf.write(R,w[0],sr); del m; gc.collect()
m=load("Qwen/Qwen3-TTS-12Hz-1.7B-Base")
p=m.create_voice_clone_prompt(ref_audio=R,ref_text=RT)
for s in json.load(open("script.json")):
    f=f"voice/{s['id']}.wav"
    if os.path.exists(f): continue
    t=time.time(); torch.manual_seed(11+s.get("seed",0))
    w,sr=m.generate_voice_clone(text=s.get("say",s["t"]),language="German",voice_clone_prompt=p)
    sf.write(f,w[0],sr); print(s["id"],round(len(w[0])/sr,2),"s audio in",round(time.time()-t),flush=True)
