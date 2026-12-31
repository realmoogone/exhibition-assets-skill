import math
from exkit import *

META = dict(
    zh="文物托架", en="artefact mount", category="display", mount="surface",
    tags=["文物支架", "托架", "盘架", "书架", "瓷盘", "展具", "mount", "plate stand", "bracket"],
    locked="Arms hold the object at the set angle.",
    params=dict(
        type=E("plate", ["plate", "book", "post", "ring"], "支架类型", "type"),
        size=L(250, 40, 1200, "展品尺寸", "object size"),
        angle=N(70, 20, 85, "倾角（度）", "angle"),
        object=B(True, "示意展品", "placeholder object"),
        material=M("brass"),
    ),
    presets={"plate": {}, "book": dict(type="book", angle=35, size=300), "post": dict(type="post", size=180), "ring": dict(type="ring", size=220)},
)

def build(m, p):
    s = p.size; a = math.radians(p.angle); r = max(2, s*.012); c, k = math.cos(a), math.sin(a)
    if p.type == "plate":
        for x in (-s*.2, s*.2): m.tube([(x, -s*.2, s*.1), (x, -s*.16, r), (x, -s*.1, r), (x, -s*.1+s*.62*c, r+s*.62*k), (x, s*.36, r)], r, p.material, "stand/wire", 8)
        m.rod((-s*.2, s*.36, r), (s*.2, s*.36, r), r, p.material, "stand/bar", 8)
        if p.object: q = Model(); q.lathe([(s*.24, 0), (s*.3, s*.02), (s*.5, s*.08), (s*.49, s*.09), (s*.28, s*.035), (1, s*.03)], mat="white", name="plate", n=40); m.place(q, 0, -s*.1+s*.5*c-s*.0*k-r*2.2*k-s*.0, r*2+s*.5*k+r*2, 0, "object", p.angle)
    elif p.type == "book":
        d = s*.7; m.prism([(-d/2, 0), (d/2, 0), (d/2, d*k/max(.35, c)*.55 if c > .35 else d), (-d/2, s*.04)], -s*.45, s*.45, p.material if p.material == "glass" else "glass", "stand/wedge", "yz"); zt = d*k/max(.35, c)*.55 if c > .35 else d; u = math.atan2(zt-s*.04, d); m.box(0, -d/2-s*.01, 0, s*.9, s*.02, s*.1, "glass", "stand/lip")
        if p.object: [m.loft([[(x, -d/2+s*.02+t*math.cos(u)-e*math.sin(u), s*.05+t*math.sin(u)+e*math.cos(u)+s*.0) for t, e in ((0, 0), (d*.95, 0), (d*.95, q), (0, q))] for x, q in ((i*s*.01, s*.05), (i*s*.15, s*.075), (i*s*.48, s*.03))], "paper", "object/pages") for i in (-1, 1)]
    elif p.type == "post": m.box(0, 0, 0, s*.6, s*.6, s*.06, "dark", "stand/base"); m.rod((0, 0, s*.06), (0, 0, s*.7), r*1.4, p.material, "stand/post"); [m.tube([(0, 0, s*.7), (i*s*.12, -s*.03, s*.78), (i*s*.2, -s*.1, s*.86)], r, p.material, "stand/arm", 8) for i in (-1, 1)]; p.object and m.lathe([(s*.05, s*.72), (s*.2, s*.95), (s*.22, s*1.15), (s*.1, s*1.35), (s*.13, s*1.42)], 0, 0, "ceramic", "object/vessel", 28)
    else: m.tube([(s*.3*math.cos(e), s*.3*math.sin(e), s*.32) for e in (2*math.pi*i/28 for i in range(28))], r*1.2, p.material, "stand/ring", 8, closed=True); [m.tube([(s*.3*math.cos(e), s*.3*math.sin(e), s*.32), (s*.27*math.cos(e), s*.27*math.sin(e), s*.15), (s*.36*math.cos(e), s*.36*math.sin(e), 0)], r*1.2, p.material, "stand/leg", 8) for e in (2*math.pi*i/3+.5 for i in range(3))]; p.object and m.lathe([(s*.03, s*.1), (s*.2, s*.18), (s*.31, s*.4), (s*.34, s*.62), (s*.2, s*.85), (s*.14, s*.95), (s*.17, s)], 0, 0, "ceramic", "object/vessel", 36)
