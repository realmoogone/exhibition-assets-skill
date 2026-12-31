import math
from exkit import *
META = dict(zh="木船", en="wooden boat", category="props", mount="floor", tags=["船", "木船", "渔船", "古船", "乌篷船", "boat", "sampan"], locked="Hull lines scale with length and beam.", params=dict(length=L(5000, 1500, 15000, "长", "length"), beam=L(1400, 500, 4000, "宽", "beam"), depth=L(550, 250, 1800, "型深", "hull depth"), sheer=L(350, 0, 1500, "首尾起翘", "sheer"), canopy=B(True, "船篷", "canopy"), thwarts=N(3, 0, 10, "横板数", "thwarts"), mast=L(0, 0, 9000, "桅高，0 为无", "mast height, 0 for none"), material=M("wood_dark")), presets={"canopy": {}, "rowing": dict(canopy=False, length=3500, beam=1200), "fishing": dict(canopy=False, mast=4500, length=7000, beam=2000, depth=800)})
def build(m, p):
    L, B_, D = p.length-6, p.beam-32, p.depth; n = 24; S = []; t = 35
    w = lambda u: max(.16, (1-abs(2*u-1)**2.6))**.75; k = lambda u: p.sheer*abs(2*u-1)**2.4
    def ring(u, o):
        x = (u-.5)*(L-2*o); a = B_/2*w(u)-o; b = a*.62; z0 = k(u)*.75+o; z1 = D+k(u); return x, a, b, z0, z1
    out = []; inn = []
    for i in range(n+1):
        u = i/n; x, a, b, z0, z1 = ring(u, 0); out.append([(x, -a, z1), (x, -(a+b)/2-a*.08, (z0+z1)/2), (x, -b, z0), (x, b, z0), (x, (a+b)/2+a*.08, (z0+z1)/2), (x, a, z1)]); x, a, b, z0, z1 = ring(u, t); inn.append([(x, a, z1), (x, (a+b)/2+a*.08, (z0+z1)/2), (x, b, z0), (x, -b, z0), (x, -(a+b)/2-a*.08, (z0+z1)/2), (x, -a, z1)])
    m.loft([o+i for o, i in zip(out, inn)], p.material, "hull/shell"); m.parts[-1].grain = (1, 0, 0)
    for e in (0, n):      # solid end boards close the bow and stern
        s = 1 if e else -1; O = [(y*.985, z) for _, y, z in out[e]]; m.prism(O, min(s*(L/2-3), s*(L/2-t*2)), max(s*(L/2-3), s*(L/2-t*2)), p.material, "hull/end-board", "yz"); m.parts[-1].grain = (0, 1, 0)
    for s in (-1, 1):      # rubbing strake, gunwale and two plank laps follow the sheer
        for a0, a1, h0, h1, name in ((-t-6, 16, -4, 22, "gunwale"), (-4, 13, -78, -50, "strake")): R = []; [R.append([(out[i][0][0], s*(-out[i][0][1]+y)-(0 if h0 > -10 else s*(B_/2*w(i/n)*.03)), out[i][0][2]+z) for y, z in ((a0, h0), (a1, h0), (a1, h1), (a0, h1))]) for i in range(n+1)]; m.loft(R if s < 0 else [r[::-1] for r in R], p.material, "hull/"+name); m.parts[-1].grain = (1, 0, 0)
        for y in (.30, .72): m.tube([(out[i][0][0], s*(-(out[i][1][1]*(1-c)+(out[i][0][1] if y > .5 else out[i][2][1])*c)), (out[i][1][2]*(1-c)+(out[i][0][2] if y > .5 else out[i][2][2])*c)) for i in range(n+1) for c in (abs(y-.5)*2,)], 5, p.material, "hull/lap", 6)
    F_ = [i for i in range(n+1) if .14 <= i/n <= .86]
    for y in (-1, 0, 1): R = [[(inn[i][0][0], a, z) for a, z in ((c-e, h), (c+e, h), (c+e, h+22), (c-e, h+22))] for i in F_ for e, h in ((inn[i][2][1]*.27, inn[i][2][2]+18),) for c in (y*inn[i][2][1]*.6,)]; m.loft(R, "wood", "floor/board"); m.parts[-1].grain = (1, 0, 0)
    for u in spread(p.thwarts+2, 0, 1)[1:-1]: m.box((u-.5)*L, 0, D*.62+k(u), 220, (B_*w(u)-2*t)*.8, 30, p.material, "thwarts/thwart")
    if p.canopy:
        R = B_*.47; q = [(R*math.cos(math.pi*j/16), D*.92+R*.95*math.sin(math.pi*j/16)) for j in range(17)]; q2 = [(a*.95, D*.92+(b-D*.92)*.95) for a, b in q]; m.prism(q+q2[::-1], -L*.18, L*.18, "bamboo", "canopy/mat", "yz"); [m.tube([(x, a*1.02, D*.92+(b-D*.92)*1.02) for a, b in q], 14, "wood", "canopy/hoop", 8) for x in (-L*.178, -L*.06, L*.06, L*.178)]; [m.rod((-L*.18, R*1.03*math.cos(e), D*.92+R*.98*math.sin(e)), (L*.18, R*1.03*math.cos(e), D*.92+R*.98*math.sin(e)), 9, "wood", "canopy/batten", 8) for e in (.5, 1.05, math.pi/2, math.pi-1.05, math.pi-.5)]
    if p.mast: m.rod((L*.1, 0, D*.1+30), (L*.1, 0, p.mast), 60, p.material, "mast", 16, 35); m.rod((L*.1, -B_*.9, p.mast*.85), (L*.1, B_*.9, p.mast*.85), 30, p.material, "yard", 12)
