import math
from exkit import *

META = dict(
    zh="隔离柱", en="bollards", category="barrier", mount="floor",
    tags=["隔离柱", "路障", "车挡", "地灯", "草坪灯", "石墩", "bollard"],
    locked="Posts are evenly spaced.",
    params=dict(
        count=N(4, 1, 20, "数量", "count"),
        height=L(900, 200, 1400, "高", "height"),
        diameter=L(140, 60, 600, "直径", "diameter"),
        spacing=L(1200, 400, 3000, "间距", "spacing"),
        style=E("post", ["post", "light", "sphere", "chain"], "样式", "style"),
        material=M("metal"),
    ),
    presets={"posts": {}, "light": dict(style="light", height=700), "sphere": dict(style="sphere", diameter=450, material="stone"), "chain": dict(style="chain", material="metal_black")},
)

def build(m, p):
    r, H = p.diameter/2, p.height; X = [(i-(p.count-1)/2)*p.spacing for i in range(p.count)]
    for x in X:
        if p.style == "sphere": m.lathe([(r*.5, 0)]+[(max(1, r*math.sin(math.pi*i/14)), r*.95-r*math.cos(math.pi*i/14)) for i in range(3, 15)], x, 0, p.material, "posts/sphere", 32)
        elif p.style == "light": m.cyl(x, 0, 0, r, H*.75, p.material, "posts/post"); m.cyl(x, 0, H*.75, r*.8, H*.15, "light", "posts/light"); m.cyl(x, 0, H*.9, r, H*.1, p.material, "posts/cap")
        else: m.lathe([(r, 0), (r, H*.82), (r*1.12, H*.83), (r*1.12, H*.87), (r, H*.88), (r, H*.94), (r*.6, H)], x, 0, p.material, "posts/post", 28)
    if p.style == "chain": [m.tube([(a+(b-a)*t, 0, H*.8-220*(1-(2*t-1)**2)*min(1, H/900)) for t in (i/12 for i in range(13))], 9, "metal", "chains/chain", 8) for a, b in zip([x+r*.9 for x in X], [x-r*.9 for x in X[1:]])]
