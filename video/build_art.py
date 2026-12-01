import json, os, sys
from art import scene_html, caption_html, thumb_html
from scenes import SCENES, LONG, SHORTS
OUT = "/home/user/obietoostrong/ep1"; os.makedirs(OUT + "/h", exist_ok=True)
man = []
def add(name, html, w, h, transparent=False):
    p = f"{OUT}/h/{name}.html"; open(p, "w").write(html)
    man.append(dict(html=p, png=f"{OUT}/{name}.png", w=w, h=h, transparent=transparent))
only = sys.argv[1:]  # optional filter
for k, sc in SCENES.items():
    add(f"scene_{k}", scene_html(sc, False), 1920, 1080)
    add(f"vscene_{k}", scene_html(sc, True), 1080, 1920)
add("thumb", thumb_html(), 1280, 720)
json.dump(man, open(OUT + "/manifest_art.json", "w"))
