import math, random
from exkit import *
from exkit.forms import blob

META = dict(
    zh="盆景", en="bonsai", category="plant", mount="surface",
    tags=["盆景", "松树", "迎客松", "盆栽", "禅意", "中式", "bonsai", "pine"],
    locked="Pads sit on the branch ends.",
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
    g = random.Random(4); H, W = p.height, p.pot_width; z = min(H*.16, W*.22); q = lambda k, e: [(x, y, e) for x, y in rrect(W*k, W*.58*k, W*.08, 4)]; m.loft([q(.86, z*.12), q(1, z), q(.94, z), q(.82, z*.4)], p.pot, "pot/bowl"); [m.box(i*W*.32, j*W*.17, 0, W*.1, W*.08, z*.14, p.pot, "pot/foot") for i in (-1, 1) for j in (-1, 1)]; m.loft([q(.92, z*.86), q(.7, z*1.02)], "soil", "pot/soil")
    T = H-z; s = math.tan(math.radians(p.lean)); P = [(-W*.12, 0, z*.9), (-W*.12+T*.22*s, 0, z+T*.25), (-W*.12+T*.75*s, T*.03, z+T*.45), (-W*.12+T*.6*s, 0, z+T*.68), (-W*.12+T*.95*s, 0, z+T*.88)]; m.tube(P, T*.055, "wood_dark", "trunk", 10, r2=T*.018)
    for i in range(p.pads): t = 1 if i == 0 else .35+.6*(i-1)/max(1, p.pads-1); k = min(3, int(t*4)); f = t*4-k; b = tuple(P[k][j]+(P[k+1][j]-P[k][j])*f for j in range(3)); a = i*2.5; l = 0 if i == 0 else T*.3; e = (b[0]+l*math.cos(a), b[1]+l*math.sin(a)*.7, b[2]+T*.03); (l and m.rod(b, e, T*.016, "wood_dark", "branches/branch", 7, r2=T*.009)); R = T*(.17 if i == 0 else .19); blob(m, e[0], e[1], min(e[2]+T*.03, H-T*.075), R, R*.8, T*.065, g, .08, "leaf", "pads/pad", 1)
