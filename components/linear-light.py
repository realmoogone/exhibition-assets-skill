import math
from exkit import *
META = dict(zh="长条吊灯", en="linear pendant", category="lighting", mount="ceiling", tags=["长条灯", "线性灯", "办公吊灯", "灯带", "linear light", "office"], locked="Extruded profile with a flush diffuser.", params=dict(shape=E("line", ["line", "rectangle", "ring"], "形状", "shape"), length=L(1500, 300, 12000, "长或直径", "length or diameter"), width=L(800, 200, 6000, "矩形宽", "rectangle width"), profile=L(50, 20, 150, "型材宽", "profile width"), height=L(70, 20, 150, "型材高", "profile height"), drop=L(800, 100, 6000, "吊高", "drop"), material=M("metal_black")), presets={"line": {}, "rectangle": dict(shape="rectangle", length=2400), "ring": dict(shape="ring", length=1200)})
def build(m, p):
    z = -p.drop; t, h = p.profile, p.height; w = max(4, t-10)
    if p.drop < h+30: raise ValueError("drop must exceed height by 30")
    if p.shape == "line": m.box(0, 0, z+3, p.length, t, h-3, p.material, "body"); m.box(0, 0, z, p.length-10, w, 3, "light", "diffuser"); P = [(x, 0) for x in spread(max(2, math.ceil(p.length/2000)+1), -p.length/2+100, p.length/2-100)]
    else:
        if min(p.length, p.width if p.shape == "rectangle" else p.length) <= 2*t+20: raise ValueError("shape too small for the profile")
        o = (lambda e: [(-p.length/2+e, -p.width/2+e), (p.length/2-e, -p.width/2+e), (p.length/2-e, p.width/2-e), (-p.length/2+e, p.width/2-e)]) if p.shape == "rectangle" else (lambda e: circle(p.length/2-e, 64)); e = (t-w)/2; m.prism(o(0), z+3, z+h, p.material, "body", "xy", [o(t)]); m.prism(o(e), z, z+3, "light", "diffuser", "xy", [o(t-e)])
        P = o(t/2) if p.shape == "rectangle" else circle(p.length/2-t/2, 4)
    for x, y in P: m.cyl(x, y, z+h, 1.5, p.drop-h, "metal", "wires/wire", n=8)
