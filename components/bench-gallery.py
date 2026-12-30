import math
from exkit import *
META = dict(zh="展厅长凳", en="gallery bench", category="seating", mount="floor", tags=["长凳", "休息凳", "换鞋凳", "bench", "museum bench"],
    locked="Flat top with a thin shadow gap; legs stay 200 mm in from the ends.",
    params=dict(length=L(1800, 500, 6000, "长", "length"), depth=L(450, 300, 1200, "深", "depth"), height=L(430, 350, 520, "高", "height"),
        base=E("legs", ["legs", "slab", "frame"], "腿型", "base style"), upholstered=B(False, "软垫", "upholstered top"), material=M("wood"), base_material=M("metal_black")),
    presets={"small": dict(length=1200), "long": dict(length=3000), "upholstered-island": dict(length=2400, depth=900, upholstered=True, base="slab")})
def build(m, p):
    t = 90 if p.upholstered else 50; z = p.height-t; n = max(2, math.ceil((p.length-400)/1600)+1) if p.length > 900 else 2
    xs = spread(n, -p.length/2+min(200, p.length*.15), p.length/2-min(200, p.length*.15))
    if p.upholstered: m.cushion(0, 0, z, p.length, p.depth, t, "leather", "seat", 25)
    else: m.box(0, 0, z, p.length, p.depth, t, p.material, "seat")
    with m.group("base"):
        for x in xs:
            if p.base == "slab": m.box(x, 0, 0, 40, p.depth-80, z, p.base_material, "slab")
            elif p.base == "legs":
                for s in (-1, 1): m.box(x, s*(p.depth/2-55), 0, 40, 40, z, p.base_material, "leg")
            else:
                y = p.depth/2-50; m.prism([(-y, 0), (y, 0), (y, z), (-y, z)], x-20, x+20, p.base_material, "frame", "yz", [[(-y+40, 40), (y-40, 40), (y-40, z-40), (-y+40, z-40)]])
        if p.base == "legs": m.box(0, 0, z-30, xs[-1]-xs[0]-40, 30, 30, p.base_material, "rail")
    m.info["seats"] = int(p.length//600)
