import math, random
from exkit import *
from exkit.forms import blade

META = dict(
    zh="竹子", en="bamboo", category="plant", mount="floor",
    tags=["竹子", "竹林", "中式", "庭院", "绿植", "禅意", "bamboo"],
    locked="Culms and leaves come from the seed.",
    params=dict(
        height=L(3500, 800, 9000, "高", "height"),
        culms=N(9, 1, 40, "竹竿数", "culms"),
        length=L(1500, 100, 8000, "种植长", "planting length"),
        width=L(500, 100, 3000, "种植宽", "planting width"),
        diameter=L(45, 10, 120, "竿径", "culm diameter"),
        leaves=N(10, 0, 24, "每竿叶簇", "leaf clusters per culm"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("leaf", "竿色", "culm colour"),
    ),
    presets={"screen": {}, "single": dict(culms=1, length=200, width=200), "grove": dict(culms=24, length=3000, width=1500, leaves=6), "dry": dict(leaves=0, material="bamboo")},
)

def build(m, p):
    g = random.Random(p.seed); r = p.diameter/2
    for i in range(p.culms):
        x = (((i+.5)/p.culms-.5)+g.uniform(-.3, .3)/p.culms)*p.length; y = g.uniform(-.5, .5)*p.width; h = p.height*g.uniform(.78, .97); b = g.uniform(-.05, .05)*h; c = g.uniform(-.03, .03)*h; P = lambda t: (x+b*t*t, y+c*t*t, h*t); n = max(4, round(h/330)); m.tube([P(k/6) for k in range(7)], r, p.material, "culms/culm", 10, r2=r*.45)
        for k in range(1, n): q = P(k/n); w = r*(1-.55*k/n); m.cyl(q[0], q[1], q[2], w*1.14, max(3, r*.22), p.material, "culms/node", n=10)
        for k in range(p.leaves):
            q = P(.42+.56*k/max(1, p.leaves)); a = g.uniform(0, 6.28); L_ = h*g.uniform(.05, .1); e = (q[0]+L_*math.cos(a), q[1]+L_*math.sin(a), q[2]+L_*.5); m.rod(q, e, 2.2, p.material, "leaves/twig", 5)
            for s in (-.7, 0, .7): blade(m, e, (math.cos(a+s), math.sin(a+s), -.35), h*.05+40, h*.004+8, 15)
