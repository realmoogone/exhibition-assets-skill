import math
from exkit import *
META = dict(zh="齿轮", en="gear", category="props", mount="surface", tags=["齿轮", "工业", "机械", "装饰", "gear", "cog"], locked="Trapezoid teeth for display use, not a machining profile.", params=dict(diameter=L(600, 50, 3000, "外径", "outer diameter"), teeth=N(24, 6, 80, "齿数", "teeth"), thickness=L(60, 5, 400, "厚", "thickness"), bore=L(80, 5, 1000, "轴孔", "bore"), spokes=N(5, 0, 10, "轮辐数，0 为实心", "spokes, 0 for solid"), upright=B(False, "立放", "standing upright"), material=M("metal")), presets={"spoked": {}, "solid": dict(spokes=0, diameter=300, teeth=16), "large": dict(diameter=1800, teeth=48, thickness=120, bore=200, spokes=6, upright=True)})
def build(m, p):
    R = p.diameter/2; a = 2*math.pi/p.teeth; h = min(R*.12, R*a*.7); q = R-h
    if p.bore/2 > q*.5: raise ValueError("bore is too large")
    O = [(r*math.cos((i+f)*a), r*math.sin((i+f)*a)) for i in range(p.teeth) for f, r in ((0, q), (.18, q), (.32, R), (.62, R), (.76, q))]; H = [circle(p.bore/2, 24)]
    if p.spokes >= 3:
        r1, r0 = q*.8, max(p.bore/2*1.7, q*.3)
        for i in range(p.spokes):
            t = 2*math.pi/p.spokes; c = t*i; w = q*.07; A0, A1 = math.asin(w/r0), math.asin(w/r1)
            if t-2*A0 > .1: H.append([(r1*math.cos(b), r1*math.sin(b)) for b in (c+A1+(t-2*A1)*k/8 for k in range(9))]+[(r0*math.cos(b), r0*math.sin(b)) for b in (c+t-A0-(t-2*A0)*k/6 for k in range(7))])
    if p.upright: k = min(y for _, y in O); up = lambda P: [(x, y-k) for x, y in P]; m.prism(up(O), -p.thickness/2, p.thickness/2, p.material, "gear", "xz", [up(h) for h in H])
    else: m.prism(O, 0, p.thickness, p.material, "gear", "xy", H)
