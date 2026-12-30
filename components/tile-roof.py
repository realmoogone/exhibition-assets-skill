import math
from exkit import *
META = dict(zh="瓦屋顶", en="tiled roof", category="heritage", mount="surface", tags=["屋顶", "瓦", "屋檐", "坡屋顶", "中式屋顶", "古建", "tile roof"], locked="Round tile ridges at an even pitch.", params=dict(length=L(3000, 400, 12000, "长", "length"), span=L(1600, 400, 8000, "进深", "span"), pitch=N(30, 10, 50, "坡度（度）", "pitch in degrees"), style=E("gable", ["gable", "shed"], "形式：双坡、单坡", "form: gable or shed"), tile=L(200, 100, 400, "瓦垄间距", "tile row spacing"), overhang=L(0, 0, 800, "椽头挑出", "rafter overhang"), ridge_ends=B(True, "脊端起翘", "upturned ridge ends"), material=M("tile")), presets={"gable": {}, "eave": dict(style="shed", span=900, overhang=300), "wall-coping": dict(span=600, tile=160)})
def build(m, p):
    a = math.radians(p.pitch); L = p.length; n = max(2, round(L/p.tile)); s = p.span/2 if p.style == "gable" else p.span; t = 45; z0 = 90 if p.overhang else 0; top = z0+s*math.tan(a)+t/math.cos(a)
    sides = (-1, 1) if p.style == "gable" else (-1,); y0 = 0 if p.style == "gable" else p.span/2
    for k in sides:
        e = y0+k*s; b = s*math.tan(a); q = t/math.cos(a)
        with m.group("slope"):
            m.prism([(y0, z0+b), (y0, z0+b+q), (e, z0+q), (e, z0)], -L/2, L/2, p.material, "deck", "yz")
            for x in spread(n+1, -L/2+30, L/2-30): m.tube([(x, y0, z0+b+q), (x, e+k*15, z0+q-15*math.tan(a))], min(32, p.tile*.22), p.material, "ridge-tile", 8); m.rod((x, e+k*8, z0+q-6), (x, e+k*22, z0+q-6), min(38, p.tile*.26), p.material, "cap", 12)
            if p.overhang:
                for x in spread(max(2, round(L/300)), -L/2+60, L/2-60): m.box(x, e-k*p.overhang/2, 0, 60, p.overhang, 60, "wood_dark", "rafter")
                m.box(0, e-k*(p.overhang/2+0), 60, L, p.overhang, 30, "wood_dark", "board")
    h = max(60, s*.07); y = y0 if p.style == "gable" else y0-40; m.box(0, y, top-30, L, 90, 30+h, p.material, "ridge/body"); m.rod((-L/2, y, top+h), (L/2, y, top+h), 45, p.material, "ridge/cap", 16)
    if p.ridge_ends:
        u = min(500, L*.12)
        for i in (-1, 1): m.tube([(i*(L/2-u), y, top+h+20), (i*(L/2-u*.4), y, top+h+u*.12), (i*L/2, y, top+h+u*.35), (i*(L/2+u*.25), y, top+h+u*.75)], 45, p.material, "ridge/end", 12, r2=14)
