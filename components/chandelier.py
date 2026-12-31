import math
from exkit import *

META = dict(
    zh="枝形吊灯", en="chandelier", category="lighting", mount="ceiling",
    tags=["水晶吊灯", "欧式吊灯", "枝形", "吊灯", "宴会", "chandelier"],
    locked="Arms are evenly spaced; each tier is smaller.",
    params=dict(
        diameter=L(900, 250, 3500, "直径", "diameter"),
        arms=N(8, 3, 18, "每层灯臂", "arms per tier"),
        tiers=N(1, 1, 3, "层数", "tiers"),
        drop=L(500, 50, 5000, "吊杆长", "stem length"),
        crystals=B(True, "水晶挂饰", "crystals"),
        material=M("brass"),
    ),
    presets={"classic": {}, "two-tier": dict(tiers=2, diameter=1200, arms=10), "plain": dict(crystals=False, material="metal_black"), "grand": dict(tiers=3, diameter=2400, arms=14, drop=1500)},
)

def build(m, p):
    R = p.diameter/2; th = R*.75; z0 = -p.drop-th*p.tiers; m.cyl(0, 0, -30, R*.14, 30, p.material, "canopy"); m.cyl(0, 0, -p.drop, max(5, R*.018), p.drop-30, p.material, "stem", n=12); m.lathe([(1, z0-R*.16), (R*.07, z0-R*.08), (R*.03, z0), (R*.09, z0+th*.3), (R*.035, z0+th*.7), (R*.035, -p.drop)], mat=p.material, name="spine", n=20)
    for t in range(p.tiers):
        q = R*(1-.3*t); z = z0+th*t+th*.15; n = max(3, p.arms-2*t)
        for i in range(n):
            a = 2*math.pi*i/n+t*.2; c, s = math.cos(a), math.sin(a); m.tube([(e*q*c, e*q*s, z+f*R) for e, f in ((.03, .1), (.3, -.1), (.65, -.08), (.9, .02), (.92, .14))], R*.016, p.material, "arms/arm", 8); x, y = .92*q*c, .92*q*s; m.lathe([(R*.03, z+R*.13), (R*.075, z+R*.17), (R*.07, z+R*.18), (R*.02, z+R*.16)], x, y, p.material, "arms/cup", 14); m.cyl(x, y, z+R*.17, R*.024, R*.16, "paper", "arms/candle", n=10); m.lathe([(R*.018, z+R*.33), (R*.03, z+R*.37), (1, z+R*.44)], x, y, "light", "arms/flame", 10)
            if p.crystals: [m.lathe([(1, z-R*v), (R*.018, z-R*(v-.05)), (1, z-R*(v-.08))], e*q*c, e*q*s, "glass", "crystals/drop", 6) for e, v in ((.92, .02), (.6, .2))]
