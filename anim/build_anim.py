"""Run with the Kokoro venv python: /opt/kokoro/v/bin/python build_anim.py script_ep2 OUTDIR [stills t1,t2]"""
import importlib, json, os, re, subprocess, sys, wave
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
mod = importlib.import_module(sys.argv[1]); OUT = sys.argv[2]; os.makedirs(OUT + "/audio", exist_ok=True)
K = "/opt/kokoro/" if os.path.exists("/opt/kokoro/voices-v1.0.bin") else "/home/user/obietoostrong/kokoro/"
PAD = 0.3
def tts_all():
    from kokoro_onnx import Kokoro
    k = Kokoro(K + "kokoro-v1.0.int8.onnx", K + "voices-v1.0.bin"); files = []
    for si, sc in enumerate(mod.SCENES):
        for li, t in enumerate(sc["lines"]):
            f = f"{OUT}/audio/{si}_{li}.wav"
            if not os.path.exists(f):
                s, sr = k.create(re.sub(r"\*", "", t), voice="am_michael", speed=1.0, lang="en-us")
                sf.write(f, np.concatenate([s, np.zeros(int(sr * PAD), dtype=s.dtype)]), sr)
            files.append(f)
    return files
def parse(t):
    words, key = [], False
    for part in re.split(r"(\*)", t):
        if part == "*": key = not key; continue
        for w in part.split(): words.append(dict(w=w, k=key))
    return words
files = tts_all(); chunks, scenes, t0, i = [], [], 0.0, 0
for si, sc in enumerate(mod.SCENES):
    start = t0; lstarts = []
    for li, t in enumerate(sc["lines"]):
        lstarts.append(t0)
        info = sf.info(files[i]); d = info.duration; i += 1
        sp = d - PAD; words = parse(t); groups, cur = [], []
        for w in words:
            cur.append(w)
            if len(cur) >= 3 or len(" ".join(x["w"] for x in cur)) > 20 or w["w"][-1] in ",.?!": groups.append(cur); cur = []
        if cur: groups.append(cur)
        wt = [sum(len(x["w"]) + 1 for x in g) + (4 if g[-1]["w"][-1] in ",.?!" else 0) for g in groups]; tot = sum(wt); c0 = t0
        for g, w in zip(groups, wt):
            dur = sp * w / tot; chunks.append(dict(start=c0, end=c0 + dur, words=g)); c0 += dur
        t0 += d
    scenes.append(dict(id=sc["id"], start=start, end=t0, lines=lstarts, data=sc.get("data", {})))
tl = dict(total=t0, scenes=scenes, chunks=chunks, sources=getattr(mod, "SOURCES", {}))
json.dump(tl, open(OUT + "/timeline.json", "w"))
# merged audio
data = [sf.read(f) for f in files]; sr = data[0][1]; sf.write(OUT + "/audio.wav", np.concatenate([d[0] for d in data]), sr)
print("total seconds", round(t0, 1), "scenes", [(s["id"], round(s["start"], 1)) for s in scenes])
args = ["node", os.path.join(os.path.dirname(__file__), "render_anim.js"), OUT + "/timeline.json", OUT + "/ep.mp4", OUT + "/audio.wav"]
if len(sys.argv) > 3: args += ["--stills", sys.argv[3], "--dir", OUT]
subprocess.run(args, check=True)
