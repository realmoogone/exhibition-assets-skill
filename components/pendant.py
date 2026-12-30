import math
from exkit import *
META = dict(zh="吊灯", en="pendant light", category="lighting", mount="ceiling", tags=["吊灯", "餐吊灯", "工业风", "灯罩", "pendant", "lamp"], locked="Shade is turned round one axis.", params=dict(shade=E("dome", ["dome", "cone", "globe", "cylinder", "bell", "woven"], "灯罩", "shade"), diameter=L(400, 80, 2000, "直径", "diameter"), height=L(250, 60, 1500, "罩高", "shade height"), drop=L(1000, 200, 6000, "总吊高", "overall drop"), count=N(1, 1, 20, "盏数", "lights"), spacing=L(700, 150, 3000, "间距", "spacing"), material=M("metal_black")), presets={"dome": {}, "cone-row": dict(shade="cone", count=3, diameter=300), "globe": dict(shade="globe", diameter=300, height=300, material="light"), "woven": dict(shade="woven", diameter=600, height=350, material="bamboo"), "cylinder": dict(shade="cylinder", diameter=90, height=300), "bell": dict(shade="bell")})
def build(m, p):
    if p.drop < p.height+80: raise ValueError("drop must exceed the shade height by 80")
    r, h = p.diameter/2, p.height; z = -p.drop
    outer = {"dome": [(r*math.cos(a), h*math.sin(a)) for a in (math.radians(8*k) for k in range(11))], "cone": [(r, 0), (r*.12+4, h)], "cylinder": [(r, 0), (r, h)], "bell": [(r, 0), (r*.8, h*.12), (r*.5, h*.35), (r*.36, h*.7), (r*.2, h)]}
    for i in range(p.count):
        x = (i-(p.count-1)/2)*p.spacing
        with m.group(f"pendant-{i+1}" if p.count > 1 else "pendant"):
            if p.shade == "globe": m.lathe([(r*math.sin(math.radians(a)), z+h/2-h/2*math.cos(math.radians(a))) for a in range(0, 181, 12)], x, 0, p.material, "globe", 32)
            elif p.shade == "woven":
                R = lambda t: r*(.45+.55*math.sin(math.pi*(.12+.55*(1-t))))
                for t in (k/8 for k in range(9)): m.tube([(a, b, z+4+(h-8)*t) for a, b in circle(R(t), 32, x)], 4, p.material, "hoop", 6, closed=True)
                for k in range(16): a = 2*math.pi*k/16; m.tube([(x+R(t)*math.cos(a), R(t)*math.sin(a), z+4+(h-8)*t) for t in (j/8 for j in range(9))], 3, p.material, "rib", 6)
                m.cyl(x, 0, z+h-10, R(1), 10, p.material, "cap"); m.lathe([(8, z+h*.4), (30, z+h*.48), (30, z+h*.6), (14, z+h-10)], x, 0, "light", "bulb")
            else:
                O = outer[p.shade]; t = min(4, r*.1); I = [(max(1, a-t), max(b-t, 0) if b else 0) for a, b in O]; m.loft([[(x+q*math.cos(2*math.pi*k/36), q*math.sin(2*math.pi*k/36), z+b) for k in range(36)] for q, b in I[::-1]+O], p.material, "shade"); s = min(r*.3, 35); m.lathe([(s*.4, z+h*.25), (s, z+h*.4), (s, z+h*.55), (min(s*.5, max(1, I[-1][0]*.8)), z+h-t)], x, 0, "light", "bulb")
            m.cyl(x, 0, z+h, max(8, r*.12), 40, "metal_black", "cap", n=16); m.cyl(x, 0, z+h+40, 3, p.drop-h-40-25, "metal_black", "cord", n=8); m.cyl(x, 0, -25, 50, 25, "metal_black", "rose")
