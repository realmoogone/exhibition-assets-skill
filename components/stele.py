from exkit import *

META = dict(
    zh="石碑", en="stele", category="heritage", mount="floor",
    tags=["石碑", "碑刻", "碑文", "文物", "历史", "stele", "monument"],
    locked="Blank faces for your own text.",
    params=dict(
        height=L(2200, 500, 5000, "碑高", "height"),
        width=L(800, 250, 2000, "碑宽", "width"),
        thickness=L(220, 60, 600, "厚", "thickness"),
        top=E("round", ["round", "square", "point"], "碑首", "top shape"),
        base=E("block", ["block", "tortoise", "none"], "碑座", "base"),
        frame=B(True, "边框", "raised frame"),
        material=M("stone"),
    ),
    presets={"round": {}, "square": dict(top="square"), "tortoise": dict(base="tortoise", height=2800), "slab": dict(base="none", frame=False, height=1400), "obelisk": dict(top="point")},
)

def build(m, p):
    w, t = p.width, p.thickness; z = {"block": 260, "tortoise": 420, "none": 0}[p.base]; H = p.height
    if H-z < w*.8: raise ValueError("stele too low for its width")
    f = lambda o: [(w/2-o, z+o*(1 if p.frame else 0)), *({"round": [(x, y) for x, y in circle(w/2-o, 17, 0, H-w/2, 0, 180)], "square": [(w/2-o, H-o), (-w/2+o, H-o)], "point": [(w/2-o, H-w*.4), (0, H-o*1.4), (-w/2+o, H-w*.4)]}[p.top]), (-w/2+o, z+o*(1 if p.frame else 0))]
    m.prism(f(0), -t/2, t/2, p.material, "slab", "xz")
    if p.frame: m.prism(f(20), -t/2-14, -t/2, p.material, "frame", "xz", [f(80)])
    if p.base == "block": m.box(0, 0, 0, w*1.4, t*2.4, 200, p.material, "base/low"); m.box(0, 0, 200, w*1.2, t*1.8, 60, p.material, "base/high")
    if p.base == "tortoise":
        m.loft([[(x*w*.72, y*w*1.05, h) for x, y in circle(1, 24)] for h in (90, 200)]+[[(x*w*.55, y*w*.85, 330) for x, y in circle(1, 24)], [(x*w*.45, y*w*.6, 420) for x, y in circle(1, 24)]], p.material, "base/shell"); m.tube([(0, -w*.9, 190), (0, -w*1.25, 300), (0, -w*1.45, 330)], 90, p.material, "base/neck", 12); [m.box(i*w*.5, j*w*.62, 0, 170, 260, 130, p.material, "base/foot") for i in (-1, 1) for j in (-1, 1)]
