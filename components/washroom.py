import math
from exkit import *

META = dict(
    zh="洗手台与马桶", en="washroom fittings", category="structure", mount="floor",
    tags=["马桶", "洗手盆", "卫生间", "洁具", "洗手台", "镜子", "toilet", "basin", "washroom"],
    locked="Generic ceramic shapes.",
    params=dict(
        type=E("toilet", ["toilet", "basin", "vanity"], "类型", "type"),
        basins=N(2, 1, 6, "台盆数", "basins"),
        length=L(1600, 500, 5000, "台长", "counter length"),
        mirror=B(True, "镜子", "mirror"),
        material=M("white"),
    ),
    presets={"toilet": dict(type="toilet"), "basin": dict(type="basin"), "vanity": dict(type="vanity"), "long-vanity": dict(type="vanity", basins=4, length=3600)},
)

def build(m, p):
    mt = p.material; e = lambda a, b, y, z, n=32: [(a*math.cos(2*math.pi*k/n), y+b*math.sin(2*math.pi*k/n), z) for k in range(n)]
    if p.type == "toilet":
        m.loft([e(115, 230, 20, 0), e(120, 235, 10, 120), e(180, 260, -40, 330), e(190, 270, -45, 395), e(135, 200, -55, 395), e(90, 120, -40, 230)], mt, "pan"); m.loft([e(192, 272, -45, 398), e(192, 272, -45, 425)], mt, "lid"); m.prism(rrect(390, 170, 30, 4, 0, 300), 395, 770, mt, "cistern/tank"); m.prism(rrect(405, 185, 30, 4, 0, 300), 770, 800, mt, "cistern/lid"); m.cyl(0, 300, 800, 25, 6, "metal", "cistern/button"); m.box(0, 270, 0, 200, 160, 395, mt, "pan back")
    elif p.type == "basin": m.loft([e(90, 80, 60, 0), e(75, 70, 60, 500), e(110, 100, 40, 680)], mt, "pedestal"); m.loft([e(120, 110, 30, 680), e(270, 220, 0, 800), e(280, 230, 0, 850), e(235, 185, -15, 850), e(120, 90, -10, 740)], mt, "bowl"); m.tube([(0, 200, 850), (0, 200, 960), (0, 150, 985), (0, 90, 965)], 13, "metal", "tap"); p.mirror and m.box(0, 245, 1100, 600, 20, 900, "glass", "mirror")
    else:
        W, D = p.length, 520; w = W/p.basins; r = min(210, w*.36); m.box(0, 0, 780, W, D, 60, "stone", "counter"); [m.box(i*(W/2-60), 0, 0, 50, D-60, 780, "dark", "frame") for i in (-1, 1)]
        for i in range(p.basins): x = -W/2+w*(i+.5); m.lathe([(r*.55, 840), (r*.95, 900), (r, 960), (r*.93, 960), (r*.88, 905), (r*.4, 856)], x, -30, mt, "basins/bowl", 32); m.tube([(x, 205, 840), (x, 205, 1080), (x, 160, 1105), (x, 90, 1090)], 12, "metal", "basins/tap")
        if p.mirror: m.box(0, D/2-10, 1150, W, 20, 850, "glass", "mirror")
