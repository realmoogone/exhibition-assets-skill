import math
from exkit import *

META = dict(
    zh="点心架与餐罩", en="tiered stand and cloche", category="props", mount="surface",
    tags=["点心架", "下午茶", "甜品台", "餐罩", "茶歇", "摆盘", "cake stand", "cloche"],
    locked="Plates step in evenly; food is simple rounded pieces.",
    params=dict(
        type=E("tiers", ["tiers", "cloche", "board"], "类型", "type"),
        diameter=L(280, 120, 800, "底盘直径", "base diameter"),
        tiers=N(3, 1, 5, "层数", "tiers"),
        food=B(True, "食物", "food"),
        material=M("white"),
    ),
    presets={"afternoon-tea": {}, "cloche": dict(type="cloche"), "cheese-board": dict(type="board", material="wood", diameter=400), "empty": dict(food=False, tiers=2)},
)

def build(m, p):
    d = p.diameter; r = d/2
    def bun(q, x, y, z, s, c): q.lathe([(s*.7, 0), (s, s*.45), (s*.75, s*.95), (s*.1, s*1.15)], x, y, c, "food/piece", 12); t = q.parts[-1]; t.verts = [(a, b, e+z) for a, b, e in t.verts]; t.arcs = []
    def plate(z, k, x=0): m.lathe([(k*.45, z), (k*.92, z+k*.06), (k, z+k*.1), (k*.95, z+k*.11), (k*.4, z+k*.045)], x, 0, p.material, "plates/plate", 32); return z+k*.09
    if p.type == "tiers":
        h = d*.52; m.cyl(0, 0, 0, r*.045, h*(p.tiers-1)+d*.22, "brass", "post"); m.tube([(r*.16*math.sin(a), 0, h*(p.tiers-1)+d*.22+r*.15-r*.16*math.cos(a)) for a in (2*math.pi*j/18 for j in range(18))], r*.025, "brass", "ring", 8, closed=True)
        for i in range(p.tiers):
            k = r*(1-.2*i); z = plate(h*i, k); n = max(4, round(9-1.6*i))
            if p.food: [bun(m, k*.62*math.cos(e), k*.62*math.sin(e), z-k*.015, r*.17, ("wood", "wood_light", "brass")[j % 3 if i else 0]) for j, e in enumerate(2*math.pi*j/n for j in range(n))]
    elif p.type == "cloche":
        z = plate(0, r); m.lathe([(r*.8, z)]+[(r*.8*math.cos(a), z+r*.25+r*.72*math.sin(a)) for a in (math.pi/2*j/8 for j in range(8))]+[(.5, z+r*.97)], mat="glass", name="dome", n=32); m.lathe([(r*.05, z+r*.95), (r*.04, z+r*1.02), (r*.09, z+r*1.1), (r*.02, z+r*1.18)], mat="brass", name="knob", n=16)
        if p.food: m.cyl(0, 0, z-r*.02, r*.52, r*.38, "wood_light", "food/cake", n=28); [bun(m, r*.36*math.cos(e), r*.36*math.sin(e), z+r*.355, r*.07, "red") for e in (math.pi*j/4 for j in range(8))]
    else:
        m.prism([(x, y) for x, y in rrect(d, d*.6, d*.12, 5)], 0, d*.05, p.material, "board", "xy", [circle(d*.022, 14, d*.43, 0)]); z = d*.05
        if p.food: m.prism([(-d*.36, -d*.14), (-d*.05, -d*.02), (-d*.36, d*.12)], z, z+d*.13, "brass", "food/cheese"); [bun(m, d*(.06+.1*j), d*(.1 if j % 2 else -.02), z, d*.055, "wood") for j in range(3)]; [m.lathe([(d*.02, 0), (d*.03, d*.025), (d*.004, d*.052)], d*(.02+.05*j), -d*.17, "leaf", "food/grape", 8) or m.parts[-1].__setattr__("verts", [(a, b, e+z) for a, b, e in m.parts[-1].verts]) for j in range(7)]
