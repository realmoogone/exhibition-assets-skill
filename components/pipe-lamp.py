import math
from exkit import *
from exkit.forms import curve

META = dict(
    zh="水管灯", en="pipe wall lamp", category="lighting", mount="wall",
    tags=["水管灯", "工业风", "壁灯", "复古", "loft", "蒸汽朋克", "pipe lamp"],
    locked="Fittings scale with the pipe; bulb points up or down.",
    params=dict(
        width=L(700, 200, 2500, "宽", "width"),
        height=L(500, 150, 1500, "高", "height"),
        diameter=L(34, 15, 80, "管径", "pipe diameter"),
        bulbs=N(2, 1, 5, "灯泡数", "bulbs"),
        wheel=B(True, "阀门手轮", "valve wheel"),
        material=M("metal_black"),
    ),
    presets={"two-bulb": {}, "single": dict(bulbs=1, width=300, height=350), "long": dict(bulbs=4, width=1800, height=400, material="brass")},
)

def build(m, p):
    W, H, r = p.width/2, p.height, p.diameter/2; y = -r*5; f = lambda a, b, k=1.35, name="fittings/collar": m.rod(a, b, r*k, p.material, name, 16)
    if H < r*20: raise ValueError("height too small for this pipe diameter")
    z = H*.38; X = spread(p.bulbs, -W+r*2, W-r*2) if p.bulbs > 1 else [W-r*2]; m.tube([(0, 0, z), (0, y+r*2, z), (0, y+r*.6, z)], r*.9, p.material, "pipe/feed", 16); m.rod((0, -r*.7, z), (0, 0, z), r*3, p.material, "fittings/flange", 24); m.rod((min(X[0], 0)-r*0, y, z), (X[-1], y, z), r, p.material, "pipe/run", 16); f((-r*2, y, z), (r*2, y, z), 1.4, "fittings/tee")
    for i, x in enumerate(X):
        f((x-r*1.4, y, z), (x+r*1.4, y, z), 1.38, "fittings/elbow"); m.cyl(x, y, z+r*.6, r, r*4, p.material, "pipe/riser"); m.lathe([(r*1.35, 0), (r*1.35, r*2.4), (r*1.1, r*2.8)], x, y, "brass", "sockets/socket"); t = m.parts[-1]; t.verts = [(a, b, c+z+r*4.2) for a, b, c in t.verts]; t.arcs = []; h = H-(z+r*6.8); b = min(h*.36, r*3.6); zb = z+r*6.9; O = [(r*.8, zb)]+curve([(r*.9, zb+r*.3), (b*.62, zb+(H-zb)*.30), (b*.98, zb+(H-zb)*.58), (b*.90, zb+(H-zb)*.80), (b*.52, zb+(H-zb)*.95), (.6, H)], 4); m.lathe(O+[(max(.4, a-1.2), e-(1.2 if a < 2 else 0)) for a, e in O[::-1]], x, y, "glass", "bulbs/glass", 24); m.lathe([(r*.35, zb), (r*.2, zb+(H-zb)*.28), (.5, zb+(H-zb)*.3)], x, y, "glass", "bulbs/stem", 10); m.tube([(x+b*.42*math.cos(math.pi*j/6), y+b*.42*math.sin(math.pi*j/6)*(1 if j % 2 else .5), zb+(H-zb)*(.32 if j % 2 else .72)) for j in range(7)], max(.8, r*.07), "#ffb347", "bulbs/filament", 6)
    m.tube([(-r*0, y, z), (0, y, z*.45), (0, y, r*2)], r, p.material, "pipe/drop", 16); m.lathe([(r*1.4, 0), (r*1.4, r*2)], 0, y, p.material, "fittings/cap")
    if p.wheel: q = Model(); R = r*3.4; q.tube([(R*math.cos(a), R*math.sin(a), 0) for a in (2*math.pi*j/20 for j in range(20))], r*.4, "red", "rim", 8, closed=True); [q.bar((0, 0, 0), (R*math.cos(a), R*math.sin(a), 0), r*.5, r*.35, "red", "spoke") for a in (2*math.pi*j/5 for j in range(5))]; q.cyl(0, 0, -r*3.5, r*.6, r*4, p.material, "stem"); m.place(q, 0, y-r*3.6, z*.55, 0, "valve", 90); f((0, y, z*.55-r*1.4), (0, y, z*.55+r*1.4), 1.6, "fittings/valve-body")
