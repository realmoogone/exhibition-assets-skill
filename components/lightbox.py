from exkit import *
META = dict(zh="灯箱", en="light box", category="signage", mount="wall", tags=["灯箱", "广告", "发光字底", "light box"], locked="Even front face, slim frame.", params=dict(width=L(1200, 200, 8000, "宽", "width"), height=L(800, 200, 4000, "高", "height"), depth=L(100, 25, 300, "厚", "depth"), frame=L(20, 5, 100, "边框宽", "frame width"), shape=E("rect", ["rect", "round"], "形状", "shape"), material=M("metal_black")), presets={"poster": {}, "banner": dict(width=5000, height=600), "round": dict(shape="round", width=700)})
def build(m, p):
    d = p.depth
    if p.width <= 2*p.frame+50 or p.height <= 2*p.frame+50: raise ValueError("frame too wide")
    if p.shape == "round": o, i = circle(p.width/2, 48), circle(p.width/2-p.frame, 48)
    else: o, i = [[(-a, -b), (a, -b), (a, b), (-a, b)] for a, b in ((p.width/2, p.height/2), (p.width/2-p.frame, p.height/2-p.frame))]
    m.prism(o, -d, 0, p.material, "frame", "xz", [i]); m.prism(i, -d+6, -6, "light", "face", "xz")
