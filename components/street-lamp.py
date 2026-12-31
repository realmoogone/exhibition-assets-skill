import math
from exkit import *

META = dict(
    zh="路灯", en="street lamp", category="lighting", mount="floor",
    tags=["路灯", "街灯", "庭院灯", "户外灯", "广场", "老街", "street lamp", "lantern"],
    locked="Arm count and lantern style are independent.",
    params=dict(
        height=L(3600, 800, 9000, "高", "height"),
        arms=N(2, 1, 4, "灯臂数", "arms"),
        style=E("lantern", ["lantern", "globe", "modern"], "样式", "style"),
        material=M("metal_black"),
    ),
    presets={"lantern": {}, "single": dict(arms=1), "globe": dict(style="globe", arms=3), "modern": dict(style="modern", arms=1, height=5000)},
)

def build(m, p):
    H = p.height; k = min(1.3, H/3600); m.lathe([(170*k, 0), (170*k, 60*k), (110*k, 120*k), (90*k, 420*k), (55*k, 480*k), (38*k, H*.86)], mat=p.material, name="post", n=24)
    def lamp(x, y, z):
        if p.style == "lantern": q = lambda r, e: [(x+a, y+b, e) for a, b in circle(r*k, 6)]; m.loft([q(60, z), q(110, z+250*k)], "light", "lamps/glass"); m.loft([q(70, z-25*k), q(70, z)], p.material, "lamps/base"); m.loft([q(145, z+250*k), q(140, z+270*k), q(30, z+350*k), q(8, z+400*k)], p.material, "lamps/cap")
        else: m.lathe([(40*k, z), (125*k, z+60*k), (150*k, z+150*k), (125*k, z+240*k), (50*k, z+295*k), (1, z+300*k)], x, y, "light", "lamps/globe", 28); m.cyl(x, y, z-30*k, 50*k, 30*k, p.material, "lamps/base")
    if p.style == "modern":
        m.cyl(0, 0, H*.86, 38*k, H*.14, p.material, "arms/top")
        for i in range(p.arms): q = Model(); q.box(0, -500*k, H-40*k, 90*k, 1000*k, 40*k, p.material, "arm"); q.box(0, -760*k, H-48*k, 70*k, 420*k, 8*k, "light", "light"); m.place(q, 0, 0, 0, 360*i/p.arms, "arms")
    elif p.arms == 1: m.cyl(0, 0, H*.86, 38*k, H*.02, p.material, "arms/neck"); lamp(0, 0, H*.88+30*k)
    else:
        m.lathe([(38*k, H*.86), (60*k, H*.87), (30*k, H*.9), (1, H*.93)], mat=p.material, name="arms/finial")
        for i in range(p.arms): a = 2*math.pi*i/p.arms; r = 420*k; m.tube([(0, 0, H*.8), (r*.5*math.cos(a), r*.5*math.sin(a), H*.77), (r*math.cos(a), r*math.sin(a), H*.79), (r*math.cos(a), r*math.sin(a), H*.83)], 18*k, p.material, "arms/arm", 10); lamp(r*math.cos(a), r*math.sin(a), H*.83+30*k)
