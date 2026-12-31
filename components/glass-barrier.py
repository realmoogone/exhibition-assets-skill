import math
from exkit import *
META = dict(zh="玻璃护栏", en="glass balustrade", category="barrier", mount="floor", tags=["玻璃护栏", "栏杆", "围栏", "扶手", "balustrade", "railing"], locked="Laminated panels in a floor channel.", params=dict(length=L(3000, 500, 20000, "长", "length"), height=L(1100, 300, 1500, "高", "height"), panel=L(1200, 500, 2000, "单片宽上限", "maximum panel width"), handrail=B(True, "扶手", "handrail"), posts=B(False, "立柱", "posts"), material=M("metal")), presets={"frameless": {}, "low-museum": dict(height=450, handrail=False), "posts": dict(posts=True)})
def build(m, p):
    n = math.ceil(p.length/p.panel-1e-6); w = p.length/n; m.box(0, 0, 0, p.length, 60, 90, p.material, "channel")
    top = p.height-(40 if p.handrail else 0)
    for i in range(n): m.box(-p.length/2+(i+.5)*w, 0, 90, w-(60 if p.posts else 10), 14, top-90-(10 if p.posts else 0), "glass", "panels/panel")
    if p.posts:
        for x in spread(n+1, -p.length/2+20, p.length/2-20): m.box(x, 0, 80, 40, 40, top-80, p.material, "posts/post")
    if p.handrail: m.box(0, 0, top, p.length, 50, 40, p.material, "handrail")
