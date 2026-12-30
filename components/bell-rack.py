import math
from exkit import *
META = dict(zh="编钟架", en="chime bell rack", category="props", mount="floor", tags=["编钟", "乐器", "古代乐器", "钟", "bianzhong", "chime bells"], locked="Bells shrink evenly along each tier. A generic prop, not a copy of an excavated set.", params=dict(tiers=N(2, 1, 4, "层数", "tiers"), bells=N(7, 2, 20, "每层钟数", "bells per tier"), length=L(3200, 800, 10000, "长", "length"), tier_height=L(800, 350, 1500, "层高", "tier height"), bell=L(420, 100, 1000, "最大钟高", "largest bell height"), taper=N(50, 30, 100, "最小钟百分比", "smallest bell percent"), material=M("wood_dark", "架", "rack"), bronze=M("brass", "钟", "bells")), presets={"two-tier": {}, "single": dict(tiers=1, bells=5, length=2200), "grand": dict(tiers=3, bells=12, length=7000, tier_height=950)})
def build(m, p):
    H = p.bell; k = p.taper/100; s = p.length/p.bells
    if H*1.12 > p.tier_height-60: raise ValueError("bells are too tall for tier_height")
    if H*.75 > s: raise ValueError("bells overlap; increase length or reduce bells")
    top = p.tiers*p.tier_height
    for i in (-1, 1): m.box(i*(p.length/2+60), 0, 0, 200, 600, 100, "stone", "rack/foot"); m.box(i*(p.length/2+60), 0, 100, 110, 110, top+20, p.material, "rack/post")
    for t in range(p.tiers):
        z = (t+1)*p.tier_height; m.box(0, 0, z, p.length+300, 90, 110, p.material, "rack/beam")
        for i in range(p.bells):
            q = (H*(1-(1-k)*i/(p.bells-1)))*(1-.12*t); x = -p.length/2+(i+.5)*s; rx, ry = q*.36, q*.27; zz = z-q*1.1; e = lambda f, b: [(x+rx*f*math.cos(a), ry*f*math.sin(a), b) for a in (2*math.pi*j/24 for j in range(24))]
            m.loft([e(1, zz), e(.97, zz+q*.25), e(.8, zz+q*.8), e(.76, zz+q*.8)], p.bronze, f"tier-{t+1}/bell"); m.cyl(x, 0, zz+q*.8, q*.05, q*.3, p.bronze, f"tier-{t+1}/shank", n=12)
    m.info["bells"] = p.tiers*p.bells
