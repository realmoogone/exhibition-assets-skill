import math
from exkit import *

META = dict(
    zh="红绿灯", en="traffic light", category="outdoor", mount="floor",
    tags=["红绿灯", "信号灯", "交通", "街道", "安全教育", "traffic light", "signal"],
    locked="Three lamps on one or more heads.",
    params=dict(
        height=L(3000, 600, 6000, "总高", "height"),
        heads=N(1, 1, 4, "灯组数", "heads"),
        diameter=L(220, 60, 400, "灯径", "lamp diameter"),
        pedestrian=B(False, "行人灯", "pedestrian signal"),
        material=M("metal_black"),
    ),
    presets={"single": {}, "cross": dict(heads=4), "pedestrian": dict(pedestrian=True), "model": dict(height=700, diameter=70)},
)

def build(m, p):
    H, d = p.height, p.diameter; r = max(20, d*.22); b = d*4; m.cyl(0, 0, 0, r*2.4, r*.6, p.material, "post/base"); m.cyl(0, 0, r*.6, r, H-r*.6, p.material, "post/post"); z = H-b*1.02
    if z < b*.3: raise ValueError("post too short for this lamp size")
    for i in range(p.heads):
        q = Model(); y = -r-d*.55; q.prism([(x, e+b/2) for x, e in rrect(d*1.4, b, d*.2, 4)], y-d*.35, y+d*.35, p.material, "case", "xz"); q.box(0, y+d*.42, b*.45, d*.3, d*.36, d*.25, p.material, "bracket")
        for k, c in enumerate(("#3fae5a", "#e6b422", "#d0342c")): e = b*(.19+.31*k); q.rod((0, y-d*.35, e), (0, y-d*.4, e), d*.45, c, "lamp", 28); P = [(d*.5*math.cos(a), e+d*.5*math.sin(a)) for a in (math.pi*(-.1+1.2*j/14) for j in range(15))]; q.prism(P+[(x*.92, e+(v-e)*.92) for x, v in P[::-1]], y-d*.85, y-d*.35, p.material, "visor", "xz")
        m.place(q, 0, 0, z, 360*i/p.heads, "heads")
    if p.pedestrian: e = min(H*.45, z-d*2.6); y = -r-d*.45; m.box(0, y, e, d*1.3, d*.6, d*2.4, p.material, "pedestrian/case"); [m.box(0, y-d*.31, e+d*(.15+1.12*k), d, d*.03, d, c, "pedestrian/lamp") for k, c in enumerate(("#3fae5a", "#d0342c"))]
