import math
from exkit import *

META = dict(
    zh="包柱", en="clad column", category="structure", mount="floor",
    tags=["柱子", "包柱", "圆柱", "方柱", "展厅柱", "装饰柱", "column", "cladding"],
    locked="Cladding joints are evenly spaced.",
    params=dict(
        size=L(700, 200, 2500, "柱宽", "column size"),
        height=L(3600, 1500, 9000, "高", "height"),
        shape=E("square", ["square", "round", "octagon"], "截面", "section"),
        joints=N(3, 0, 12, "横缝数", "horizontal joints"),
        base=L(100, 0, 400, "踢脚高", "base height"),
        light=B(False, "灯带", "light joints"),
        bench=L(0, 0, 600, "环形坐凳高，0 为无", "ring bench height, 0 for none"),
        material=M("white"),
    ),
    presets={"square": {}, "round": dict(shape="round", material="wood"), "lit": dict(light=True, shape="round"), "bench": dict(bench=430), "octagon": dict(shape="octagon", joints=5)},
)

def build(m, p):
    r, H, g = p.size/2, p.height, 12; q = lambda k: circle(k, 48) if p.shape == "round" else circle(k/math.cos(math.pi/8), 8, 0, 0, 22.5, 382.5) if p.shape == "octagon" else [(-k, -k), (k, -k), (k, k), (-k, k)]; m.prism(q(r-20), 0, H-2, "light" if p.light else "dark", "core"); m.prism(q(r-10), 0, p.base, "metal", "base") if p.base else None; n = p.joints+1; h = (H-p.base-g*p.joints)/n
    [m.prism(q(r), p.base+i*(h+g), p.base+i*(h+g)+h, p.material, "panels/panel") for i in range(n)]
    if p.bench: m.prism(q(r+430), p.bench-60, p.bench, "wood", "bench/seat", "xy", [q(r+2)]); m.prism(q(r+350), 0, p.bench-60, "dark", "bench/base", "xy", [q(r+2)])
