import math
from exkit import *

META = dict(
    zh="石膏几何体", en="plaster drawing solids", category="props", mount="floor",
    tags=["石膏", "几何体", "画室", "素描", "美术", "静物", "圆锥", "正方体", "plaster", "geometry"],
    locked="True cone, cube, sphere, cylinder and prisms at one scale.",
    params=dict(
        size=L(250, 60, 2000, "单件尺寸", "solid size"),
        pieces=N(5, 1, 7, "件数", "pieces"),
        material=M("white"),
    ),
    presets={"studio": {}, "single": dict(pieces=1), "giant": dict(size=1200, pieces=4, material="concrete")},
)

def build(m, p):
    s = p.size; K = [lambda q: q.box(0, 0, 0, s*.72, s*.72, s*.72, p.material, "cube"), lambda q: q.lathe([(s*.42, 0), (.5, s*1.15)], mat=p.material, name="cone", n=32), lambda q: q.lathe([(max(.5, s*.36*math.sin(math.pi*i/14)), s*.36*(1-math.cos(math.pi*i/14))) for i in range(15)], mat=p.material, name="sphere", n=28), lambda q: q.cyl(0, 0, 0, s*.32, s, p.material, "cylinder", n=32), lambda q: q.prism(circle(s*.36, 6), 0, s*1.1, p.material, "hexagon prism"), lambda q: q.loft([[(s*.45*i, s*.45*j, 0) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(.5*i, .5*j, s) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]], p.material, "pyramid"), lambda q: (q.lathe([(s*.34, 0), (.5, s*.95)], mat=p.material, name="cone", n=32), q.rod((-s*.5, 0, s*.38), (s*.5, 0, s*.38), s*.15, p.material, "cross cylinder", 28))]
    for i in range(p.pieces): q = Model(); K[i](q); m.place(q, (i-(p.pieces-1)/2)*s*.92, (s*.42 if i % 2 else -s*.1) if p.pieces > 1 else 0, 0, (20, 0, 0, 0, 12, 35, 25)[i], "solids")
