import math
from exkit import *

META = dict(
    zh="石磨", en="stone mill", category="props", mount="floor",
    tags=["石磨", "磨盘", "磨坊", "农具", "碾子", "豆腐", "mill", "millstone"],
    locked="Grooves are evenly spaced.",
    params=dict(
        diameter=L(600, 250, 2000, "磨盘直径", "stone diameter"),
        stone=L(140, 50, 500, "单层厚", "stone thickness"),
        height=L(600, 0, 1000, "底座高", "base height"),
        trough=B(True, "接料盘", "trough"),
        handle=B(True, "推杆", "handle"),
        material=M("stone"),
    ),
    presets={"hand": {}, "floor": dict(height=0, trough=False), "large": dict(diameter=1200, stone=260, height=650)},
)

def build(m, p):
    r, t, z = p.diameter/2, p.stone, p.height
    if z: m.lathe([(r*.95, 0), (r*.9, z*.1), (r*.7, z*.5), (r*.9, z)], mat=p.material, name="base", n=32)
    if p.trough: m.lathe([(r*1.45, z), (r*1.5, z+t*.6), (r*1.38, z+t*.6), (r*1.35, z+t*.25), (1, z+t*.25)], mat=p.material, name="trough", n=40); z += t*.25
    m.cyl(0, 0, z, r, t, p.material, "stones/lower", n=40); m.cyl(0, 0, z+t+t*.03, r, t, p.material, "stones/upper", n=40); m.cyl(0, 0, z+t, r*.2, t*.03, "metal", "stones/pin"); m.cyl(r*.4, 0, z+t*2.03, r*.13, t*.12, "dark", "stones/hopper")
    for i in range(16): a = 2*math.pi*i/16; m.bar((r*.99*math.cos(a), r*.99*math.sin(a), z+t*1.25), (r*.99*math.cos(a+.12), r*.99*math.sin(a+.12), z+t*1.9), r*.03, r*.03, p.material, "stones/chisel", (math.cos(a), math.sin(a), 0))
    if p.handle: m.rod((-r*.9, 0, z+t*1.6), (-r*1.55, 0, z+t*1.6), r*.06, "wood", "handle/arm"); m.rod((-r*1.45, 0, z+t*1.5), (-r*1.45, 0, z+t*1.6+max(180, r*.6)), r*.05, "wood", "handle/grip")
