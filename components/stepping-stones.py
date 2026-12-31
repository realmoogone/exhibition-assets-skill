import math, random
from exkit import *

META = dict(
    zh="汀步", en="stepping stones", category="outdoor", mount="floor",
    tags=["汀步", "石板路", "庭院", "枯山水", "鹅卵石", "小径", "stepping stones", "path"],
    locked="Stones follow a gentle curve.",
    params=dict(
        stones=N(7, 2, 30, "石数", "stones"),
        size=L(420, 150, 1200, "石径", "stone size"),
        gap=L(160, 20, 600, "间距", "gap"),
        curve=L(300, 0, 2000, "弯曲", "curve"),
        thickness=L(60, 20, 300, "厚", "thickness"),
        shape=E("natural", ["natural", "round", "slab"], "石形", "shape"),
        gravel=B(False, "碎石底", "gravel bed"),
        material=M("stone"),
    ),
    presets={"natural": {}, "slabs": dict(shape="slab", size=600), "gravel": dict(gravel=True), "straight": dict(curve=0, shape="round")},
)

def build(m, p):
    g = random.Random(2); s = p.size; d = s+p.gap; n = p.stones; z = 25 if p.gravel else 0
    for i in range(n):
        x = (i-(n-1)/2)*d; y = p.curve*math.sin(math.pi*2*i/max(1, n-1)); k = 13
        P = [(x+a, y+b) for a, b in (circle(s/2, 28) if p.shape == "round" else rrect(s, s*.62, 8, 2) if p.shape == "slab" else [(s/2*r*math.cos(2*math.pi*j/k), s/2*.86*r*math.sin(2*math.pi*j/k)) for j, r in enumerate(g.uniform(.82, 1) for _ in range(k))])]
        if p.shape == "slab": P = [(x+b*1.0, y+a) for a, b in rrect(s, s*.62, 8, 2)][::-1]
        c = (x, y); m.loft([[(a, b, 0 if not z else 5) for a, b in P], [(a, b, z+p.thickness*.8) for a, b in P], [(c[0]+(a-c[0])*.95, c[1]+(b-c[1])*.95, z+p.thickness) for a, b in P]], p.material, "stones/stone")
    if p.gravel: m.box(0, 0, 0, n*d+300, 2*p.curve+s+500, z, "grey", "gravel")
