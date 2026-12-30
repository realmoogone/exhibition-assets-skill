import math
from exkit import *
META = dict(zh="木船", en="wooden boat", category="props", mount="floor", tags=["船", "木船", "渔船", "古船", "乌篷船", "boat", "sampan"], locked="Hull lines scale with length and beam.", params=dict(length=L(5000, 1500, 15000, "长", "length"), beam=L(1400, 500, 4000, "宽", "beam"), depth=L(550, 250, 1800, "型深", "hull depth"), sheer=L(350, 0, 1500, "首尾起翘", "sheer"), canopy=B(True, "船篷", "canopy"), thwarts=N(3, 0, 10, "横板数", "thwarts"), mast=L(0, 0, 9000, "桅高，0 为无", "mast height, 0 for none"), material=M("wood_dark")), presets={"canopy": {}, "rowing": dict(canopy=False, length=3500, beam=1200), "fishing": dict(canopy=False, mast=4500, length=7000, beam=2000, depth=800)})
def build(m, p):
    L, B_, D = p.length, p.beam, p.depth; n = 16; S = []; t = 35
    w = lambda u: max(.16, (1-abs(2*u-1)**2.6))**.75; k = lambda u: p.sheer*abs(2*u-1)**2.4
    def ring(u, o):
        x = (u-.5)*(L-2*o); a = B_/2*w(u)-o; b = a*.62; z0 = k(u)*.75+o; z1 = D+k(u); return x, a, b, z0, z1
    out = []; inn = []
    for i in range(n+1):
        u = i/n; x, a, b, z0, z1 = ring(u, 0); out.append([(x, -a, z1), (x, -(a+b)/2-a*.08, (z0+z1)/2), (x, -b, z0), (x, b, z0), (x, (a+b)/2+a*.08, (z0+z1)/2), (x, a, z1)]); x, a, b, z0, z1 = ring(u, t); inn.append([(x, a, z1), (x, (a+b)/2+a*.08, (z0+z1)/2), (x, b, z0), (x, -b, z0), (x, -(a+b)/2-a*.08, (z0+z1)/2), (x, -a, z1)])
    m.loft([o+i for o, i in zip(out, inn)], p.material, "hull")
    for u in spread(p.thwarts+2, 0, 1)[1:-1]: m.box((u-.5)*L, 0, D*.62+k(u), 220, (B_*w(u)-2*t)*.8, 30, p.material, "thwarts/thwart")
    if p.canopy:
        R = B_*.47; q = [(R*math.cos(math.pi*j/16), D*.92+R*.95*math.sin(math.pi*j/16)) for j in range(17)]; q2 = [(a*.95, D*.92+(b-D*.92)*.95) for a, b in q]; m.prism(q+q2[::-1], -L*.18, L*.18, "bamboo", "canopy", "yz")
    if p.mast: m.rod((L*.1, 0, D*.1+30), (L*.1, 0, p.mast), 60, p.material, "mast", 16, 35); m.rod((L*.1, -B_*.9, p.mast*.85), (L*.1, B_*.9, p.mast*.85), 30, p.material, "yard", 12)
