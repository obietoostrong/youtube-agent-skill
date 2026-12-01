"""Procedural X-ray style figure + scene/caption HTML. Rendered to PNG by render.js (Playwright)."""
import math, html as H

BONE = "#bfe8ff"
ACC = "#3aa8ff"
WARN = "#ff4b3e"

LEN = dict(torso=200, neck=30, head=36, ua=110, fa=100, th=160, sh=160, foot=55)


def vec(a, l):
    r = math.radians(a)
    return (l * math.cos(r), l * math.sin(r))


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


# angles: screen degrees, 0 = right, 90 = down, -90 = up. Figure faces right.
POSES = {
    "stand": dict(torso=-90, head=-85, ua=(88, 94), fa=(92, 96), th=(90, 90), sh=(90, 90)),
    "toe_touch": dict(torso=35, head=60, ua=(96, 100), fa=(96, 100), th=(90, 90), sh=(90, 90)),
    "leg_swing": dict(torso=-92, head=-88, ua=(-20, 200), fa=(-20, 200), th=(48, 90), sh=(48, 90)),
    "squat": dict(torso=-62, head=-70, ua=(-5, 0), fa=(-5, 0), th=(8, 14), sh=(104, 100)),
    "jog": dict(torso=-84, head=-84, ua=(55, 125), fa=(-15, 205), th=(52, 118), sh=(105, 150)),
    "hip_circle": dict(torso=-90, head=-86, ua=(60, 120), fa=(120, 60), th=(36, 90), sh=(100, 90)),
}


def figure(pose, hl=(), w=700, h=760, uid="a"):
    P = POSES[pose]
    hip = (0.0, 0.0)
    sho = add(hip, vec(P["torso"], LEN["torso"]))
    neck = add(sho, vec(P["torso"], LEN["neck"]))
    headc = add(neck, vec(P["head"], LEN["head"]))
    pts = {"hip": hip, "sho": sho, "neck": neck, "headc": headc}
    for i, s in enumerate("LR"):
        elb = add(sho, vec(P["ua"][i], LEN["ua"]))
        wri = add(elb, vec(P["fa"][i], LEN["fa"]))
        kn = add(hip, vec(P["th"][i], LEN["th"]))
        an = add(kn, vec(P["sh"][i], LEN["sh"]))
        toe = add(an, vec(8, LEN["foot"]))
        pts.update({f"elb{s}": elb, f"wri{s}": wri, f"kn{s}": kn, f"an{s}": an, f"toe{s}": toe})
    xs = [p[0] for p in pts.values()]
    ys = [p[1] for p in pts.values()]
    ground = h - 70
    dx = w / 2 - (min(xs) + max(xs)) / 2
    dy = ground - max(ys)
    T = {k: (v[0] + dx, v[1] + dy) for k, v in pts.items()}

    def line(a, b, width=16, op=1.0, col=BONE):
        return (f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{col}" '
                f'stroke-width="{width}" stroke-linecap="round" opacity="{op}"/>')

    def limb(names, op, hlname=None):
        out = []
        for a, b in zip(names, names[1:]):
            out.append(line(T[a], T[b], 15, op * 0.75))
        for a, b in zip(names, names[1:]):
            out.append(line(T[a], T[b], 4, op, "#ffffff"))
        for n in names[1:-1]:
            out.append(f'<circle cx="{T[n][0]:.1f}" cy="{T[n][1]:.1f}" r="12" fill="#0b1f33" stroke="{BONE}" stroke-width="3" opacity="{op}"/>')
        return "".join(out)

    g = []
    # muscle highlights
    for name in hl:
        part, s = name.split("_")
        seg = {"thigh": ("hip", "kn"), "shin": ("kn", "an")}[part]
        a = T[seg[0]]
        b = T[seg[1] + s]
        g.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{WARN}" '
                 f'stroke-width="58" stroke-linecap="round" opacity="0.30" filter="url(#blur{uid})"/>')
    # far side
    g.append(limb(["sho", "elbL", "wriL"], 0.5))
    g.append(limb(["hip", "knL", "anL", "toeL"], 0.5))
    # spine + ribs + pelvis
    g.append(line(T["hip"], T["neck"], 12, 0.7))
    g.append(line(T["hip"], T["neck"], 3, 1, "#ffffff"))
    for i in range(1, 11):
        t = i / 11
        p = (T["hip"][0] + (T["neck"][0] - T["hip"][0]) * t, T["hip"][1] + (T["neck"][1] - T["hip"][1]) * t)
        g.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="7" fill="#0b1f33" stroke="{BONE}" stroke-width="2.5"/>')
    ta = P["torso"]
    for i in range(6):
        t = 0.50 + 0.085 * i
        p = (T["hip"][0] + (T["sho"][0] - T["hip"][0]) * t, T["hip"][1] + (T["sho"][1] - T["hip"][1]) * t)
        rx = 40 - abs(i - 2) * 4
        c = (p[0] + 16 * math.cos(math.radians(ta + 90)), p[1] + 16 * math.sin(math.radians(ta + 90)))
        g.append(f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="{rx}" ry="9" fill="none" '
                 f'stroke="{BONE}" stroke-width="3.5" opacity="0.8" transform="rotate({ta + 90:.1f} {c[0]:.1f} {c[1]:.1f})"/>')
    g.append(f'<ellipse cx="{T["hip"][0]:.1f}" cy="{T["hip"][1]:.1f}" rx="38" ry="26" fill="#0b1f33" stroke="{BONE}" '
             f'stroke-width="4" transform="rotate({ta + 90:.1f} {T["hip"][0]:.1f} {T["hip"][1]:.1f})"/>')
    # near side
    g.append(limb(["hip", "knR", "anR", "toeR"], 1.0))
    g.append(limb(["sho", "elbR", "wriR"], 1.0))
    # skull
    hc = T["headc"]
    g.append(f'<circle cx="{hc[0]:.1f}" cy="{hc[1]:.1f}" r="{LEN["head"]}" fill="#0b1f33" stroke="{BONE}" stroke-width="5"/>')
    g.append(f'<circle cx="{hc[0] + 12:.1f}" cy="{hc[1] - 4:.1f}" r="9" fill="{BONE}" opacity="0.9"/>')
    g.append(f'<ellipse cx="{hc[0] + 18:.1f}" cy="{hc[1] + 22:.1f}" rx="14" ry="8" fill="none" stroke="{BONE}" stroke-width="3.5"/>')
    # ground
    g.append(f'<line x1="40" y1="{ground + 14}" x2="{w - 40}" y2="{ground + 14}" stroke="{ACC}" stroke-width="3" opacity="0.7"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs><filter id="glow{uid}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6" result="b"/>'
            f'<feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            f'<filter id="blur{uid}" filterUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}"><feGaussianBlur stdDeviation="18"/></filter></defs>'
            f'<g filter="url(#glow{uid})">{"".join(g)}</g></svg>')


BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(W)dpx;height:%(H)dpx;overflow:hidden;font-family:'Inter','DejaVu Sans',sans-serif;color:#eaf6ff}
body{background:radial-gradient(ellipse at 70%% 40%%,#0f3a63 0%%,#071626 55%%,#030a14 100%%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(58,168,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(58,168,255,.07) 1px,transparent 1px);background-size:60px 60px}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 55%%,rgba(0,0,0,.55) 100%%)}
.kicker{font-weight:800;letter-spacing:.22em;color:#3aa8ff}
.head{font-weight:900;line-height:1.05;text-transform:uppercase}
.card{border:2px solid rgba(58,168,255,.55);background:rgba(8,28,48,.75);border-radius:18px}
.card .c1{font-weight:800;color:#bfe8ff}
.card .c2{color:#9fc4e0;margin-top:.45em}
.bul{list-style:none}
.bul li{padding-left:1.2em;position:relative;margin-bottom:.55em;font-weight:600}
.bul li:before{content:'';position:absolute;left:0;top:.5em;width:.5em;height:.5em;background:#3aa8ff;border-radius:50%%}
.note{color:#ffb4ad;font-weight:600}
.brand{position:absolute;font-weight:800;letter-spacing:.18em;color:rgba(191,232,255,.5)}
"""


def scene_html(sc, vertical=False, uid="a"):
    W, Hh = (1080, 1920) if vertical else (1920, 1080)
    css = BASE_CSS % dict(W=W, H=Hh)
    card = ""
    if sc.get("card"):
        c1, *rest = sc["card"]
        card = f'<div class="card" style="padding:{28 if not vertical else 30}px {34}px"><div class="c1" style="font-size:{34 if not vertical else 36}px">{H.escape(c1)}</div>' + "".join(
            f'<div class="c2" style="font-size:{28 if not vertical else 30}px">{H.escape(r)}</div>' for r in rest) + "</div>"
    bul = ""
    if sc.get("bullets"):
        bul = f'<ul class="bul" style="font-size:{40 if not vertical else 42}px">' + "".join(f"<li>{H.escape(b)}</li>" for b in sc["bullets"]) + "</ul>"
    note = f'<div class="note" style="font-size:{28 if not vertical else 30}px;margin-top:18px">{H.escape(sc["note"])}</div>' if sc.get("note") else ""
    if not vertical:
        fig = figure(sc["pose"], sc.get("hl", ()), 760, 820, uid)
        body = f"""
<div class="grid"></div>
<div style="position:absolute;left:110px;top:150px;width:900px">
  <div class="kicker" style="font-size:34px">{H.escape(sc['kicker'])}</div>
  <div class="head" style="font-size:84px;margin:22px 0 40px">{H.escape(sc['headline'])}</div>
  {card}{bul}{note}
</div>
<div style="position:absolute;right:70px;top:90px">{fig}</div>
<div class="brand" style="left:110px;top:60px;font-size:26px">STRONGER DAILY</div>
<div class="vig"></div>"""
    else:
        fig = figure(sc["pose"], sc.get("hl", ()), 760, 820, uid)
        has_extra = bool(card or bul)
        ftop = 820 if has_extra else 560
        fscale = 0.86 if has_extra else 1.12
        fleft = (1080 - 760 * fscale) / 2
        body = f"""
<div class="grid"></div>
<div class="brand" style="left:70px;top:70px;font-size:28px">STRONGER DAILY</div>
<div style="position:absolute;left:70px;right:70px;top:140px;text-align:left">
  <div class="kicker" style="font-size:38px">{H.escape(sc['kicker'])}</div>
  <div class="head" style="font-size:92px;margin-top:16px">{H.escape(sc['headline'])}</div>
</div>
<div style="position:absolute;left:70px;right:70px;top:470px">{card}{bul}{note}</div>
<div style="position:absolute;left:{fleft:.0f}px;top:{ftop}px;transform:scale({fscale});transform-origin:top left">{fig}</div>
<div class="vig"></div>"""
    return f"<!doctype html><meta charset=utf-8><style>{css}</style><body>{body}</body>"


def caption_html(text, vertical=False):
    W, Hh = (1080, 1920) if vertical else (1920, 1080)
    fs = 48 if not vertical else 50
    maxw = 1180 if not vertical else 940
    pos = "bottom:60px;left:110px" if not vertical else "bottom:90px;left:70px;width:940px"
    return (f"<!doctype html><meta charset=utf-8><style>html,body{{width:{W}px;height:{Hh}px;background:transparent;"
            f"font-family:'Inter','DejaVu Sans',sans-serif}}"
            f".c{{position:absolute;{pos};max-width:{maxw}px;text-align:center;"
            f"box-sizing:border-box;font-weight:800;font-size:{fs}px;line-height:1.25;color:#fff;background:rgba(3,10,20,.78);"
            f"padding:20px 34px;border-radius:18px;border:2px solid rgba(58,168,255,.4)}}</style>"
            f"<body><div class=c>{H.escape(text)}</div></body>")


def thumb_html():
    fig = figure("toe_touch", ["thigh_R", "thigh_L"], 760, 820, "t")
    return f"""<!doctype html><meta charset=utf-8><style>{BASE_CSS % dict(W=1280, H=720)}</style><body>
<div class="grid"></div>
<div style="position:absolute;left:60px;top:150px;width:700px">
<div class="head" style="font-size:150px;color:#fff;line-height:.95">STRETCH</div>
<div class="head" style="font-size:150px;color:{WARN};line-height:.95">MYTH?</div>
<div class="kicker" style="font-size:34px;margin-top:30px">WHAT THE RESEARCH SAYS</div></div>
<div style="position:absolute;right:-40px;top:20px;transform:scale(.82);transform-origin:top right">{fig}</div>
<div class="vig"></div></body>"""
