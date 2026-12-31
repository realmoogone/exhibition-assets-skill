import math
from exkit import *

META = dict(
    zh="管道阀门", en="pipe with valve", category="props", mount="floor",
    tags=["管件", "止水阀", "水管", "阀门", "工业", "水龙头", "法兰", "valve", "pipe"],
    locked="Flanges and handwheel follow the pipe size.",
    params=dict(
        diameter=L(100, 20, 600, "管径", "pipe diameter"),
        length=L(1200, 300, 6000, "长", "length"),
        valves=N(1, 0, 6, "阀门数", "valves"),
        height=L(600, 0, 3000, "离地高", "centre height"),
        elbows=B(True, "两端弯头", "end elbows"),
        material=M("metal"),
        wheel=M("red", "手轮", "handwheel"),
    ),
    presets={"single": {}, "manifold": dict(valves=4, length=3200), "straight": dict(elbows=False, valves=0), "large": dict(diameter=300, length=2500, height=700)},
)

def build(m, p):
    r = p.diameter/2; W = p.length; z = max(p.height, r*(3.6 if p.elbows else 2.2)); e = r*2.4 if p.elbows else 0
    if W < 2*e+p.valves*r*5: raise ValueError("pipe too short for the valves and elbows")
    if p.elbows: m.tube([(-W/2+r, 0, 0), (-W/2+r, 0, z-e)]+[(-W/2+r+e*(1-math.cos(math.pi*k/12)), 0, z-e+e*math.sin(math.pi*k/12)) for k in range(1, 7)]+[(W/2-r-e+e*math.sin(math.pi*k/12), 0, z-e+e*math.cos(math.pi*k/12)) for k in range(7)]+[(W/2-r, 0, 0)], r, p.material, "pipe", 20)
    else: m.rod((-W/2, 0, z), (W/2, 0, z), r, p.material, "pipe", 20); [m.box(i*W*.35, 0, 0, r*.8, r*1.6, z-r*.9, "dark", "supports/support") for i in (-1, 1) if z > r*1.4]
    fl = lambda x: m.rod((x-r*.14, 0, z), (x+r*.14, 0, z), r*1.6, p.material, "flanges/flange", 24)
    U = W-2*(e+r)-r if p.elbows else W*.7
    for x in ([-W/2+U*0+(W-U)/2+U*(i+.5)/p.valves for i in range(p.valves)]):
        fl(x-r*1.7); fl(x+r*1.7); m.rod((x-r*1.56, 0, z), (x, 0, z), r*1.05, p.material, "valves/body", 20, r2=r*1.5); m.rod((x, 0, z), (x+r*1.56, 0, z), r*1.5, p.material, "valves/body", 20, r2=r*1.05); m.cyl(x, 0, z+r*.9, r*.8, r*1.4, p.material, "valves/bonnet"); m.cyl(x, 0, z+r*2.3, r*.18, r*1.5, "metal", "valves/stem"); w = z+r*3.6; m.tube([(x+r*1.5*math.cos(a), r*1.5*math.sin(a), w) for a in (2*math.pi*k/24 for k in range(24))], r*.16, p.wheel, "valves/wheel", 10, closed=True); [m.rod((x, 0, w), (x+r*1.45*math.cos(a), r*1.45*math.sin(a), w), r*.1, p.wheel, "valves/spoke", 8) for a in (2*math.pi*k/5 for k in range(5))]
    if p.elbows and z-e > r*.6: [m.cyl(i*(W/2-r), 0, 0, r*1.6, r*.28, p.material, "flanges/floor") for i in (-1, 1)]
