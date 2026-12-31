import math
from exkit import *

META = dict(
    zh="灯笼", en="paper lantern", category="lighting", mount="ceiling",
    tags=["灯笼", "红灯笼", "宫灯", "中式吊灯", "节庆", "竹编灯", "藤编灯", "lantern"],
    locked="Ribs follow the profile.",
    params=dict(
        diameter=L(500, 100, 2500, "直径", "diameter"),
        height=L(420, 100, 3000, "灯身高", "body height"),
        shape=E("round", ["round", "cylinder", "palace", "drop"], "灯形", "shape"),
        ribs=N(16, 6, 36, "骨架数", "ribs"),
        drop_height=L(400, 0, 6000, "吊线长", "cord length"),
        tassel=B(True, "流苏", "tassel"),
        material=M("red"),
    ),
    presets={"round": {}, "cylinder": dict(shape="cylinder", diameter=320, height=700, material="paper", tassel=False), "palace": dict(shape="palace", ribs=6, height=600), "bamboo": dict(shape="drop", material="bamboo", tassel=False, diameter=700)},
)

def build(m, p):
    r, h = p.diameter/2, p.height; zt = -p.drop_height-h*.08; F = {"round": lambda t: .42+.58*math.sin(math.pi*t)**.7, "cylinder": lambda t: 1, "palace": lambda t: .72+.28*t, "drop": lambda t: .3+.7*math.sin(math.pi*(1-t)**.65*.96+.06)}[p.shape]; K = 10; P = [(r*F(i/K), zt-h+h*i/K) for i in range(K+1)]; n = 6 if p.shape == "palace" else 36
    m.lathe([(a*.985, z) for a, z in P], mat=p.material, name="body", n=n)
    for i in range(p.ribs): a = 2*math.pi*i/p.ribs; m.tube([(q*math.cos(a), q*math.sin(a), z) for q, z in P], max(1.5, r*.01), "brass" if p.material != "bamboo" else "wood", "ribs/rib", 5)
    for q, z, e in ((P[0][0]*.8, zt-h-h*.05, h*.05), (P[-1][0]*.8, zt, h*.08)): m.cyl(0, 0, z, q, e, "brass" if p.material != "bamboo" else "wood", "caps/cap", n=n)
    if p.drop_height: m.cyl(0, 0, -p.drop_height, 3, p.drop_height, "rope", "cord", n=8)
    if p.tassel: z = zt-h*1.05; m.cyl(0, 0, z-h*.1, 3, h*.1, "rope", "tassel/cord", n=8); m.lathe([(r*.09, z-h*.55), (r*.07, z-h*.16), (r*.03, z-h*.1)], mat="rope", name="tassel/strands", n=14)
