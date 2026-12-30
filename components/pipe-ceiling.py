import math
from exkit import *
META = dict(zh="工业管道吊顶", en="exposed services ceiling", category="ceiling", mount="ceiling", tags=["管道吊顶", "工业风", "风管", "loft", "水管", "桥架", "exposed ceiling", "duct", "pipe"], locked="Services run parallel in layers so nothing collides.", params=dict(length=L(6000, 1500, 20000, "长", "length"), width=L(3600, 1200, 12000, "宽", "width"), drop=L(900, 400, 2500, "最低点下沉", "drop to lowest point"), ducts=N(1, 0, 4, "风管数", "ducts"), duct=L(350, 150, 800, "风管直径", "duct diameter"), pipes=N(5, 0, 16, "水管数", "pipes"), trays=N(1, 0, 4, "桥架数", "cable trays"), branches=N(3, 0, 12, "横向支管数", "cross branches"), material=M("metal_black", "管道", "pipes"), duct_material=M("metal", "风管", "ducts")), presets={"loft": {}, "dense": dict(ducts=2, pipes=10, trays=2, branches=6, width=4800), "pipes-only": dict(ducts=0, trays=0, pipes=8), "black": dict(duct_material="metal_black")})
def build(m, p):
    L, D = p.length, p.duct; pp = 110; need = p.ducts*(D+120)+p.pipes*pp+p.trays*320
    if not need: raise ValueError("choose at least one duct, pipe or tray")
    if need > p.width: raise ValueError(f"services need {need:.0f} mm; increase width or reduce counts")
    if p.drop < D+230 and p.ducts: raise ValueError("drop must exceed duct diameter by 230")
    g = (p.width-need)/(p.ducts+p.pipes+p.trays); x = -p.width/2; z = -p.drop+60; items = [("d", D+120)]*p.ducts+[("t", 320)]*p.trays+[("p", pp)]*p.pipes; items = items[::2]+items[1::2][::-1]; PX = []
    for k, w in items:
        c = x+(w+g)/2; x += w+g
        if k == "d":
            n = max(1, round(L/1200)); m.rod((c, -L/2, z+D/2), (c, L/2, z+D/2), D/2, p.duct_material, "ducts/duct", 24)
            for y in spread(n+1, -L/2+20, L/2-20): m.rod((c, y-15, z+D/2), (c, y+15, z+D/2), D/2+14, p.duct_material, "ducts/flange", 24)
        elif k == "t": m.prism([(c-150, z+70), (c-150, z), (c+150, z), (c+150, z+70), (c+140, z+70), (c+140, z+10), (c-140, z+10), (c-140, z+70)], -L/2, L/2, p.duct_material, "trays/tray", "xz")
        else:
            r = (22, 32, 45)[len(PX) % 3]; PX.append(c); m.rod((c, -L/2, z+r), (c, L/2, z+r), r, p.material, "pipes/pipe", 16)
            for y in spread(max(2, round(L/2000)), -L/2+400+130*(len(PX) % 3), L/2-400): m.rod((c, y-30, z+r), (c, y+30, z+r), r*1.3, p.material, "pipes/coupling", 16)
    t = z+max(D if p.ducts else 0, 95)+45; b = min(t, -90)
    for i, y in enumerate(spread(p.branches, -L/2+500, L/2-500) if p.branches else []): m.rod((-p.width/2, y, b), (p.width/2, y, b), 20, p.material, "branches/branch", 12); [m.rod((q, y, b), (q, y, z+30), 14, p.material, "branches/drop", 10) for q in PX[i % 3::3]]
    for y in spread(max(2, math.ceil(L/2000)+1), -L/2+250, L/2-250):
        m.box(0, y, z-40, p.width, 41, 40, "metal", "hangers/strut"); [m.cyl(s*(p.width/2-20), y, z, 6, -z, "metal", "hangers/rod", n=8) for s in (-1, 1)]
