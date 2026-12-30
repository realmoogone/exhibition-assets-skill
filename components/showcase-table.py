import math
from exkit import *
META = dict(zh="桌式展柜", en="table showcase", category="display", mount="floor", tags=["展柜", "平柜", "桌柜", "矮柜", "showcase", "vitrine", "display case"], locked="8 mm glass, edge-bonded hood, cable space in the base.",
    params=dict(length=L(1500, 500, 4000, "长", "length"), depth=L(700, 400, 1500, "深", "depth"), height=L(1100, 700, 1500, "总高", "overall height"), hood=L(300, 100, 900, "玻璃罩高", "glass hood height"), base=E("legs", ["legs", "solid"], "下部", "base"), light=B(True, "柜内灯条", "case lighting"), material=M("wood_dark", "柜体", "body"), lining=M("fabric_warm", "展台布", "lining")),
    presets={"legs": {}, "solid": dict(base="solid", material="white"), "long": dict(length=3000), "high-hood": dict(hood=600, height=1500, depth=900)})
def build(m, p):
    b = p.height-p.hood; l, d = p.length, p.depth; tray = 120
    if b < 450: raise ValueError("height must exceed hood by at least 450")
    if p.base == "solid": m.box(0, 0, 0, l-60, d-60, 80, "dark", "toe"); m.box(0, 0, 80, l, d, b-80, p.material, "body")
    else:
        m.box(0, 0, b-tray, l, d, tray, p.material, "tray")
        with m.group("legs"):
            xs = spread(max(2, math.ceil(l/2000)+1), -l/2+30, l/2-30)
            for x in xs:
                for s in (-1, 1): m.box(x, s*(d/2-30), 0, 40, 40, b-tray, p.material, "leg")
            for s in (-1, 1): m.box(s*(l/2-30), 0, 120, 30, d-100, 30, p.material, "tie")
            m.box(0, 0, 120, l-90, 30, 30, p.material, "stretcher")
    m.box(0, 0, b, l-60, d-60, 15, p.lining, "deck"); g = 8; i = 12
    with m.group("hood"):
        for s in (-1, 1): m.box(0, s*(d/2-i-g/2), b, l-2*i, g, p.hood-g, "glass", "long"); m.box(s*(l/2-i-g/2), 0, b, g, d-2*i-2*g, p.hood-g, "glass", "end")
        m.box(0, 0, p.height-g, l-2*i, d-2*i, g, "glass", "top")
    if p.light: m.box(0, d/2-i-g-8, p.height-g-14, l-80, 12, 12, "light", "light")
