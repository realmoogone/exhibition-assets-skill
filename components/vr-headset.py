import math
from exkit import *

META = dict(
    zh="VR 头显", en="VR headset", category="media", mount="surface",
    tags=["VR", "眼镜", "头显", "虚拟现实", "增强现实", "互动", "headset", "goggles"],
    locked="Generic visor with no brand; optional display head.",
    params=dict(
        width=L(190, 120, 800, "宽", "width"),
        strap=B(True, "头带", "strap"),
        controllers=B(False, "手柄", "controllers"),
        stand=B(True, "展示架", "stand"),
        material=M("white"),
    ),
    presets={"stand": {}, "controllers": dict(controllers=True), "loose": dict(stand=False)},
)

def build(m, p):
    w = p.width; z = w*1.25 if p.stand else 0; h = w*.52
    V = [[(x*w, -w*.2-y*w, z+e*h) for x, y in ((-.5, 0), (-.46, .14), (-.3, .23), (0, .26), (.3, .23), (.46, .14), (.5, 0), (.36, -.04), (.12, -.02), (-.12, -.02), (-.36, -.04))][::-1] for e in (0, .12, .88, 1)]; c = lambda ring, k: [(v[0]*k, v[1]*k+(-w*.2)*(1-k), v[2]) for v in ring]
    m.loft([c(V[0], .92), V[1], V[2], c(V[3], .92)], p.material, "visor"); m.loft([[(x*w, -w*.2-y*w-w*.008, z+e*h) for x, y in ((-.44, .155), (-.3, .23), (0, .262), (.3, .23), (.44, .155), (.3, .18), (0, .2), (-.3, .18))] for e in (.2, .8)], "screen", "front"); m.loft([[(x*w, -w*.16+y*w, z+e*h) for x, y in ((-.4, 0), (.4, 0), (.36, .1), (.12, .07), (-.12, .07), (-.36, .1))] for e in (.08, .92)], "dark", "cushion")
    if p.strap: P = [(w*.5*math.cos(a), -w*.16+w*.98*math.sin(a)) for a in (math.pi*k/20 for k in range(21))]; Q = [(x*.96, -w*.16+(y+w*.16)*.975) for x, y in P]; m.ribbon(P, Q, z+h*.36, z+h*.64, "fabric", "strap/band"); m.ribbon([(-w*.22+w*1.0*t, z+h*.9+w*.26*math.sin(math.pi*min(1, t*1.02))) for t in (k/16 for k in range(17))], [(-w*.22+w*1.0*t, z+h*.9+w*.26*math.sin(math.pi*min(1, t*1.02))-w*.02) for t in (k/16 for k in range(17))], -w*.06, w*.06, "fabric", "strap/top", "yz")
    if p.stand: m.cyl(0, w*.25, 0, w*.55, w*.05, "dark", "stand/base"); m.cyl(0, w*.25, w*.05, w*.05, z-w*.05, "dark", "stand/post"); m.lathe([(w*.12, z-w*.05), (w*.3, z+w*.1), (w*.34, z+h*.6), (w*.3, z+h*1.0), (w*.15, z+h*1.25), (1, z+h*1.32)], 0, w*.25, "dark", "stand/head", 28)
    if p.controllers:
        for i in (-1, 1): x = i*w*1.1; m.tube([(x, 0, w*.04), (x, w*.3, w*.05), (x, w*.5, w*.1)], w*.04, p.material, "controllers/grip", 12); m.tube([(x+w*.16*math.cos(a), w*.58+w*.16*math.sin(a), w*.12) for a in (2*math.pi*k/20 for k in range(20))], w*.02, p.material, "controllers/ring", 8, closed=True)
