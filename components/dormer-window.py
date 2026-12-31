import math
from exkit import *

META = dict(
    zh="老虎窗", en="dormer window", category="opening", mount="floor",
    tags=["老虎窗", "阁楼窗", "欧式", "屋顶窗", "街景", "立面", "dormer", "attic window"],
    locked="Pitched cheeks follow the roof angle; panes divide evenly.",
    params=dict(
        width=L(1200, 600, 3000, "宽", "width"),
        height=L(1300, 700, 2600, "墙高", "wall height"),
        depth=L(1100, 400, 3000, "进深", "depth"),
        roof=E("gable", ["gable", "arch", "shed"], "顶形", "roof shape"),
        columns=N(2, 1, 5, "窗列", "pane columns"),
        rows=N(3, 1, 6, "窗行", "pane rows"),
        material=M("white"),
        tile=M("tile", "屋面", "roof"),
    ),
    presets={"gable": {}, "arched": dict(roof="arch"), "shed": dict(roof="shed", width=1800, columns=3, rows=2)},
)

def build(m, p):
    W, H, D = p.width, p.height, p.depth; f = 90; m.prism([(-W/2, 0), (W/2, 0), (W/2, H), (-W/2, H)], -D/2, -D/2+f, p.material, "front/frame", "xz", [[(-W/2+f, f), (W/2-f, f), (W/2-f, H-f), (-W/2+f, H-f)]]); m.prism([(-W/2+f-5, f-5), (W/2-f+5, f-5), (W/2-f+5, H-f+5), (-W/2+f-5, H-f+5)], -D/2+38, -D/2+46, "glass", "front/glass", "xz")
    for x in spread(p.columns+1, -W/2+f, W/2-f)[1:-1]: m.box(x, -D/2+42, f, 36, 40, H-2*f, p.material, "front/bar")
    for z in spread(p.rows+1, f, H-f)[1:-1]: m.box(0, -D/2+42, z-14, W-2*f, 34, 28, p.material, "front/bar")
    for i in (-1, 1): m.box(i*(W/2-30), f/2, 0, 60, D-f, H, p.material, "cheeks/cheek")
    m.box(0, -D/2-35, 0, W+120, 70, 60, p.material, "front/sill"); o = 130
    if p.roof == "gable": m.prism([(-W/2, H), (W/2, H), (0, H+W*.38)], -D/2+10, D/2, p.material, "gable", "xz"); e = W/2+o; h = W*.38*e/(W/2); [m.prism([(0, H+W*.38), (i*e, H+W*.38-h), (i*e, H+W*.38-h+55), (0, H+W*.38+62)], -D/2-o, D/2, p.tile, "roof/slope", "xz") for i in (-1, 1)]; m.rod((0, -D/2-o, H+W*.38+58), (0, D/2, H+W*.38+58), 35, p.tile, "roof/ridge", 12)
    elif p.roof == "arch": C = lambda q, h: [(-q*math.cos(math.pi*j/24), H+h*math.sin(math.pi*j/24)) for j in range(25)]; m.prism(C(W/2, W*.3), -D/2+10, D/2, p.material, "gable", "xz"); m.prism(C(W/2+o, W*.3+75)+C(W/2, W*.3)[::-1], -D/2-o, D/2, p.tile, "roof/vault", "xz")
    else: m.prism([(-D/2-o, H), (D/2, H+D*.28), (D/2, H+D*.28+60), (-D/2-o, H+60)], -W/2-o, W/2+o, p.tile, "roof/slope", "yz"); [m.prism([(-D/2+f, H), (D/2, H), (D/2, H+D*.27)], i*(W/2-30)-30, i*(W/2-30)+30, p.material, "cheeks/upper", "yz") for i in (-1, 1)]
