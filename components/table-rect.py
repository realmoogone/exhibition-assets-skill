import math
from exkit import *
META = dict(zh="长方桌", en="rectangular table", category="table", mount="floor", tags=["桌子", "餐桌", "会议桌", "书桌", "长桌", "办公桌", "table", "desk"],
    locked="Legs never wider than the top; long tables get extra supports by themselves.",
    params=dict(length=L(1600, 600, 6000, "长", "length"), depth=L(800, 400, 1600, "深", "depth"), height=L(750, 400, 1100, "高", "height"), top=L(30, 12, 80, "台面厚", "top thickness"), legs=E("four", ["four", "frame", "a-frame", "panel"], "腿型", "leg style"), overhang=L(80, 0, 400, "台面出挑", "end overhang"), top_material=M("wood", "台面", "top"), leg_material=M("metal_black", "腿", "legs")),
    presets={"dining": {}, "meeting": dict(length=3600, depth=1200, legs="frame", overhang=300), "a-frame": dict(legs="a-frame", leg_material="wood"), "solid": dict(legs="panel", leg_material="wood"), "high": dict(height=1050, length=1800, depth=600)})
def build(m, p):
    z = p.height-p.top; ys = p.depth/2-min(60, p.depth*.1); x1 = p.length/2-p.overhang-30
    if x1 < 150: raise ValueError("overhang is too large for this length")
    m.box(0, 0, z, p.length, p.depth, p.top, p.top_material, "top"); xs = spread(max(2, math.ceil(2*x1/2400)+1), -x1, x1)
    with m.group("legs"):
        for x in xs:
            if p.legs == "four":
                for s in (-1, 1): m.box(x, s*(ys-20), 0, 50, 50, z, p.leg_material, "leg")
            elif p.legs == "frame": m.prism([(-ys, 0), (ys, 0), (ys, z), (-ys, z)], x-25, x+25, p.leg_material, "frame", "yz", [[(-ys+50, 25), (ys-50, 25), (ys-50, z-25), (-ys+50, z-25)]])
            elif p.legs == "panel": m.box(x, 0, 0, 40, 2*ys, z, p.leg_material, "panel")
            else:
                for s in (-1, 1): m.bar((x, s*ys, 0), (x, s*ys*.35, z-40), 45, 60, p.leg_material, "leg", (0, 1, 0))
                m.box(x, 0, z-40, 60, 2*ys*.8, 40, p.leg_material, "header"); m.box(x, 0, z*.4, 30, 2*ys*.7, 50, p.leg_material, "tie")
        if p.legs in ("four", "a-frame"):
            for y in ((-ys+20, ys-20) if p.legs == "four" else (0,)): m.box(0, y, z-40 if p.legs == "four" else z*.4+5, 2*x1-(50 if p.legs == "four" else 30), 25, 40, p.leg_material, "rail")
    m.info["seats"] = 2*int(p.length//600)+(2 if p.depth >= 700 else 0)
