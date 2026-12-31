import random
from exkit import *

META = dict(
    zh="绿篱", en="hedge", category="plant", mount="floor",
    tags=["绿篱", "灌木", "花坛", "草坪", "景观", "绿植墙", "hedge", "shrub"],
    locked="Faceted top; planter box is optional.",
    params=dict(
        length=L(2000, 300, 12000, "长", "length"),
        width=L(450, 150, 2000, "宽", "width"),
        height=L(900, 150, 3500, "高", "height"),
        box=L(0, 0, 800, "花箱高，0 为无", "planter box height, 0 for none"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("leaf"),
    ),
    presets={"hedge": {}, "planter": dict(box=400, height=800), "tall": dict(height=2200, width=600), "lawn-strip": dict(height=150, width=1500)},
)

def build(m, p):
    g = random.Random(p.seed); W, D, H, z = p.length, p.width, p.height, p.box
    if z >= H: raise ValueError("planter box must be lower than the overall height")
    if z: t = 30; m.prism([(-W/2, -D/2), (W/2, -D/2), (W/2, D/2), (-W/2, D/2)], 0, z, "wood", "box", "xy", [[(-W/2+t, -D/2+t), (W/2-t, -D/2+t), (W/2-t, D/2-t), (-W/2+t, D/2-t)]]); m.box(0, 0, 0, W-2*t, D-2*t, z*.85, "soil", "soil"); W -= 2*t+10; D -= 2*t+10; z *= .85
    n = max(2, min(40, round(W/180))); e = min(25, D*.06); R = []
    for i in range(n+1): x = -W/2+W*i/n; k = .9 if i in (0, n) else 1; R.append([(x, y*k+g.uniform(-e, e)*.5, h) for y, h in ((-D*.46, z), (-D*.5+e, z+(H-z)*.35), (-D*.5+e, z+(H-z)*.8), (-D*.3, H-g.uniform(0, e)), (0, H-g.uniform(0, e*.8)), (D*.3, H-g.uniform(0, e)), (D*.5-e, z+(H-z)*.8), (D*.5-e, z+(H-z)*.35), (D*.46, z))])
    m.loft(R, p.material, "hedge"); m.parts[-1].crease = .9999
