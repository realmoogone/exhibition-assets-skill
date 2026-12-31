import math, random
from exkit import *

META = dict(
    zh="麻袋", en="sack", category="props", mount="floor",
    tags=["麻袋", "粮食", "码头", "仓库", "货物", "sack", "bag"],
    locked="Stacks in a pyramid; each sack is slightly different by seed.",
    params=dict(
        width=L(800, 200, 1500, "袋长", "sack length"),
        depth=L(450, 120, 900, "袋宽", "sack width"),
        height=L(230, 60, 500, "袋厚", "sack thickness"),
        base=N(1, 1, 6, "底层数量", "sacks in bottom row"),
        layers=N(1, 1, 6, "层数", "layers"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("fabric_warm"),
    ),
    presets={"single": {}, "pile": dict(base=4, layers=3), "row": dict(base=5), "small": dict(width=400, depth=260, height=140, base=3, layers=2)},
)

def build(m, p):
    g = random.Random(p.seed); W, D, H = p.width, p.depth, p.height
    for l in range(min(p.layers, p.base)):
        for i in range(p.base-l):
            y = (i-(p.base-l-1)/2)*D*1.02; z = l*H*.86; x = g.uniform(-.05, .05)*W; R = []
            for t, s in ((-.5, .5), (-.47, .85), (-.3, 1), (0, 1.02+g.uniform(-.03, .03)), (.3, 1), (.47, .85), (.5, .5)): h = H*(.35+.65*(1-(2*abs(t))**4)); R.append([(x+t*W, y+a*D*s/2, z+max(0, H/2+b*h/2-(H-h)/2*(1 if b < 0 else 0)*.9)) for a, b in ((math.cos(q), math.sin(q)) for q in (2*math.pi*k/14 for k in range(14)))])
            lo = min(v[2] for r in R for v in r); m.loft([[(a, b, max(z, c-lo+z)) for a, b, c in r] for r in R], p.material, "sacks/sack"); [m.box(x+s*W*.52, y, z+H*.36, W*.05, D*.42, H*.16, p.material, "sacks/seam") for s in (-1, 1)]
