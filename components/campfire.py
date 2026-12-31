import math, random
from exkit import *
from exkit.forms import blob, curve

META = dict(
    zh="篝火", en="campfire", category="outdoor", mount="floor",
    tags=["篝火", "柴火", "火堆", "露营", "原始", "campfire", "firewood"],
    locked="Logs lean on one centre.",
    params=dict(
        diameter=L(900, 300, 3000, "直径", "diameter"),
        logs=N(8, 3, 20, "木柴数", "logs"),
        stones=N(12, 0, 30, "石头数", "ring stones"),
        flame=B(True, "火焰", "flame"),
        kettle=B(False, "吊锅", "hanging pot"),
    ),
    presets={"fire": {}, "cold": dict(flame=False), "kettle": dict(kettle=True), "large": dict(diameter=2000, logs=14, stones=20)},
)

def build(m, p):
    g = random.Random(6); R = p.diameter/2
    for i in range(p.logs): a = 2*math.pi*i/p.logs+g.uniform(-.1, .1); m.rod((R*.68*math.cos(a), R*.68*math.sin(a), 0), (R*.04*math.cos(a), R*.04*math.sin(a), R*g.uniform(.62, .78)), R*.065, "wood_dark", "logs/log", 9, r2=R*.05)
    for i in range(p.stones): a = 2*math.pi*i/p.stones; s = min(R*.2, math.pi*R/p.stones*.9)*g.uniform(.8, 1); h = s*.8; blob(m, R*.9*math.cos(a), R*.9*math.sin(a), h*1.1, s, s, h, g, .1, "stone", "ring/stone", 1); q = m.parts[-1]; q.verts = [(x, y, max(0, z-h*.15)) for x, y, z in q.verts]
    if p.flame:
        for x, y, k, c, o in ((0, 0, 1, "#ee7a24", 0), (.21, .07, .70, "#e5611e", 1.7), (-.17, .15, .66, "#e5611e", 3.1), (.02, -.21, .58, "#f2902c", 4.4), (-.14, -.12, .48, "#f2902c", 5.2), (.05, -.07, .62, "#ffd35a", 2.2)):
            h = R*1.28*k; rings = []
            for t in (0, .08, .18, .3, .43, .57, .7, .82, .92, 1):      # each tongue swells low, then twists to a point
                w = R*.19*k**.7*(max(.02, math.sin(math.pi*min(1, t+.16)**.72)))**1.15*(1-t*.35); u = R*.07*k*math.sin(5*t+o)*t; v = R*.07*k*math.cos(4*t+o)*t; rings.append([(x*R+u+w*math.cos(a)*(1+.18*math.cos(3*a+o)), y*R+v+w*.72*math.sin(a)*(1+.18*math.cos(3*a+o)), R*.10+h*t) for a in (2*math.pi*q/12+t*1.6 for q in range(12))])
            m.loft(rings, c, "flame/tongue"); m.parts[-1].edge = 0
    if p.kettle:
        H = R*2.6; [m.rod((R*1.1*math.cos(a), R*1.1*math.sin(a), 0), (-R*.06*math.cos(a), -R*.06*math.sin(a), H), R*.035, "wood", "tripod/leg", 8) for a in (2*math.pi*i/3+.5 for i in range(3))]; m.rod((0, 0, R*1.95), (0, 0, H*.96), 4, "metal_black", "tripod/chain", 6); m.lathe([(R*.12, R*1.4), (R*.3, R*1.5), (R*.32, R*1.75), (R*.28, R*1.85), (R*.26, R*1.85), (R*.28, R*1.52), (R*.1, R*1.44)], mat="metal_black", name="tripod/pot", n=24); m.tube([(R*.28*math.cos(a), 0, R*1.82+R*.2*math.sin(a)) for a in (math.pi*i/10 for i in range(11))], R*.015, "metal_black", "tripod/bail", 6)
