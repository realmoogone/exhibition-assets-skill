import math, random
from exkit import *
from exkit.forms import curve, leafy

META = dict(
    zh="盆景", en="bonsai", category="plant", mount="surface",
    tags=["盆景", "松树", "迎客松", "盆栽", "禅意", "中式", "bonsai", "pine"],
    locked="Gnarled trunk with surface roots; needle pads sit on the branch ends.",
    params=dict(
        height=L(600, 150, 3000, "总高", "overall height"),
        pot_width=L(480, 120, 2400, "盆宽", "pot width"),
        pads=N(5, 1, 9, "叶片层数", "foliage pads"),
        lean=N(25, 0, 45, "斜度", "lean"),
        pot=M("ceramic", "盆", "pot"),
    ),
    presets={"bonsai": {}, "upright": dict(lean=5, height=800), "wide": dict(pads=8, pot_width=900, height=750)},
)

def build(m, p):
    cos, sin, pi = math.cos, math.sin, math.pi; g = random.Random(4); H, W = p.height, p.pot_width; z = min(H*.16, W*.22); q = lambda k, e: [(x, y, e) for x, y in rrect(W*k, W*.58*k, W*.07*k, 5)]
    m.loft([q(.80, z*.13), q(.84, z*.16), q(.90, z*.45), q(.925, z*.84), q(1, z*.88), q(1, z), q(.93, z), q(.90, z*.84)], p.pot, "pot/bowl"); [m.box(i*W*.30, j*W*.16, 0, W*.11, W*.075, z*.15, p.pot, "pot/foot") for i in (-1, 1) for j in (-1, 1)]
    m.loft([q(.90, z*.80), q(.90, z*.88), q(.70, z*.97), q(.35, z*1.03)], "soil", "pot/soil")
    T = H-z; s = math.tan(math.radians(p.lean)); x0 = -W*.12; P = curve([(x0, 0, z*.86), (x0+T*.10*s-T*.01, 0, z+T*.14), (x0+T*.46*s+T*.015, T*.02, z+T*.30), (x0+T*.78*s, T*.035, z+T*.46), (x0+T*.66*s-T*.02, 0, z+T*.64), (x0+T*.82*s, -T*.01, z+T*.78), (x0+T*.98*s, 0, z+T*.88)], 4); r = T*.052
    n = len(P); rings = []
    for i, c in enumerate(P):      # gnarled trunk: the section swells and turns as it climbs
        t = i/(n-1); k = r*((1-t)**.8*.9+.13)*(1+.55*max(0, 1-t*7)); a, b = P[max(0, i-1)], P[min(n-1, i+1)]; d = tuple(b[j]-a[j] for j in range(3)); l = math.hypot(*d); d = tuple(v/l for v in d); u = (d[2], 0, -d[0]); l = math.hypot(*u); u = tuple(v/l for v in u); v = (d[1]*u[2]-d[2]*u[1], d[2]*u[0]-d[0]*u[2], d[0]*u[1]-d[1]*u[0])
        rings.append([tuple(c[j]+k*(1+.13*sin(3*e+t*9)+.07*sin(5*e-t*14))*(cos(e)*u[j]+sin(e)*v[j]) for j in range(3)) for e in (2*pi*w/14 for w in range(14))])
    m.loft(rings, "wood_dark", "trunk"); m.parts[-1].grain = (0, 0, 1)
    for i in range(5): a = 2*pi*i/5+.4; m.tube([(x0+r*.5*cos(a), r*.5*sin(a), z*1.02+r*.8), (x0+r*1.7*cos(a), r*1.7*sin(a), z*.99+r*.2), (x0+r*3*cos(a+.3), r*3*sin(a+.3), z*.93)], r*.42, "wood_dark", "roots/root", 8, r2=r*.12)
    Q = [leafy(g, T*.052, 26 if p.pads < 7 else 16, T*.030, "leaf") for _ in range(3)]; c = 0; [setattr(w.parts[0], "draw", False) for w in Q]
    for i in range(p.pads):
        t = 1 if i == 0 else .30+.58*(i-1)/max(1, p.pads-1); k = min(n-2, int(t*(n-1))); f = t*(n-1)-k; b = tuple(P[k][j]+(P[k+1][j]-P[k][j])*f for j in range(3)); a = (0, pi)[i % 2]+.55*sin(i*2.1); l = 0 if i == 0 else T*(.34-.16*t); e = (b[0]+l*cos(a), b[1]+l*sin(a)*.8, b[2]+T*.015); R = T*(.13 if i == 0 else .175-.05*t); zc = min(e[2]+T*.022, H-T*.078)
        if l: m.tube(curve([b, (b[0]+l*.45*cos(a), b[1]+l*.45*sin(a)*.8+l*.08, b[2]+T*.032), e, (e[0]+R*.4*cos(a), e[1]+R*.4*sin(a), e[2]+T*.018)], 3), T*.016, "wood_dark", "branches/branch", 8, r2=T*.006)
        S = [(R*(1.0-.8*u*u)*cos(w), R*.78*(1.0-.8*u*u)*sin(w), T*.045*u) for u in (0, .55) for w in (2*pi*j/12 for j in range(12))]; m.loft([[(e[0]+R*o*cos(w), e[1]+R*.78*o*sin(w), zc+T*h) for w in (2*pi*j/16 for j in range(16))] for o, h in ((.35, -.012), (.82, -.004), (.95, .010), (.82, .030), (.5, .046), (.12, .052))], "#33502a", "pads/core"); m.parts[-1].edge = 0
        for o, count, h in ((.90, 10, .006), (.55, 6, .034), (.05, 1, .046)):
            for j in range(count): w = 2*pi*j/count+i; m.place(Q[c % 3], e[0]+R*o*cos(w), e[1]+R*.78*o*sin(w), zc+T*h, g.uniform(0, 360), "pads"); c += 1
    top = m.bbox()[1][2]; k = (H-z)/(top-z)
    for w in m.parts: w.verts = [(x, y, z+(v-z)*k if v > z else v) for x, y, v in w.verts]; w.arcs = []
