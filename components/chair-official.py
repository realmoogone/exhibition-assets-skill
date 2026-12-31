import math
from exkit import *

META = dict(
    zh="官帽椅", en="chinese official chair", category="seating", mount="floor",
    tags=["官帽椅", "太师椅", "圈椅", "中式椅", "明式", "新中式", "chinese chair", "ming"],
    locked="Joinery is simplified; seat frame 40 mm.",
    params=dict(
        width=L(600, 450, 800, "宽", "width"),
        depth=L(480, 380, 650, "深", "depth"),
        seat=L(480, 380, 560, "座高", "seat height"),
        back=L(600, 250, 850, "靠背高", "back height"),
        type=E("yoke", ["yoke", "round", "side"], "形制：官帽、圈椅、靠背椅", "form"),
        cushion=B(False, "坐垫", "cushion"),
        material=M("wood_dark"),
    ),
    presets={"yoke": {}, "round": dict(type="round", back=420), "side": dict(type="side", width=500), "cushion": dict(cushion=True, material="wood")},
)

def build(m, p):
    W, D, S, B = p.width, p.depth, p.seat, p.back; r = 16; x, y = W/2-r-6, D/2-r-6; m.box(0, 0, S-40, W, D, 40, p.material, "seat/frame"); m.box(0, 0, S, W-110, D-110, 4, "bamboo", "seat/panel")
    [m.rod((i*(x+8), j*(y+8), 0), (i*x, j*y, S-40), r, p.material, "legs/leg") for i in (-1, 1) for j in (-1, 1)]; [m.bar((-x, j*y, z), (x, j*y, z), 18, 28, p.material, "legs/stretcher") for j, z in ((-1, S*.16), (1, S*.3))]; [m.bar((i*x, -y, S*.23), (i*x, y, S*.23), 18, 28, p.material, "legs/stretcher") for i in (-1, 1)]; m.box(0, -y, S-110, 2*x-2*r, 10, 70, p.material, "seat/apron")
    if p.cushion: m.cushion(0, 0, S+4, W-70, D-70, 35, "fabric_warm", "cushion", 15)
    if p.type == "round":
        h = S+B*.62; A = [(x*1.05*math.cos(a), y*.1+y*1.0*math.sin(a), h+(B*.38)*max(0, math.sin(a))**1.5) for a in (math.pi*(-.02+1.04*i/20) for i in range(21))]; m.tube([(x*1.12, -y*.85, h-20)]+A+[(-x*1.12, -y*.85, h-20)], 15, p.material, "back/hoop", 12); top = (y*1.1, h+B*.38)
        for i in (-1, 1): m.rod((i*x, -y, S), (i*x*1.09, -y*.6, h-14), 13, p.material, "arms/post", r2=12); m.rod((i*x, y*.95, S), (i*x*.72, y*.82, h+B*.2), 14, p.material, "back/post")
    else:
        e = 0 if p.type == "side" else 1; yb = y+B*.1
        for i in (-1, 1): m.tube([(i*x, y, S), (i*x, y+B*.02, S+B*.5), (i*x, yb, S+B-14)], r-1, p.material, "back/post")
        o = 55 if e else 30; m.tube([(-x-o, yb+4, S+B-22), (-x*.5, yb, S+B-14), (0, yb, S+B-2), (x*.5, yb, S+B-14), (x+o, yb+4, S+B-22)], 16, p.material, "back/yoke"); top = (yb, S+B-14)
        if e: [(m.tube([(i*x, y+B*.01, S+B*.42), (i*(x+8), 0, S+B*.4), (i*(x+4), -y-20, S+B*.36)], 13, p.material, "arms/arm"), m.rod((i*x, -y, S), (i*(x+4), -y, S+B*.365), 13, p.material, "arms/post"), m.rod((i*x, -y*.1, S), (i*(x+7), -y*.1, S+B*.4), 9, p.material, "arms/spindle")) for i in (-1, 1)]
    w = W*.13; m.ribbon([(y+6, S), (y-B*.03, S+B*.2), (y+B*.05, S+B*.55), (top[0], top[1]-6)], [(y+18, S), (y-B*.03+12, S+B*.2), (y+B*.05+12, S+B*.55), (top[0]+12, top[1]-6)], -w, w, p.material, "back/splat", "yz")
