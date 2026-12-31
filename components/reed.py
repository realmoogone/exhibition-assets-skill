import math, random
from exkit import *
from exkit.forms import blade, blob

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

def build(m, p):
    g = random.Random(p.seed); c = "wood_light"
    for i in range(p.stems):
        x, y = g.uniform(-.5, .5)*p.length, g.uniform(-.5, .5)*p.width; h = p.height*g.uniform(.7, 1); a = g.uniform(0, 6.28); l = h*g.uniform(.04, .16); P = lambda t: (x+l*math.cos(a)*t*t, y+l*math.sin(a)*t*t, h*t); m.tube([P(0), P(.4), P(.8)], 4, c if p.type != "cattail" else "leaf", "stems/stem", 6, r2=2.4)
        if p.type == "cattail": m.rod(P(.78), P(.92), 13, "ceramic", "plumes/head", 10); m.rod(P(.92), P(1), 2.5, c, "plumes/tip", 6)
        elif p.type == "wheat":
            for k in range(6): q = P(.8+.028*k); s = 1 if k % 2 else -1; blob(m, q[0]+s*4*math.cos(a+1.57), q[1]+s*4*math.sin(a+1.57), q[2], 5, 5, 12, g, .05, "brass", "plumes/grain", 0)
        else: q = P(.76); e = P(1); m.tube([q, P(.84), P(.93), (e[0]+l*.4*math.cos(a), e[1]+l*.4*math.sin(a), e[2])], 26, "paper", "plumes/plume", 8, r2=5)
        for k in range(p.leaves): b = g.uniform(0, 6.28); blade(m, P(.15+.16*k), (math.cos(b)*.5, math.sin(b)*.5, 1), h*.36, 20, h*.12)
