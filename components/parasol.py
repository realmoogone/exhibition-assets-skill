import math
from exkit import *
META = dict(zh="遮阳伞", en="parasol", category="outdoor", mount="floor", tags=["遮阳伞", "户外伞", "露营", "天幕", "parasol", "umbrella"], locked="Centre pole; ribs match the canopy sides.", params=dict(span=L(2700, 1200, 6000, "伞面跨度", "span"), height=L(2500, 1800, 4000, "总高", "overall height"), sides=N(8, 4, 12, "边数", "sides"), rise=L(450, 100, 1200, "伞面高差", "canopy rise"), valance=L(0, 0, 400, "垂边", "valance"), base=L(500, 300, 1000, "底座宽", "base size"), fabric=M("paper", "伞布", "canopy"), pole=M("wood", "伞杆", "pole")), presets={"round": {}, "square": dict(sides=4, span=3000), "market": dict(valance=200, fabric="red")})
def build(m, p):
    n = p.sides; R = p.span/2/math.cos(math.pi/n) if n == 4 else p.span/2; z1 = p.height-60; z0 = z1-p.rise; o = math.pi/n; q = lambda r, z: [(r*math.cos(o+2*math.pi*i/n), r*math.sin(o+2*math.pi*i/n), z) for i in range(n)]
    m.box(0, 0, 0, p.base, p.base, 60, "stone", "base"); m.cyl(0, 0, 60, 24, p.height-60, p.pole, "pole"); 
    m.loft([q(R, z0), q(R*.5, z0+p.rise*.58), q(40, z1), q(40, z1-6), q(R*.5-2, z0+p.rise*.58-7), q(R-4, z0-3)], p.fabric, "canopy", closed=True); m.parts[-1].crease = .9999
    for i in range(n): a = o+2*math.pi*i/n; c, s = math.cos(a), math.sin(a); m.tube([(30*c, 30*s, z1-45), (R*.5*c, R*.5*s, z0+p.rise*.58-45), (R*.97*c, R*.97*s, z0-16)], 8, p.pole, "ribs/rib", 8); m.rod((26*c, 26*s, z0-150), (R*.5*c, R*.5*s, z0+p.rise*.58-47), 7, p.pole, "ribs/strut", 8)
    if p.valance: m.loft([q(R, z0-p.valance), q(R, z0-3), q(R-4, z0-3), q(R-4, z0-p.valance)], p.fabric, "valance", closed=True)
