import json, os, subprocess, sys
from art import scene_html, caption_html, thumb_html
from scenes import SCENES, LONG, SHORTS
OUT="/home/user/obietoostrong/ep1"; os.makedirs(OUT+"/h",exist_ok=True); os.makedirs(OUT+"/clips",exist_ok=True)
dur=json.load(open(OUT+"/audio/durations.json"))
man=[]
def add(name,html,w,h,tr=False):
    p=f"{OUT}/h/{name}.html"; open(p,"w").write(html)
    man.append(dict(html=p,png=f"{OUT}/{name}.png",w=w,h=h,transparent=tr))
for k,sc in SCENES.items():
    add(f"scene_{k}",scene_html(sc,False),1920,1080); add(f"vscene_{k}",scene_html(sc,True),1080,1920)
    for i,t in enumerate(sc["lines"]):
        add(f"cap_{k}_{i}",caption_html(t,False),1920,1080,True); add(f"vcap_{k}_{i}",caption_html(t,True),1080,1920,True)
add("thumb",thumb_html(),1280,720)
json.dump(man,open(OUT+"/manifest.json","w"))
subprocess.run(["node","render.js",OUT+"/manifest.json"],check=True)

def run(cmd): subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

def scene_clip(out,scene,idxs,vertical,flip):
    W,H=(1080,1920) if vertical else (1920,1080)
    pre="v" if vertical else ""
    wavs=[f"{OUT}/audio/{scene}_{i}.wav" for i in idxs]
    ds=[dur[f"{scene}_{i}"] for i in idxs]; D=sum(ds)+0.15
    inputs=["-loop","1","-t",f"{D:.2f}","-i",f"{OUT}/{pre}scene_{scene}.png"]
    for i in idxs: inputs+=["-loop","1","-t",f"{D:.2f}","-i",f"{OUT}/{pre}cap_{scene}_{i}.png"]
    for w in wavs: inputs+=["-i",w]
    n=len(idxs)
    sw,sh=int(W*1.03)//2*2,int(H*1.03)//2*2
    px=f"(in_w-out_w)*{'(1-t/%.2f)'%D if flip else 't/%.2f'%D}"
    f=f"[0:v]scale={sw}:{sh},crop={W}:{H}:x='{px}':y='(in_h-out_h)/2',fps=30[b0];"
    t0=0.0
    for j in range(n):
        f+=f"[b{j}][{j+1}:v]overlay=enable='between(t,{t0:.2f},{t0+ds[j]:.2f})'[b{j+1}];"; t0+=ds[j]
    f+="".join(f"[{n+1+j}:a]" for j in range(n))+f"concat=n={n}:v=0:a=1,apad=pad_dur=0.2[aa]"
    run(["ffmpeg","-y",*inputs,"-filter_complex",f,"-map",f"[b{n}]","-map","[aa]","-t",f"{D:.2f}","-r","30",
         "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k",out])

def concat(clips,out):
    lst=out+".txt"; open(lst,"w").write("".join(f"file '{c}'\n" for c in clips))
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy","-movflags","+faststart",out])

clips=[]
for n,k in enumerate(LONG):
    c=f"{OUT}/clips/long_{k}.mp4"; scene_clip(c,k,list(range(len(SCENES[k]["lines"]))),False,n%2==1); clips.append(c); print("scene",k,flush=True)
concat(clips,OUT+"/episode1_stretching_myth.mp4")
for sname,parts in SHORTS.items():
    cs=[]
    for n,(k,idxs) in enumerate(parts):
        c=f"{OUT}/clips/{sname}_{n}.mp4"; scene_clip(c,k,idxs,True,n%2==1); cs.append(c)
    concat(cs,f"{OUT}/{sname}.mp4"); print("short",sname,flush=True)
run(["ffmpeg","-y","-i",OUT+"/thumb.png","-q:v","2",OUT+"/thumbnail.jpg"])
