import math
from exkit import *

META = dict(
    zh="风车", en="windmill", category="props", mount="floor",
    tags=["风车", "磨坊", "荷兰", "乡村", "农具", "windmill"],
    locked="Four or more lattice sails.",
    params=dict(
        height=L(6000, 800, 15000, "塔高", "tower height"),
        base=L(3000, 400, 8000, "底径", "base diameter"),
        sail=L(3200, 300, 8000, "叶长", "sail length"),
        sails=N(4, 3, 8, "叶片数", "sails"),
        angle=N(20, 0, 90, "旋转角（度）", "rotation"),
        material=M("white"),
    ),
    presets={"tower": {}, "small": dict(height=1500, base=750, sail=800), "six": dict(sails=6)},
)

def build(m, p):
    H, R, S = p.height, p.base/2, p.sail; n = 8; q = lambda r, z: [(x, y, z) for x, y in circle(r, n, 0, 0, 22.5, 382.5)]; m.loft([q(R, 0), q(R, H*.05), q(R*.62, H*.8)], p.material, "tower"); m.loft([q(R*.75, H*.8), q(R*.7, H*.84), q(R*.1, H)], "wood_dark", "cap"); m.box(0, -R*.95, 0, R*.5, R*.25, H*.22, "wood_dark", "door"); [m.box(0, -R*(.98-.4*e), H*e, R*.24, R*.14, H*.06, "wood_dark", "window") for e in (.4, .6)]
    z = H*.84; y = -R*.7-H*.05; m.rod((0, -R*.4, z), (0, y-H*.02, z), H*.016, "wood_dark", "sails/shaft")
    if S > z-H*.02: raise ValueError("sails would hit the ground; raise the tower or shorten the sails")
    for i in range(p.sails):
        a = math.radians(p.angle)+2*math.pi*i/p.sails+math.pi/2; c, s = math.cos(a), math.sin(a); P = lambda t, v: (t*S*c-v*S*s, y, z+t*S*s+v*S*c); w = S*.012; B_ = lambda A, C, n: m.bar(A, C, w, w, "wood", n, (0, 1, 0)); B_(P(0, 0), P(1, 0), "sails/arm"); B_(P(.2, .2), P(1, .2), "sails/edge"); [B_(P(.2+.8*k/9, 0), P(.2+.8*k/9, .2), "sails/slat") for k in range(10)]
