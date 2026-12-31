import math
from exkit import *

META = dict(
    zh="亭子", en="garden pavilion", category="heritage", mount="floor",
    tags=["亭子", "凉亭", "古建", "园林", "攒尖顶", "连廊", "pavilion", "gazebo"],
    locked="Regular plan; roof planes meet at the finial.",
    params=dict(
        sides=N(6, 4, 8, "边数", "sides"),
        span=L(3600, 1800, 9000, "柱网直径", "column circle diameter"),
        height=L(3000, 2200, 5000, "檐口高", "eaves height"),
        rise=L(1500, 500, 4000, "屋顶高", "roof height"),
        seats=B(True, "美人靠", "bench seats"),
        base=L(300, 0, 900, "台基高", "base height"),
        tiers=N(1, 1, 2, "重檐数", "roof tiers"),
        material=M("red"),
    ),
    presets={"hexagonal": {}, "square": dict(sides=4), "octagonal": dict(sides=8, span=4800), "double": dict(tiers=2, sides=8, span=5000, height=3600), "plain": dict(material="wood_dark", base=150)},
)

def build(m, p):
    n = p.sides; R = p.span/2; z = p.base; H = p.height; o = math.pi/n-math.pi/2
    q = lambda r, h, e=0: [(r*math.cos(o+2*math.pi*i/n), r*math.sin(o+2*math.pi*i/n), h) for i in range(n)]
    if z: m.loft([q(R+500, 0), q(R+500, z)], "stone", "base")
    P = q(R, 0)
    for i, (x, y, _) in enumerate(P):
        m.cyl(x, y, z, 150, 80, "stone", "columns/plinth"); m.cyl(x, y, z+80, 100, H-80, p.material, "columns/column"); a, b = P[i], P[(i+1) % n]; l = math.dist(a, b); f = 110/l
        e = lambda t, h: (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, h)
        m.bar(e(f, z+H-150), e(1-f, z+H-150), 90, 260, p.material, "beams/beam"); m.bar(e(f, z+H-520), e(1-f, z+H-520), 40, 60, "wood", "beams/frieze")
        for k in range(1, max(3, round(l/260))): t = f+(1-2*f)*k/max(3, round(l/260)); m.bar(e(t, z+H-490), e(t, z+H-280), 30, 30, "wood", "beams/spindle")
        if p.seats and i != (n-1 if n % 2 == 0 else 0): m.bar(e(f, z+420), e(1-f, z+420), 340, 50, "wood", "seats/seat"); m.bar(e(f, z+200), e(1-f, z+200), 60, 380, p.material, "seats/apron")
    h = z+H
    for t in range(p.tiers):
        k = 1 if t == p.tiers-1 else .45; s = 1 if t == 0 else .62; r = (R+750)*s; top = 60 if k == 1 else R*.62; K = [(1, 0), (.72, .2), (.45, .48), (.2, .8), (top/r, 1)] if k == 1 else [(1, 0), (.8, .35), (top/r, 1)]
        O = [(r*a, h+p.rise*k*b) for a, b in K]; m.loft([q(a, b) for a, b in O]+[q(max(20, a-60), b-70) for a, b in O[::-1]], "tile", "roof/slope", closed=True); m.parts[-1].crease = .9999
        for i in range(n): m.tube([(a*math.cos(o+2*math.pi*i/n), a*math.sin(o+2*math.pi*i/n), b+(150 if j == 0 else 25)) for j, (a, b) in enumerate(O)], 38, "tile", "roof/ridge", 8)
        h += p.rise*k
        if k < 1: m.loft([q(R*.6, h-60), q(R*.6, h+420)], p.material, "roof/drum"); h += 400
    m.lathe([(90, h-60), (110, h+40), (60, h+90), (130, h+220), (60, h+340), (1, h+480)], mat="brass", name="roof/finial")
