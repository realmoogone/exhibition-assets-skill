from exkit import *
META = dict(zh="独立立柜", en="free-standing showcase", category="display", mount="floor", tags=["展柜", "独立柜", "立柜", "中心柜", "四面玻璃柜", "showcase", "vitrine"], locked="Glass on four sides, light box in the head.",
    params=dict(width=L(800, 400, 3000, "宽", "width"), depth=L(800, 400, 2000, "深", "depth"), height=L(2200, 1400, 3500, "总高", "overall height"), base=L(700, 100, 1200, "底座高", "base height"), head=L(200, 60, 500, "灯箱高", "light head height"), shelves=N(0, 0, 5, "玻璃层板数", "glass shelves"), material=M("metal_black", "柜体", "body"), lining=M("fabric_warm", "展台布", "lining")),
    presets={"column": {}, "wide": dict(width=2000, base=450), "shelved": dict(shelves=3, base=300, depth=500, width=1000), "garment": dict(base=200, width=1200, depth=1200, height=2600)})
def build(m, p):
    w, d = p.width, p.depth; z0, z1 = p.base, p.height-p.head; g = 10
    if z1-z0 < 400: raise ValueError("height leaves less than 400 mm of glass; lower base or head")
    m.box(0, 0, 0, w-60, d-60, 60, "dark", "toe"); m.box(0, 0, 60, w, d, z0-60, p.material, "base"); m.box(0, 0, z0, w-50, d-50, 12, p.lining, "deck"); m.box(0, 0, z1, w, d, p.head, p.material, "head")
    m.box(0, 0, z1-8, w-120, d-120, 8, "light", "light")
    with m.group("glass"):
        for s in (-1, 1): m.box(0, s*(d/2-8-g/2), z0, w-16, g, z1-z0, "glass", "long"); m.box(s*(w/2-8-g/2), 0, z0, g, d-16-2*g, z1-z0, "glass", "end")
        for z in spread(p.shelves+2, z0, z1)[1:-1]: m.box(0, 0, z, w-60, d-60, 8, "glass", "shelf")
