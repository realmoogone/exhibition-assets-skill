import math
from exkit import *

META = dict(
    zh="石灯笼", en="stone lantern", category="heritage", mount="floor",
    tags=["石灯", "石灯笼", "日式", "枯山水", "庭院", "禅意", "stone lantern", "garden"],
    locked="Parts keep their proportions.",
    params=dict(
        height=L(1500, 400, 3500, "高", "height"),
        sides=N(6, 4, 8, "边数", "sides"),
        light=B(True, "灯光", "light"),
        material=M("stone"),
    ),
    presets={"hexagonal": {}, "square": dict(sides=4), "small": dict(height=600), "dark": dict(light=False, sides=8)},
)

def build(m, p):
    h = p.height; n = p.sides; q = lambda r, z: [(r*h*math.cos(math.pi/n+2*math.pi*i/n), r*h*math.sin(math.pi/n+2*math.pi*i/n), z*h) for i in range(n)]
    m.loft([q(.2, 0), q(.2, .06), q(.13, .12)], p.material, "base"); m.lathe([(h*.075, h*.12), (h*.07, h*.3), (h*.082, h*.32), (h*.07, h*.34), (h*.07, h*.5)], mat=p.material, name="post"); m.loft([q(.09, .5), q(.18, .56), q(.18, .6)], p.material, "table")
    for a in q(.125, .6): m.rod(a, (a[0], a[1], h*.76), h*.018, p.material, "firebox/post", 8)
    m.loft([q(.14, .6), q(.14, .62)], p.material, "firebox/sill"); m.loft([q(.14, .74), q(.14, .76)], p.material, "firebox/head")
    if p.light: m.loft([q(.1, .62), q(.1, .74)], "light", "firebox/light")
    m.loft([q(.26, .76), q(.25, .8), q(.1, .88), q(.05, .89)], p.material, "roof"); m.lathe([(h*.04, h*.89), (h*.055, h*.92), (h*.04, h*.96), (1, h)], mat=p.material, name="finial")
