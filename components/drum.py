import math
from exkit import *
META = dict(zh="鼓", en="drum on stand", category="props", mount="floor", tags=["鼓", "大鼓", "锣鼓", "乐器", "drum"], locked="Crossed timber stand, studs round both heads.", params=dict(diameter=L(800, 250, 2000, "鼓面直径", "head diameter"), depth=L(700, 200, 1800, "鼓身长", "body depth"), stand=L(450, 0, 1200, "鼓架净高，0 为无", "clearance under the drum, 0 for none"), tilt=N(0, 0, 60, "倾角（度）", "tilt in degrees"), studs=N(24, 0, 60, "鼓钉数", "studs per head"), material=M("red", "鼓身", "body")), presets={"facing": {}, "tilted": dict(tilt=30), "floor": dict(stand=0, depth=500)})
def build(m, p):
    r, d = p.diameter/2, p.depth; b = Model(); f = lambda t: r*(1+.14*(1-(2*t-1)**2)); b.lathe([(f(k/8), -d/2+d*k/8) for k in range(9)], 0, 0, p.material, "body", 40)
    for s in (-1, 1):
        b.cyl(0, 0, d/2 if s > 0 else -d/2-6, r, 6, "paper", "skin", n=40)
        for i in range(p.studs): a = 2*math.pi*i/p.studs; q = r+2; b.rod((q*math.cos(a), q*math.sin(a), s*(d/2-18)), ((q+7)*math.cos(a), (q+7)*math.sin(a), s*(d/2-18)), 5, "brass", "studs/stud", 6)
    if not p.stand: m.place(b, 0, 0, d/2+6, 0, "drum"); return
    t = Model(); t.place(b, 0, 0, 0, 0, None, 90-p.tilt); low = -t.bbox()[0][2]; zc = p.stand+low; m.place(t, 0, 0, zc, 0, "drum"); x = r*.85
    for s in (-1, 1):
        y = s*d*.3
        for k in (-1, 1): m.bar((k*x, y+k*12, 0), (-k*x*.95, y+k*12, zc-r*.35), 24, 60, "wood_dark", "stand/leg", (0, 0, 1))
    for k in (-1, 1): m.box(k*x*.8, 0, 80, 45, d*.6+60, 45, "wood_dark", "stand/rail")
