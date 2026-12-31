import math
from exkit import *

META = dict(
    zh="互动触控桌", en="interactive touch table", category="media", mount="floor",
    tags=["互动桌", "触摸桌", "多媒体", "魔墙", "查询机", "interactive table", "touch"],
    locked="Screen keeps a 16:9 ratio per tile.",
    params=dict(
        diagonal=L(1650, 600, 2800, "屏幕对角线", "screen diagonal"),
        tiles=N(1, 1, 4, "拼屏数", "screens"),
        height=L(800, 450, 1100, "台高", "height"),
        tilt=N(0, 0, 30, "倾角（度）", "tilt"),
        base=E("box", ["box", "slab", "column"], "底座", "base"),
        material=M("white"),
    ),
    presets={"single": {}, "long": dict(tiles=3, diagonal=1400), "tilted": dict(tilt=20, base="slab"), "column": dict(base="column", diagonal=1100)},
)

def build(m, p):
    w = p.diagonal*.8716; d = p.diagonal*.4903; W = w*p.tiles+120; D = d+120; a = math.radians(p.tilt); H = p.height; q = Model(); q.prism(rrect(W, D, 40, 5), -70, 0, p.material, "top/body"); [q.box((i-(p.tiles-1)/2)*w, 0, 0, w-4, d, 3, "screen", "top/screen") for i in range(p.tiles)]; m.place(q, 0, 0, H+D/2*math.sin(a)-3, 0, None, p.tilt); y = lambda v: H-3-74/math.cos(a)+D/2*math.sin(a)+v*math.tan(a)
    if p.base == "box": b = D*.62; m.prism([(-b/2, 0), (b/2, 0), (b/2, y(b/2)), (-b/2, y(-b/2))], -W*.36, W*.36, p.material, "base/box", "yz"); m.box(0, 0, 0, W*.72+20, b+20, 60, "dark", "base/plinth")
    elif p.base == "slab": b = D*.7; [m.prism([(-b/2, 0), (b/2, 0), (b/2, y(b/2)), (-b/2, y(-b/2))], x-25, x+25, p.material, "base/slab", "yz") for x in (-W*.38, W*.38)]
    else: m.cyl(0, 0, 0, D*.42, 25, p.material, "base/foot", n=40); m.cyl(0, 0, 25, D*.14, y(-D*.14)-25, p.material, "base/column", n=32)
