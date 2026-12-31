import math, random
from exkit import *

META = dict(
    zh="石阵", en="stone circle", category="heritage", mount="floor",
    tags=["石头阵", "遗迹", "巨石阵", "史前", "仪式", "stone circle", "megalith"],
    locked="Stones are seeded, not copied from a site.",
    params=dict(
        diameter=L(6000, 2000, 20000, "直径", "diameter"),
        stones=N(12, 3, 40, "石柱数", "stones"),
        height=L(2400, 500, 6000, "石高", "stone height"),
        lintels=B(True, "横石", "lintels"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("stone"),
    ),
    presets={"circle": {}, "standing": dict(lintels=False, seed=5), "low": dict(height=900, lintels=False, diameter=4000)},
)

def build(m, p):
    r = random.Random(p.seed); R = p.diameter/2; n = p.stones; w = min(2*math.pi*R/n*.5, p.height*.42); H = p.height
    for i in range(n):
        a = 2*math.pi*(i+.5)/n; q = Model(); k = [r.uniform(.85, 1.08) for _ in range(8)]; h = H if p.lintels else H*r.uniform(.6, 1)
        q.loft([[(-w/2*k[0], -w*.3, 0), (w/2*k[1], -w*.3, 0), (w/2*k[2], w*.3, 0), (-w/2*k[3], w*.3, 0)], [(-w*.47*k[4], -w*.28, h*.5), (w*.47*k[5], -w*.27, h*.5), (w*.46*k[6], w*.28, h*.5), (-w*.46*k[7], w*.27, h*.5)], [(-w*.42, -w*.25, h), (w*.42, -w*.25, h), (w*.42, w*.25, h), (-w*.42, w*.25, h)]], p.material, "stone"); m.place(q, R*math.cos(a), R*math.sin(a), 0, math.degrees(a)+90, "stones")
    if p.lintels:
        t = w*.5
        for i in range(n):
            a, b = 2*math.pi*(i+.5)/n+.01, 2*math.pi*(i+1.5)/n-.01; m.loft([[((R+s)*math.cos(a+(b-a)*j/3), (R+s)*math.sin(a+(b-a)*j/3), H+v) for s, v in ((-w*.27, 0), (w*.27, 0), (w*.25, t), (-w*.25, t))] for j in range(4)], p.material, "lintels/lintel")
