import math, random
from exkit import *

META = dict(
    zh="沙盘", en="model table", category="display", mount="floor",
    tags=["沙盘", "模型台", "城市模型", "地形", "数字沙盘", "规划馆", "sand table", "model"],
    locked="Blocks or terrain come from the seed.",
    params=dict(
        length=L(4000, 1000, 12000, "长", "length"),
        width=L(2500, 800, 9000, "宽", "width"),
        height=L(700, 250, 1100, "台高", "table height"),
        content=E("city", ["city", "terrain", "blank"], "内容", "content"),
        glass=L(0, 0, 900, "玻璃围挡高，0 为无", "glass guard height"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("dark"),
    ),
    presets={"city": {}, "terrain": dict(content="terrain"), "guarded": dict(glass=300, length=6000, width=4000), "blank": dict(content="blank")},
)

def build(m, p):
    W, D, H = p.length, p.width, p.height; g = random.Random(p.seed); m.box(0, 0, 0, W-200, D-200, 100, "metal_black", "plinth"); m.box(0, 0, 100, W, D, H-100, p.material, "body"); m.prism([(-W/2, -D/2), (W/2, -D/2), (W/2, D/2), (-W/2, D/2)], H, H+50, p.material, "rim", "xy", [[(-W/2+60, -D/2+60), (W/2-60, -D/2+60), (W/2-60, D/2-60), (-W/2+60, D/2-60)]]); a, b = W-130, D-130
    if p.content == "city":
        nx, ny = max(3, min(16, round(a/330))), max(2, min(12, round(b/330)))
        for i in range(nx):
            for j in range(ny):
                x, y = -a/2+a*(i+.5)/nx, -b/2+b*(j+.5)/ny; c = math.exp(-((x/a)**2+(y/b)**2)*7); w, d = a/nx*.66, b/ny*.66
                if g.random() < .16: m.box(x, y, H, w, d, 6, "leaf", "city/park"); continue
                h = 30+g.uniform(.2, 1)*260*c
                if g.random() < .4: m.box(x-w*.27, y, H, w*.42, d, h, "white", "city/block"); m.box(x+w*.27, y, H, w*.42, d, h*g.uniform(.4, .9), "white", "city/block")
                else: m.box(x, y, H, w, d, h*.7, "white", "city/block"); m.box(x, y, H+h*.7, w*.6, d*.6, h*.5, "white", "city/block")
    elif p.content == "terrain":
        n = 6; K = [(g.uniform(-.28, .28), g.uniform(-.22, .22), g.uniform(.5, 1)) for _ in range(3)]
        for l in range(n):
            t = l/n
            for u, v, s in (K if l else [(0, 0, 0)]):
                if not l: P = rrect(a-10, b-10, 60, 4)
                else:
                    q = s*(1-t)*.42
                    if q < .05: continue
                    P = [(u*a+max(-1, min(1, math.cos(e)))*q*a*(1+.14*math.sin(3*e+u*9)), v*b+math.sin(e)*q*b*(1+.12*math.cos(4*e+v*9))) for e in (2*math.pi*k/36 for k in range(36))]; P = [(max(-a/2+4, min(a/2-4, x)), max(-b/2+4, min(b/2-4, y))) for x, y in P]
                m.prism(P, H+(t*220 if l else 0), H+t*220+220/n, "white", "terrain/layer")
    if p.glass: [m.box(x, y, H+50, w, d, p.glass, "glass", "guard/pane") for x, y, w, d in ((0, -D/2+20, W-40, 10), (0, D/2-20, W-40, 10), (-W/2+20, 0, 10, D-60), (W/2-20, 0, 10, D-60))]
