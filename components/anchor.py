import math
from exkit import *
from exkit.forms import settle

META = dict(
    zh="船锚", en="anchor", category="props", mount="floor",
    tags=["船锚", "航海", "海洋", "码头", "船", "海军", "anchor", "maritime"],
    locked="Stock turns across the arms as on a real anchor.",
    params=dict(
        height=L(1500, 200, 5000, "高", "height"),
        stand=B(True, "支座", "stand"),
        chain=N(0, 0, 12, "锚链节数", "chain links"),
        material=M("metal_black"),
    ),
    presets={"anchor": {}, "chain": dict(chain=6), "small": dict(height=400), "loose": dict(stand=False)},
)

def build(m, p):
    h = p.height; z = h*.05 if p.stand else 0; r = h*.028; m.rod((0, 0, z+h*.05), (0, 0, z+h*.9), r*.9, p.material, "shank", 16, r2=r*.75); A = [(h*.34*math.sin(a), 0, z+h*.4-h*.36*math.cos(a)) for a in (math.radians(-78+156*i/18) for i in range(19))]; m.tube(A, r, p.material, "arms/arm", 12)
    for s in (-1, 1): x, zz = h*.34*math.sin(math.radians(78)), z+h*.4-h*.36*math.cos(math.radians(78)); m.mesh([(s*a*1.0, b, c) for a, b, c in ((x-h*.13, -h*.05, zz-h*.03), (x-h*.13, h*.05, zz-h*.03), (x+h*.03, -h*.045, zz-h*.06), (x+h*.03, h*.045, zz-h*.06), (x+h*.02, 0, zz+h*.1), (x-h*.045, 0, zz-h*.085))], [(0, 4, 1), (0, 2, 4), (2, 3, 4), (3, 1, 4), (0, 1, 5), (1, 3, 5), (3, 2, 5), (2, 0, 5)], p.material, "arms/fluke")
    m.rod((0, -h*.32, z+h*.82), (0, h*.32, z+h*.82), r*.7, p.material, "stock", 14); [m.lathe([(1, -r*1.3), (r*1.2, -r*.5), (r*1.2, r*.5), (1, r*1.3)], 0, s*h*.32, p.material, "stock/ball", 14) for s in (-1, 1)]
    for q in m.parts[-2:]: q.verts = [(x, y, e+z+h*.82) for x, y, e in q.verts]; q.arcs = []
    R = h*.05; m.tube([(R*math.cos(a), 0, z+h*.93+R*math.sin(a)) for a in (2*math.pi*i/24 for i in range(24))], r*.45, p.material, "ring", 10, closed=True)
    if p.stand: m.box(0, 0, 0, h*.5, h*.26, z, "wood_dark", "stand/base"); m.box(0, 0, z, h*.12, h*.12, h*.03, "wood_dark", "stand/block")
    for i in range(p.chain): x = h*.12+h*.075*i; q = [(x+h*.055*math.cos(a), h*.03*math.sin(a)) for a in (2*math.pi*k/16 for k in range(16))]; m.tube([(a, -h*.2+(b if i % 2 == 0 else 0), (h*.041+(0 if i % 2 == 0 else b))) for a, b in q], h*.0095, p.material, "chain/link", 8, closed=True)
    if not p.stand and not p.chain: settle(m)
