"""Run with the kokoro venv python. Writes one wav per script line + durations.json."""
import json, os, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
from scenes import SCENES
OUT="/home/user/obietoostrong/ep1/audio"; os.makedirs(OUT,exist_ok=True)
K="/opt/kokoro/" if os.path.exists("/opt/kokoro/voices-v1.0.bin") else "/home/user/obietoostrong/kokoro/"
k=Kokoro(K+"kokoro-v1.0.int8.onnx",K+"voices-v1.0.bin")
dur={}
for name,sc in SCENES.items():
    for i,t in enumerate(sc["lines"]):
        s,sr=k.create(t,voice="am_michael",speed=1.0,lang="en-us")
        pad=np.zeros(int(sr*0.35),dtype=s.dtype)
        a=np.concatenate([s,pad]); f=f"{OUT}/{name}_{i}.wav"; sf.write(f,a,sr)
        dur[f"{name}_{i}"]=len(a)/sr
        print(name,i,round(len(a)/sr,1),flush=True)
json.dump(dur,open(OUT+"/durations.json","w"))
print("total",round(sum(dur.values()),1))
