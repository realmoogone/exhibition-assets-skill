import math
from exkit import *
META = dict(zh="台阶 / 楼梯", en="steps", category="structure", mount="floor", tags=["台阶", "楼梯", "踏步", "看台", "stairs", "steps"], locked="Every riser equal; the count follows max_riser.", params=dict(rise=L(900, 100, 6000, "总高", "total rise"), width=L(1500, 600, 10000, "宽", "width"), going=L(300, 220, 900, "踏面深", "tread depth"), max_riser=L(165, 100, 450, "踏步高上限", "maximum riser"), type=E("solid", ["solid", "open", "stringer"], "形式：实心、悬空、钢梁", "construction"), handrail=E("none", ["none", "left", "right", "both"], "扶手", "handrail"), material=M("concrete")), presets={"stage": {}, "steel": dict(type="stringer", rise=3000, handrail="both", material="wood"), "floating": dict(type="open", rise=2700, material="wood", width=1000), "amphitheatre": dict(rise=1800, max_riser=450, going=900, width=6000, material="wood")})
def build(m, p):
    n = math.ceil(p.rise/p.max_riser-1e-6); r = p.rise/n; g = p.going; D = n*g; y0 = -D/2; slope = r/g
    if p.type == "solid": m.prism([(y0, 0)]+[q for i in range(n) for q in ((y0+i*g, (i+1)*r), (y0+(i+1)*g, (i+1)*r))]+[(D/2, 0)], -p.width/2, p.width/2, p.material, "steps", "yz")
    else:
        t = min(50, r*.5)
        for i in range(n): m.box(0, y0+(i+.5)*g, (i+1)*r-t, p.width, g+(20 if p.type == "stringer" else -10), t, p.material, "treads/tread")
        if p.type == "stringer":
            for s in (-1, 1):
                x = s*(p.width/2-60); m.prism([(y0, 0), (y0+200/slope if 200/slope < D*.6 else y0+D*.3, 0), (D/2, p.rise-t-min(200, D*.6*slope)), (D/2, p.rise-t), (y0+g*.1, r-t)], x-15, x+15, "metal_black", "stringers/stringer", "yz")
        else: m.info["floating"] = "treads cantilever from a wall"
    for s in {"none": (), "left": (-1,), "right": (1,), "both": (-1, 1)}[p.handrail]:
        x = s*(p.width/2-40); a, b = (x, y0+g/2, r+900), (x, D/2-g/2, p.rise+900)
        for i in sorted({0, n-1} | set(range(0, n, 4))): m.rod((x, y0+(i+.5)*g, (i+1)*r), (x, y0+(i+.5)*g, (i+1)*r+900), 10, "metal_black", "handrail/post", 10)
        if n > 1: m.rod(a, b, 21, "metal_black", "handrail/rail", 14)
    m.info.update(steps=n, riser=round(r, 1), run=D)
