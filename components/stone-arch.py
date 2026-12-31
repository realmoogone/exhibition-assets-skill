import math
from exkit import *

META = dict(
    zh="石拱门", en="stone arch", category="heritage", mount="floor",
    tags=["石拱门", "门洞", "城门", "拱券", "城墙", "arch", "gateway"],
    locked="Voussoirs are evenly divided.",
    params=dict(
        span=L(1800, 600, 6000, "净跨", "clear span"),
        springing=L(1500, 0, 5000, "起拱高", "springing height"),
        depth=L(600, 200, 3000, "厚", "depth"),
        ring=L(320, 100, 900, "拱圈厚", "ring thickness"),
        stones=N(13, 5, 31, "拱石数", "voussoirs"),
        wall=B(False, "上部墙体", "wall above"),
        material=M("stone"),
    ),
    presets={"free": {}, "city-gate": dict(wall=True, span=3200, springing=2200, depth=2000), "low": dict(springing=300, span=2600), "doorway": dict(span=1000, springing=1700, ring=220)},
)

def build(m, p):
    r = p.span/2; t = p.ring; n = p.stones | 1; g = 3/max(1, r)
    if p.springing:
        k = max(1, round(p.springing/350))
        for i in (-1, 1): [m.box(i*(r+t/2), 0, p.springing*j/k, t+(0 if j % 2 else 12), p.depth, p.springing/k, p.material, "piers/block") for j in range(k)]
    for j in range(n):
        a, b = math.pi*j/n+(g/2 if j else 0), math.pi*(j+1)/n-(g/2 if j < n-1 else 0); o = t+(60 if j == n//2 else 0)
        P = [((r+e)*math.cos(c), p.springing+(r+e)*math.sin(c)) for e, C in ((o, (a, (a+b)/2, b)), (0, (b, (a+b)/2, a))) for c in C]; m.prism(P, -p.depth/2-(20 if j == n//2 else 0), p.depth/2+(20 if j == n//2 else 0), p.material, "ring/stone", "xz")
    if p.wall:
        W = r+t+700; H = p.springing+r+t+800; R = r+t+61; A = [(R*math.cos(math.pi*k/24), p.springing+R*math.sin(math.pi*k/24)) for k in range(25)]
        m.prism([(R, 0), *([] if p.springing == 0 else [A[0]]), *A[1:-1], *([] if p.springing == 0 else [A[-1]]), (-R, 0), (-W, 0), (-W, H), (W, H), (W, 0)], -p.depth/2+30, p.depth/2-30, "brick", "wall", "xz")
        for x in spread(5, -W+W/5, W-W/5): m.box(x, 0, H, W/5, p.depth-60, 300, "brick", "wall/merlon")
