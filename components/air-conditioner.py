import math
from exkit import *

META = dict(
    zh="空调", en="air conditioner", category="structure", mount="wall",
    tags=["空调", "壁挂空调", "室内机", "出风口", "电器", "air conditioner"],
    locked="Wall unit hangs at the mounting height.",
    params=dict(
        width=L(900, 600, 1300, "宽", "width"),
        height=L(2200, 0, 5000, "底边高度", "height of underside"),
        type=E("split", ["split", "outdoor", "cassette-panel"], "类型", "type"),
        material=M("white"),
    ),
    presets={"split": {}, "outdoor": dict(type="outdoor", height=0, width=850), "grille": dict(type="cassette-panel", height=2600, width=1000)},
)

def build(m, p):
    W, z = p.width, p.height
    if p.type == "split": m.prism([(0, z), (-150, z), (-205, z+50), (-215, z+260), (-190, z+300), (0, z+300)], -W/2, W/2, p.material, "body", "yz"); m.bar((-W*.46, -190, z+18), (W*.46, -190, z+18), 60, 6, p.material, "louvre", (0, -.6, .8)); [m.box(0, -100, z+300, W*.9, 4, 3, "dark", "vent")]; m.box(W*.38, -216, z+90, 60, 4, 20, "screen", "display")
    elif p.type == "outdoor":
        H = W*.75; m.box(0, -170, z+40, W, 320, H-40, p.material, "body"); r = H*.36; [m.box(i*W*.36, -170, z, 60, 340, 40, "dark", "feet") for i in (-1, 1)]; m.rod((-W*.14, -340, z+H*.52), (-W*.14, -330, z+H*.52), r, "dark", "fan/opening", 36); [m.tube([(-W*.14+q*r*math.cos(a), -344, z+H*.52+q*r*math.sin(a)) for a in (2*math.pi*i/36 for i in range(36))], 3, p.material, "fan/ring", 6, closed=True) for q in (.25, .5, .75, 1)]; [m.box(W*.37, -332, z+H*.2+i*30, W*.16, 5, 14, "dark", "vent") for i in range(8)]
    else: H = W*.32; m.prism([(-W/2, z), (W/2, z), (W/2, z+H), (-W/2, z+H)], -25, 0, p.material, "frame", "xz", [[(-W/2+25, z+25), (W/2-25, z+25), (W/2-25, z+H-25), (-W/2+25, z+H-25)]]); n = max(3, round((H-50)/28)); [m.bar((-W/2+25, -14, z+25+(H-50)*(i+.5)/n), (W/2-25, -14, z+25+(H-50)*(i+.5)/n), 20, 3, p.material, "blades/blade", (0, .6, .8)) for i in range(n)]
