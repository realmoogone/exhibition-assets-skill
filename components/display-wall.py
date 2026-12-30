import math
from exkit import *
META = dict(zh="展墙", en="display wall", category="display", mount="floor", tags=["展墙", "展板", "假墙", "临展墙", "隔墙", "display wall", "partition"], locked="Shadow gap at the floor; panel seams every panel_width.",
    params=dict(length=L(3600, 600, 20000, "长", "length"), height=L(3000, 1200, 6000, "高", "height"), thickness=L(200, 60, 800, "厚", "thickness"), panel_width=L(1200, 600, 2440, "分缝宽", "panel width"), gap=L(50, 0, 200, "底部离缝", "shadow gap"), wash=B(False, "顶部洗墙灯", "wall-wash cove"), material=M("white")), presets={"standard": {}, "long": dict(length=9600), "lit": dict(wash=True), "low": dict(height=1500, thickness=120)})
def build(m, p):
    n = max(1, math.ceil(p.length/p.panel_width-1e-6)); w = p.length/n; t = p.thickness
    if p.gap: m.box(0, 0, 0, p.length-40, max(20, t-40), p.gap, "dark", "gap")
    m.box(0, 0, p.gap, p.length-4, t-24, p.height-p.gap, "dark", "core")
    for i in range(n):
        for s in (-1, 1): m.box(-p.length/2+(i+.5)*w, s*(t/2-6), p.gap, w-3, 12, p.height-p.gap, p.material, "panels/panel")
    for s in (-1, 1): m.box(s*(p.length/2-1), 0, p.gap, 2, t-24, p.height-p.gap, p.material, "ends/end")
    if p.wash:
        with m.group("cove"): m.box(0, -t/2-150, p.height-20, p.length, 300, 20, p.material, "shelf"); m.box(0, -t/2-292, p.height-120, p.length, 16, 100, p.material, "lip"); m.box(0, -t/2-265, p.height-45, p.length-40, 25, 25, "light", "light")
