import math
from exkit import *

META = dict(
    zh="水车", en="water wheel", category="props", mount="floor",
    tags=["水车", "磨坊", "农具", "水利", "风车", "乡村", "water wheel"],
    locked="Paddles and spokes share the same axle.",
    params=dict(
        diameter=L(3000, 600, 9000, "直径", "diameter"),
        width=L(600, 150, 2000, "轮宽", "wheel width"),
        paddles=N(16, 6, 40, "叶板数", "paddles"),
        spokes=N(8, 4, 16, "辐条数", "spokes"),
        frame=B(True, "支架", "frame"),
        material=M("wood_dark"),
    ),
    presets={"mill": {}, "small": dict(diameter=1000, width=250), "wide": dict(width=1200, paddles=24), "wheel-only": dict(frame=False)},
)

def build(m, p):
    R, W = p.diameter/2, p.width; z = R+(R*.12 if p.frame else 0); t = max(20, R*.04)
    for y in (-W/2+t, W/2-t):
        for q in (R*.93, R*.68): O = circle(q, 48, 0, z); I = circle(q-R*.07, 48, 0, z); m.prism(O, y-t/2, y+t/2, p.material, "wheel/rim", "xz", [I])
        for i in range(p.spokes): a = 2*math.pi*i/p.spokes+.1; m.bar((R*.08*math.cos(a), y, z+R*.08*math.sin(a)), (R*.88*math.cos(a), y, z+R*.88*math.sin(a)), t, t, p.material, "wheel/spoke", (0, 1, 0))
    for i in range(p.paddles): a = 2*math.pi*i/p.paddles; c, s = math.cos(a), math.sin(a); m.bar((R*.64*c, 0, z+R*.64*s), (R*c, 0, z+R*s), t*.5, W-3.2*t, p.material, "wheel/paddle", (0, 1, 0))
    A = W/2+(R*.35 if p.frame else t); m.rod((0, -A, z), (0, A, z), R*.07, p.material, "axle", 16)
    if p.frame:
        for y in (-W/2-R*.16, W/2+R*.16): [m.bar((i*R*.55, y, 0), (i*R*.03, y+0, z-R*.05), t*2, t*2, p.material, "frame/leg", (0, 1, 0)) for i in (-1, 1)]; m.bar((-R*.42, y, z*.25), (R*.42, y, z*.25), t*1.5, t*1.5, p.material, "frame/tie")
