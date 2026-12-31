import math
from exkit import *

META = dict(
    zh="斗拱", en="bracket set", category="heritage", mount="surface",
    tags=["斗拱", "古建", "门斗", "牌坊", "铺作", "dougong", "bracket"],
    locked="Block and arm sizes follow the module. A teaching form, not a survey of a real building.",
    params=dict(
        module=L(60, 20, 200, "斗口", "module"),
        tiers=N(3, 1, 7, "层数", "tiers"),
        arms=E("cross", ["cross", "front", "corner"], "出拱方向", "arm directions"),
        beam=B(True, "托枋", "top beam"),
        material=M("wood_dark"),
    ),
    presets={"three": {}, "single": dict(tiers=1), "five": dict(tiers=5), "corner": dict(arms="corner"), "wall": dict(arms="front", tiers=2), "painted": dict(material="red")},
)

def build(m, p):
    u = p.module; z = 0
    def block(x, y, z, s): m.loft([[(x+i*q, y+j*q, z+h) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for q, h in ((s*.36, 0), (s*.5, s*.3), (s*.5, s*.7))], p.material, "blocks/dou")
    block(0, 0, 0, 3*u); z = 2.1*u
    A = {"cross": (0, 90), "front": (0,), "corner": (0, 45, 90, 135)}[p.arms]
    for t in range(p.tiers):
        r = (3.1+1.9*t)*u; h = 1.25*u
        for k, a in enumerate(A):
            q = Model(); q.prism([(-r, h*.55), (-r*.93, h*.2), (-r*.8, 0), (r*.8, 0), (r*.93, h*.2), (r, h*.55), (r, h), (-r, h)], -u/2, u/2, p.material, "gong", "xz"); m.place(q, 0, 0, z+k*.001, a, "arms")
            for s in (-1, 1): c, d = math.cos(math.radians(a)), math.sin(math.radians(a)); block(s*(r-.8*u)*c, s*(r-.8*u)*d, z+h, 1.5*u)
        block(0, 0, z+h, 1.5*u); z += h+1.05*u
    if p.beam:
        r = (3.1+1.9*(p.tiers-1))*u+u; m.box(0, 0, z, 2*r, u, 1.6*u, p.material, "beam/front")
        if p.arms != "front": m.box(0, 0, z+1.6*u, u, 2*r, 1.6*u, p.material, "beam/side")
