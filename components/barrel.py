import math
from exkit import *
META = dict(zh="木桶", en="wooden barrel", category="props", mount="floor", tags=["木桶", "橡木桶", "酒桶", "啤酒桶", "barrel", "cask"], locked="Staves with iron hoops.", params=dict(diameter=L(600, 200, 1500, "最大直径", "belly diameter"), height=L(850, 200, 2000, "高", "height"), bulge=N(16, 0, 35, "鼓肚百分比", "bulge percent"), hoops=N(4, 2, 8, "箍数", "hoops"), lying=B(False, "横放带托架", "lying on a cradle"), material=M("wood")), presets={"standing": {}, "lying": dict(lying=True), "bucket": dict(bulge=0, height=400, diameter=380, hoops=2)})
def build(m, p):
    R, h = p.diameter/2, p.height; f = lambda z: R*(1-p.bulge/100*(2*z/h-1)**2); b = Model(); b.lathe([(f(h*k/12), h*k/12) for k in range(13)], 0, 0, p.material, "body", 32)
    for i in range(p.hoops):
        z = h*(.06+.88*i/(p.hoops-1)); w = min(18, h*.04); b.lathe([(f(z-w)+3, z-w), (f(z)+4, z), (f(z+w)+3, z+w)], 0, 0, "metal_black", "hoops/hoop", 32)
    for z in (h,): b.prism(circle(f(h), 32), h, h+14, p.material, "rim", "xy", [circle(f(h)-16, 32)])
    if not p.lying: m.place(b); return
    for q in b.parts: m.parts.append(q.moved(lambda v: (v[2]-h/2, v[1], -v[0]+R+94)))
    for x in (-h*.28, h*.28):
        r = f(h/2+x)+5; m.prism([(-R*.8, 0), (R*.8, 0), (R*.8, 90+R*.35)]+[(r*math.sin(t), R+94-r*math.cos(t)) for t in (math.radians(46-92*k/12) for k in range(13))]+[(-R*.8, 90+R*.35)], x-30, x+30, "wood_dark", "cradle/chock", "yz")
