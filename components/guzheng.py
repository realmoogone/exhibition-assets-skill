from exkit import *

META = dict(
    zh="古筝", en="guzheng zither", category="instrument", mount="floor",
    tags=["古筝", "古琴", "乐器", "民乐", "弦乐", "guzheng", "zither"],
    locked="Bridges run on a diagonal; strings follow the count.",
    params=dict(
        length=L(1630, 700, 2500, "琴长", "length"),
        width=L(340, 150, 600, "琴宽", "width"),
        strings=N(21, 5, 25, "弦数", "strings"),
        stand=L(620, 0, 900, "架高，0 为无", "stand height, 0 for none"),
        material=M("wood_dark"),
    ),
    presets={"guzheng": {}, "guqin": dict(length=1250, width=190, strings=7, stand=680), "flat": dict(stand=0)},
)

def build(m, p):
    W, D, z = p.length, p.width, p.stand; Y = lambda t: D/2*(1-.08*t); arc = lambda y: 45*(1-(2*y/D)**2)
    m.loft([[(x, y, z+20) for y in (-D/2, D/2)][:1]+[(x, D/2, z+20)]+[(x, D/2-D*k/8, z+70+arc(D/2-D*k/8)) for k in range(9)] for x in (-W/2, W/2)], p.material, "body")
    for x in (-W/2+60, W/2-60): m.box(x, 0, z, 60, D*.8, 20, p.material, "feet"); m.loft([[(x+a, D/2*.94-D*.94*k/8, z+68+b+arc(D/2*.94-D*.94*k/8)) for k in range(9)]+[(x+a, D/2*.94-D*.94*k/8, z+60+arc(D/2*.94-D*.94*k/8)) for k in range(8, -1, -1)] for a, b in ((-10, 18), (10, 18))], "wood_light", "saddles/saddle")
    for i in range(p.strings):
        y = -D*.42+D*.84*i/max(1, p.strings-1); x = -W*.3+W*.55*i/max(1, p.strings-1); t = z+70+arc(y); m.rod((-W/2+60, y, t+15), (x, y, t+48), .8, "metal", "strings/string", 6); m.rod((x, y, t+48), (W/2-60, y, t+15), .8, "metal", "strings/string", 6)
        if p.strings > 9: m.prism([(y-14*D/340, t-3), (y+14*D/340*.55, t-3), (y+3, t+46), (y-3, t+46)] if D/p.strings > 40 else [(y-5, t-3), (y+5, t-3), (y+2, t+47), (y-2, t+47)], x-10, x+10, "bamboo", "bridges/bridge", "yz")
    if z:
        for x in (-W*.36, W*.36):
            for s in (-1, 1): m.bar((x, s*D*.42, 0), (x, -s*D*.42, z), 40, 26, "wood", "stand/leg", (1, 0, 0)) if s > 0 else m.bar((x+30, s*D*.42, 0), (x+30, -s*D*.42, z), 40, 26, "wood", "stand/leg", (1, 0, 0))
        m.rod((-W*.36, 0, z*.5), (W*.36, 0, z*.5), 12, "wood", "stand/rail")
