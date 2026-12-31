import math
from exkit import *
META = dict(zh="玻璃门面", en="glass shopfront", category="opening", mount="floor", tags=["玻璃门", "商业门面", "橱窗", "入口", "幕墙", "shopfront", "storefront"], locked="Door sits in the middle bay.", params=dict(width=L(4800, 1800, 20000, "总宽", "overall width"), height=L(3000, 2200, 6000, "总高", "overall height"), door_width=L(1600, 900, 2400, "门宽", "door width"), door_height=L(2300, 2000, 3000, "门高", "door height"), bay=L(1400, 600, 2400, "玻璃分格上限", "maximum pane width"), mullion=L(50, 20, 150, "框料宽", "mullion width"), material=M("metal_black")), presets={"shop": {}, "wide": dict(width=9600, height=3600), "slim": dict(mullion=25)})
def build(m, p):
    w, h, d, e, q = p.width/2, p.height, p.door_width/2, p.door_height, p.mullion
    if w-d < 200+q: raise ValueError("width must exceed door_width by at least 400 mm plus frames")
    if h-e < q+100: raise ValueError("height must exceed door_height by at least 100 mm plus frame")
    n = math.ceil((w-d-q)/p.bay-1e-6); pw = (w-d-q)/n; holes = []
    R = lambda x0, x1, z0, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
    for s in (-1, 1):
        for i in range(n): a, b = d+q+i*pw, d+(i+1)*pw; holes.append(R(*sorted((s*a, s*b)), 80, h-q))
    holes.append(R(-d, d, e+q, h-q))
    outer = [(-w, 0), (-d, 0), (-d, e), (d, e), (d, 0), (w, 0), (w, h), (-w, h)]; m.prism(outer, -40, 40, p.material, "frame", "xz", holes)
    for g in holes: m.prism(g, -6, 6, "glass", "glass/pane", "xz")
    for s in (-1, 1): x = s*d/2; m.prism(R(x-d/2+4, x+d/2-6, 8, e-4), -6, 6, "glass", "doors/leaf", "xz"); m.box(x, 0, 5, d-16, 30, 83, p.material, "doors/shoe"); m.rod((s*70, -45, 700), (s*70, -45, 1500), 12, "metal", "doors/pull"); [m.rod((s*70, -45, z), (s*70, -5, z), 8, "metal", "doors/pull-stud") for z in (800, 1400)]
