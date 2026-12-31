import math, random
from exkit import *
from exkit.forms import blade

META = dict(
    zh="芦苇", en="reeds", category="plant", mount="floor",
    tags=["芦苇", "芦苇荡", "蒲苇", "小麦", "麦子", "干花", "湿地", "reed", "pampas", "wheat"],
    locked="Stems lean by seed; plume shape by type.",
    params=dict(
        height=L(1600, 300, 3500, "高", "height"),
        stems=N(24, 1, 120, "株数", "stems"),
        length=L(900, 50, 6000, "长", "length"),
        width=L(400, 50, 2000, "宽", "width"),
        type=E("reed", ["reed", "wheat", "cattail"], "穗形", "type"),
        leaves=N(3, 0, 6, "每株叶片", "leaves per stem"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
    ),
    presets={"reeds": {}, "wheat": dict(type="wheat", height=900, stems=40), "cattail": dict(type="cattail"), "strip": dict(length=3000, stems=60, leaves=2)},
)

def stem(p, g, k):
    """One plant at the origin. Four of these are turned and repeated."""
    m = Model(); c = "wood_light"; h = p.height*(.72, .82, .91, 1)[k]; l = h*(.05, .09, .12, .15)[k]; P = lambda t: (l*t*t, 0, h*t); m.tube([P(0), P(.4), P(.8)], 4, c if p.type != "cattail" else "leaf", "stems/stem", 5, r2=2.4)
    if p.type == "cattail": m.rod(P(.78), P(.92), 13, "ceramic", "plumes/head", 8); m.rod(P(.92), P(1), 2.5, c, "plumes/tip", 4)
    elif p.type == "wheat": m.tube([P(.78), P(.8), P(.86), P(.93), P(1)], 9, "brass", "plumes/ear", 6, r2=3); [m.rod(P(.8+.05*i), (P(.8+.05*i)[0]+l*.2, s*h*.03, h*(.92+.05*i)), 1.2, "brass", "plumes/awn", 3) for i in range(3) for s in (-1, 1)]
    else: m.tube([P(.76), P(.8), P(.85)], 7, "paper", "plumes/plume", 7, r2=p.height*.017); m.tube([P(.85), P(.9), P(.95), (P(1)[0]+l*.06, 0, p.height*(.72, .82, .91, 1)[k])], p.height*.017, "paper", "plumes/plume-tip", 7, r2=3)
    for i in range(p.leaves): b = 2.4*i+g.uniform(-.5, .5); blade(m, P(.15+.16*i), (math.cos(b)*.5, math.sin(b)*.5, 1), p.height*.32, 20, p.height*.1)
    return m

def build(m, p):
    g = random.Random(p.seed); Q = [stem(p, g, (3, 1, 2, 0)[k]) for k in range(min(4, p.stems))]
    for i in range(p.stems): m.place(Q[i % len(Q)], g.uniform(-.5, .5)*p.length, g.uniform(-.5, .5)*p.width, 0, g.uniform(0, 360))
