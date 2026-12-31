import math
from exkit import *

META = dict(
    zh="自行车", en="bicycle", category="vehicle", mount="floor",
    tags=["自行车", "单车", "复古", "二八大杠", "街景", "bicycle", "bike"],
    locked="Wheel size and frame scale together; faces left.",
    params=dict(
        length=L(1750, 600, 3000, "全长", "overall length"),
        spokes=N(20, 8, 40, "辐条数", "spokes"),
        basket=B(False, "车筐", "basket"),
        rack=B(True, "后座", "rear rack"),
        material=M("metal_black"),
    ),
    presets={"classic": {}, "basket": dict(basket=True, material="#4f7f86"), "bare": dict(rack=False, spokes=12)},
)

def build(m, p):
    k = p.length/1750; r = 330*k; xa, xb = -540*k, 540*k; t = 14*k; P = lambda x, z, y=0: (x*k, y*k, z*k)
    for x in (xa, xb):
        m.tube([(x+(r-14*k)*math.cos(a), 0, r+(r-14*k)*math.sin(a)) for a in (2*math.pi*i/40 for i in range(40))], 14*k, "dark", "wheels/tyre", 8, closed=True); m.rod((x, -45*k, r), (x, 45*k, r), 16*k, "metal", "wheels/hub", 14)
        for i in range(p.spokes): a = 2*math.pi*i/p.spokes; s = 1 if i % 2 else -1; m.rod((x, s*25*k, r), (x+(r-26*k)*math.cos(a), 0, r+(r-26*k)*math.sin(a)), 1.4*k, "metal", "wheels/spoke", 5)
    bb, seat, head, h2 = P(20, 290), P(120, 760), P(-400, 800), P(-430, 680); T = lambda a, b, n="frame/tube", q=t: m.rod(a, b, q, p.material, n, 12); T(bb, seat); T(seat, head); T(bb, h2); T(P(-385, 850), P(-450, 620))
    for s in (-1, 1): T(P(20, 290, s*30), P(540, 330, s*50), "frame/stay", 8*k); T(P(110, 720, s*12), P(540, 330, s*50), "frame/stay", 7*k); T(P(-450, 620, s*20), P(-540, 330, s*50), "frame/fork", 10*k)
    m.rod(P(-385, 850), P(-365, 960), 11*k, "metal", "bars/stem"); m.tube([P(-230, 960, -290), P(-330, 985, -230), P(-365, 960, 0), P(-330, 985, 230), P(-230, 960, 290)], 11*k, "metal", "bars/bar", 10); m.rod(seat, P(140, 880), 12*k, "metal", "seat/post"); m.loft([[(140*k+x*k, y*k, z*k) for x, y in ((-150, -22), (-60, -34), (60, -85), (110, -80), (110, 80), (60, 85), (-60, 34), (-150, 22))] for z in (880, 925)], "leather", "seat/saddle")
    q = Model(); m.prism(circle(85*k, 28, 20*k, 290*k), -50*k, -44*k, "metal", "drive/ring", "xz", [circle(70*k, 28, 20*k, 290*k)]); m.rod(P(20, 290, -75), P(20, 290, 75), 12*k, "metal", "drive/axle"); m.bar(P(20, 290, -70), P(130, 180, -70), 12*k, 22*k, "metal", "drive/crank"); m.bar(P(20, 290, 70), P(-90, 400, 70), 12*k, 22*k, "metal", "drive/crank"); m.box(130*k, -115*k, 168*k, 90*k, 80*k, 22*k, "dark", "drive/pedal"); m.box(-90*k, 115*k, 388*k, 90*k, 80*k, 22*k, "dark", "drive/pedal"); [m.rod(P(20, 290+s*78, -47), P(540, 330+s*40, -47), 4*k, "metal", "drive/chain", 6) for s in (-1, 1)]
    if p.rack: m.box(480*k, 0, 720*k, 380*k, 140*k, 16*k, "metal", "rack/plate"); [m.rod(P(540, 330, s*50), P(560, 722, s*60), 5*k, "metal", "rack/strut", 8) for s in (-1, 1)]
    if p.basket: x = -560*k; m.loft([[(x+a*w*k, b*d*k, z*k) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for w, d, z in ((95, 135, 720), (120, 165, 940), (112, 157, 940), (88, 128, 730))], "bamboo", "basket")
