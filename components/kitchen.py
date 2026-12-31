from exkit import *

META = dict(
    zh="厨房橱柜", en="kitchen unit", category="storage", mount="floor",
    tags=["厨房", "橱柜", "吧台", "水槽", "灶台", "操作台", "茶水间", "kitchen", "pantry"],
    locked="Units repeat at one width; wall cupboards are optional.",
    params=dict(
        length=L(3000, 1200, 6000, "长", "length"),
        depth=L(600, 500, 900, "深", "depth"),
        modules=N(5, 2, 10, "柜数", "units"),
        uppers=B(True, "吊柜", "wall cupboards"),
        hob=B(True, "灶台", "hob"),
        island=B(False, "岛台", "island"),
        material=M("white"),
    ),
    presets={"wall": {}, "pantry": dict(length=1800, modules=3, hob=False), "island": dict(island=True), "base-only": dict(uppers=False)},
)

def build(m, p):
    W, D = p.length, p.depth; w = W/p.modules; m.box(0, 20, 0, W, D-60, 100, "dark", "base/plinth"); m.box(0, 10, 100, W, D-20, 760, p.material, "base/carcass"); sw = min(560, W*.3); sx = max(-W/2+w*.5+min(150, w*.2), -W/2+sw/2+60); S = rrect(sw, 380, 30, 4, sx, -10); m.prism([(-W/2, -D/2-10), (W/2, -D/2-10), (W/2, D/2), (-W/2, D/2)], 860, 900, "stone", "base/worktop", "xy", [S]); m.prism(S, 861, 866, "metal", "sink/bowl"); m.tube([(sx, D/2-70, 900), (sx, D/2-70, 1180), (sx, D/2-120, 1230), (sx, D/2-200, 1220), (sx, D/2-210, 1180)], 12, "metal", "sink/tap")
    for i in range(p.modules): x = -W/2+w*(i+.5); m.box(x, -D/2+10, 106, w-6, 20, 748, p.material, "base/door"); m.box(x, -D/2-6, 800, w*.5, 12, 14, "metal", "base/handle")
    if p.hob: x = W/2-w*.5-min(120, w*.15); m.box(x, 0, 900, min(700, w*1.2), 480, 8, "screen", "hob/plate"); [m.lathe([(70, 908), (62, 914)], x+a*min(160, w*.28), b*110, "metal_black", "hob/burner", 24) for a, b in ((-1, -1), (1, -1), (-1, 1), (1, 1))]
    if p.uppers:
        [(m.box(-W/2+w*(i+.5), D/2-175, 1500, w, 350, 700, p.material, "uppers/carcass"), m.box(-W/2+w*(i+.5), D/2-360, 1503, w-6, 20, 694, p.material, "uppers/door")) for i in range(p.modules)]
    if p.island: y = -D/2-1400; L_ = W*.7; m.box(0, y, 0, L_-300, 700, 860, p.material, "island/base"); m.box(0, y, 860, L_, 900, 40, "stone", "island/worktop")
