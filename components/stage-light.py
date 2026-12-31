import math
from exkit import *

META = dict(
    zh="舞台灯", en="stage light", category="lighting", mount="floor",
    tags=["舞台灯", "聚光灯", "摄影灯", "影视灯", "电影灯", "摇头灯", "stage light", "spotlight"],
    locked="Lamp head aims with the tilt; barn doors follow the lens.",
    params=dict(
        height=L(1800, 500, 4000, "灯高", "lamp height"),
        diameter=L(260, 100, 800, "灯径", "lamp diameter"),
        tilt=N(15, -45, 90, "俯角（度）", "downward tilt"),
        doors=B(True, "遮光板", "barn doors"),
        stand=E("tripod", ["tripod", "floor"], "支架", "stand"),
        material=M("metal_black"),
    ),
    presets={"film": {}, "floor": dict(stand="floor", height=500, tilt=-30), "plain": dict(doors=False, tilt=30)},
)

def build(m, p):
    r = p.diameter/2; z = max(p.height, r*2.4) if p.stand == "tripod" else max(r*2.2, min(p.height, r*3)); L_ = r*2.2; q = Model()
    def ring(a, b, R0, mat, n, R1=None): k = Model(); k.lathe([(R0, 0), (R1 or R0, b-a)], mat=mat, name=n, n=32); q.place(k, 0, -a, 0, 0, None, 90)
    ring(-L_*.5, L_*.35, r*.82, p.material, "head"); ring(L_*.35, L_*.5, r, p.material, "bezel"); ring(L_*.5, L_*.505, r*.9, "light", "lens"); ring(-L_*.62, -L_*.5, r*.6, p.material, "cap", r*.8)
    if p.doors: a = L_*.5; [q.mesh(V, F, p.material, "doors/door") for s in range(4) for V, F in [(lambda c, d: ([(x*c-zv*d, y, x*d+zv*c) for x, y, zv in ((-r*.7, -a, r*.98), (r*.7, -a, r*.98), (r*1.1, -a-r*.95, r*1.55), (-r*1.1, -a-r*.95, r*1.55), (-r*.7, -a, r*1.02), (r*.7, -a, r*1.02), (r*1.1, -a-r*.95, r*1.59), (-r*1.1, -a-r*.95, r*1.59))], [(0, 1, 2), (0, 2, 3), (4, 6, 5), (4, 7, 6), (0, 5, 1), (0, 4, 5), (1, 6, 2), (1, 5, 6), (2, 7, 3), (2, 6, 7), (3, 4, 0), (3, 7, 4)]))((1, 0, -1, 0)[s], (0, 1, 0, -1)[s])]]
    m.place(q, 0, 0, z, 0, "lamp", p.tilt); [m.box(i*r*1.12, 0, z-r*1.35, r*.08, r*.25, r*1.45, p.material, "yoke/side") for i in (-1, 1)]; m.box(0, 0, z-r*1.43, r*2.32, r*.25, r*.08, p.material, "yoke/bottom"); [m.rod((i*r*.8, 0, z), (i*r*1.3, 0, z), r*.09, "metal", "yoke/knob", 12) for i in (-1, 1)]; t = z-r*1.43
    if p.stand == "floor": m.box(0, 0, 0, r*2, r*2, t, p.material, "base")
    else: m.cyl(0, 0, t*.25, 14, t*.75, "metal", "stand/column"); [(m.rod((0, 0, t*.6), (a*420, b*420, 0), 11, p.material, "stand/leg", 10), m.rod((0, 0, t*.28), (a*210, b*210, t*.3), 7, p.material, "stand/brace", 8)) for a, b in ((math.cos(e), math.sin(e)) for e in (math.pi/2, math.pi*7/6, math.pi*11/6))]
