import math
from exkit import *

META = dict(
    zh="城门楼", en="city gate", category="heritage", mount="floor",
    tags=["城门", "城楼", "城墙", "关隘", "古城", "门楼", "垛口", "city gate", "rampart"],
    locked="Wall leans in slightly; arch is a true half circle. Tower is the timber hall.",
    params=dict(
        length=L(14000, 4000, 40000, "墙长", "wall length"),
        height=L(5000, 2400, 12000, "墙高", "wall height"),
        depth=L(7000, 2000, 14000, "墙厚", "wall depth"),
        opening=L(3200, 1200, 8000, "门洞宽", "gate width"),
        tower=B(True, "城楼", "tower"),
        merlons=B(True, "垛口", "battlements"),
        material=M("grey"),
    ),
    presets={"with-tower": {}, "wall-only": dict(tower=False), "stage-set": dict(length=8000, height=3200, depth=2400, opening=2000, tower=False)},
)

def build(m, p):
    L, H, D, w = p.length/2, p.height, p.depth/2, p.opening/2; sp = H*.62-w
    if sp < 200: raise ValueError("gate too wide for this wall height")
    if L-w < 1000: raise ValueError("wall too short for this gate")
    O = [(-L, 0), (-w, 0)]+[(-w*math.cos(math.pi*k/20), sp+w*math.sin(math.pi*k/20)) for k in range(21)]+[(w, 0), (L, 0), (L, H), (-L, H)]; m.prism(O, -D, D, p.material, "wall", "xz")
    R = lambda q, n: [(q*math.cos(math.pi*k/n), sp+q*math.sin(math.pi*k/n)) for k in range(n+1)]; m.prism(R(w+350, 20)+R(w+2, 20)[::-1], -D-60, -D, "stone", "arch/ring", "xz"); m.box(0, -D-40, sp+w+520, w*1.3, 80, w*.36, "white", "plaque"); m.box(0, 0, H, 2*L+160, 2*D+160, 120, "stone", "string course")
    z = H+120
    if p.merlons:
        for y in (-1, 1): m.box(0, y*(D-150), z, 2*L, 300, 500, p.material, "battlement/parapet"); [m.box(x, y*(D-150), z+500, 700, 300, 550, p.material, "battlement/merlon") for x in spread(max(2, round(2*L/1300)), -L+350, L-350)]
    if p.tower:
        n = 5 if L > 6500 else 3; b = min(3000, (2*L-2600)/(n+.2)); d = min(4800, 2*D-1800)
        if b < 1800 or d < 2400: raise ValueError("wall too small to carry the tower; turn tower off")
        m.place(m.sub("hall", bays=n, bay=b, depth=d, base=0, height=max(2400, b*1.05)), 0, 0, z, 0, "tower")
