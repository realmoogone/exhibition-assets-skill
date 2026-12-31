import math
from exkit import *

META = dict(
    zh="水晶雨吊灯", en="crystal rain ceiling light", category="lighting", mount="ceiling",
    tags=["水晶吊灯", "雨帘灯", "大堂灯", "中庭", "酒店", "艺术装置", "crystal", "rain light"],
    locked="Strands hang on an even grid; their lengths draw a wave.",
    params=dict(
        length=L(2400, 500, 12000, "长", "length"),
        width=L(1200, 300, 6000, "宽", "width"),
        drop=L(1800, 300, 9000, "最大吊高", "longest drop"),
        pitch=L(200, 80, 600, "间距", "strand spacing"),
        shape=E("wave", ["wave", "cone", "flat"], "下沿形状", "lower outline"),
        drops=N(3, 1, 6, "每串珠数", "drops per strand"),
        material=M("metal", "天花板", "ceiling plate"),
    ),
    presets={"wave": {}, "cone": dict(shape="cone", length=2000, width=2000), "curtain": dict(shape="flat", width=300, length=3000, pitch=150), "lobby": dict(length=6000, width=2400, drop=5000, pitch=350)},
)

def build(m, p):
    L, W, D = p.length, p.width, p.drop; m.box(0, 0, -40, L, W, 40, p.material, "plate"); a, b = max(2, round((L-120)/p.pitch)+1), max(2, round((W-120)/p.pitch)+1)
    if a*b > 1200: raise ValueError(f"{a*b} strands; raise pitch or shrink the plate (limit 1200)")
    r = min(30, p.pitch*.13); q = Model(); q.lathe([(1, 0), (r, r*1.1), (r*.75, r*2), (1.5, r*3.4)], mat="glass", name="drop", n=6); X, Y = spread(a, -L/2+60, L/2-60), spread(b, -W/2+60, W/2-60)
    f = lambda x, y: {"wave": .72+.28*math.sin(2*math.pi*x/L+1.2)*math.cos(math.pi*y/W), "cone": max(.18, 1-.82*min(1, math.hypot(x/(L/2), y/(W/2)))), "flat": 1}[p.shape]; F = {(i, j): f(x, y) for i, x in enumerate(X) for j, y in enumerate(Y)}; k = (D-40-r*4)/max(F.values()); Z = {}
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            h = round(F[i, j]*k/20)*20 if F[i, j] < max(F.values()) else F[i, j]*k; h = max(r*4*p.drops, h); m.rod((x, y, -40-h), (x, y, -38), .8, "metal", "strands/wire", 3)
            for u in range(p.drops): m.place(q, x, y, -40-h-r*3.2+u*h*.32/max(1, p.drops-1)*(p.drops > 1), 0, "strands")
