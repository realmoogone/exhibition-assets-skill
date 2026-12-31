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

def culm(p, g, k):
    """One culm at the origin. Three of these are turned and repeated."""
    q = Model(); r = p.diameter/2; h = p.height*(.8, .89, .97)[k]; b = .045*h; P = lambda t: (b*t*t, 0, h*t); n = max(4, round(h/330)); q.tube([P(i/5) for i in range(6)], r, p.material, "culms/culm", 10, r2=r*.45)
    for i in range(1, n): e = P(i/n); w = r*(1-.55*i/n); q.cyl(e[0], e[1], e[2], w*1.14, max(3, r*.22), p.material, "culms/node", n=8)
    for i in range(p.leaves):
        e = P(.42+.56*i/max(1, p.leaves)); a = 2.4*i+g.uniform(-.4, .4); l = h*(.055, .075, .095)[i % 3]; t = (e[0]+l*math.cos(a), e[1]+l*math.sin(a), e[2]+l*.5); q.rod(e, t, 2.2, p.material, "leaves/twig", 4)
        for s in (-.7, 0, .7): blade(q, t, (math.cos(a+s), math.sin(a+s), -.35), p.height*.045+40, p.height*.0036+8, 15)
    return q

def build(m, p):
    g = random.Random(p.seed); Q = [culm(p, g, k) for k in range(min(3, p.culms))]
    for i in range(p.culms): m.place(Q[i % len(Q)], (((i+.5)/p.culms-.5)+g.uniform(-.3, .3)/p.culms)*p.length, g.uniform(-.5, .5)*p.width, 0, g.uniform(0, 360))
