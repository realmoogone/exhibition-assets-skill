from exkit import *

META = dict(
    zh="消防箱", en="fire hose cabinet", category="structure", mount="wall",
    tags=["消防箱", "消火栓", "灭火器", "安全出口", "消防", "fire hydrant", "extinguisher"],
    locked="Blank door; add your local signs.",
    params=dict(
        width=L(700, 400, 1200, "宽", "width"),
        height=L(1000, 500, 1900, "高", "height"),
        depth=L(200, 120, 400, "厚", "depth"),
        bottom=L(700, 0, 1500, "底边离地", "height of underside"),
        glass=B(True, "玻璃门", "glass door"),
        extinguishers=N(2, 0, 3, "灭火器", "extinguishers"),
        material=M("red"),
    ),
    presets={"hose": {}, "tall": dict(height=1800, bottom=100), "solid": dict(glass=False)},
)

def build(m, p):
    W, H, D, z = p.width, p.height, p.depth, p.bottom; t = 15; m.box(0, -7.5, z, W, 15, H, p.material, "case/back"); [m.box(i*(W/2-t/2), -D/2-7.5, z, t, D-15, H, p.material, "case/side") for i in (-1, 1)]; [m.box(0, -D/2-7.5, e, W-2*t, D-15, t, p.material, "case/shelf") for e in (z, z+H-t)]; m.prism([(-W/2, z), (W/2, z), (W/2, z+H), (-W/2, z+H)], -D-20, -D, p.material, "door/frame", "xz", [[(-W/2+60, z+60), (W/2-60, z+60), (W/2-60, z+H-60), (-W/2+60, z+H-60)]]); m.box(0, -D-10, z+60, W-120, 8, H-120, "glass" if p.glass else p.material, "door/panel"); m.box(W/2-30, -D-28, z+H*.45, 16, 16, 120, "metal", "door/handle"); r = min(W*.24, H*.2, 170)
    m.rod((-W*.1, -30, z+H-r-60), (-W*.1, -D*.7, z+H-r-60), r, "paper", "hose/reel", 32); m.rod((-W*.1, -20, z+H-r-60), (-W*.1, -D*.74, z+H-r-60), r*.25, "metal", "hose/hub", 20)
    for i in range(p.extinguishers): x = -W*.3+i*min(150, W*.25); h = min(420, H*.38); m.lathe([(50, z+t), (55, z+t+15), (55, z+t+h*.75), (30, z+t+h*.86), (14, z+t+h*.9), (14, z+t+h)], x, -D*.5, "red", "extinguishers/body", 20); m.box(x+20, -D*.5, z+t+h, 90, 16, 14, "dark", "extinguishers/lever")
