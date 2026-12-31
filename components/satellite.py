from exkit import *

META = dict(
    zh="卫星", en="satellite", category="props", mount="floor",
    tags=["卫星", "航天", "太空", "科技", "科普", "satellite", "space"],
    locked="Generic form; panels mirror each other.",
    params=dict(
        size=L(800, 200, 3000, "星体边长", "body size"),
        panels=N(3, 1, 6, "单侧帆板数", "panels per side"),
        dish=B(True, "天线", "dish antenna"),
        height=L(1600, 0, 6000, "离地高", "centre height"),
        stand=B(True, "支架", "stand"),
    ),
    presets={"display": {}, "small": dict(size=300, height=700, panels=2), "long": dict(panels=5), "no-dish": dict(dish=False)},
)

def build(m, p):
    s = p.size; z = max(p.height, s*1.05); m.loft([[(x, y, h) for x, y in circle(s*.55, 8, 0, 0, 22.5, 382.5)] for h in (z-s*.6, z+s*.6)], "brass", "body"); m.cyl(0, 0, z+s*.6, s*.3, s*.12, "metal", "collar")
    for i in (-1, 1):
        m.rod((i*s*.48, 0, z), (i*(s*.7), 0, z), s*.03, "metal", "arrays/arm")
        for k in range(p.panels): x = i*(s*.7+s*.92*(k+.5)); m.box(x, 0, z-s*.45, s*.88, s*.03, s*.9, "screen", "arrays/panel"); [m.box(x+s*.22*j, -s*.018, z-s*.45, s*.008, s*.006, s*.9, "metal", "arrays/line") for j in (-1, 0, 1)]; m.box(i*(s*.7+s*.92*k)+0, 0, z-s*.02, s*.05, s*.05, s*.04, "metal", "arrays/hinge")
    if p.dish: q = Model(); O = [(s*.42*t, s*.2*t*t) for t in (.05, .3, .55, .8, 1)]; q.lathe(O+[(r, h+s*.02) for r, h in O[::-1]], mat="white", name="dish", n=32); q.rod((0, 0, 0), (0, 0, s*.3), s*.015, "metal", "feed", 8); q.cyl(0, 0, s*.28, s*.05, s*.05, "metal", "horn"); m.rod((0, -s*.5, z), (0, -s*.62, z), s*.05, "metal", "antenna/boom"); m.place(q, 0, -s*.6, z, 0, "antenna", 90)
    if p.stand: m.cyl(0, 0, 0, s*.5, 20, "metal_black", "stand/base"); m.cyl(0, 0, 20, s*.05, z-s*.6-20, "metal_black", "stand/post")
    else: m.info["floating"] = True
