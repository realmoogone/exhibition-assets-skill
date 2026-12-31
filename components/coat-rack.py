import math
from exkit import *

META = dict(
    zh="衣帽架与雨伞架", en="coat and umbrella stand", category="storage", mount="floor",
    tags=["衣帽架", "雨伞架", "挂衣架", "玄关", "寄存", "coat rack", "umbrella stand"],
    locked="Hooks are evenly spaced.",
    params=dict(
        type=E("tree", ["tree", "rail", "umbrella"], "类型", "type"),
        height=L(1700, 400, 2200, "高", "height"),
        width=L(900, 200, 2400, "宽", "width"),
        hooks=N(8, 0, 24, "挂钩数", "hooks"),
        umbrellas=N(3, 0, 8, "雨伞数", "umbrellas"),
        material=M("metal_black"),
    ),
    presets={"tree": {}, "rail": dict(type="rail"), "umbrella": dict(type="umbrella", height=550, width=300)},
)

def build(m, p):
    H, W = p.height, p.width
    def umb(x, y, z, a): m.rod((x, y, z), (x+a*60, y, z+620), 14, "dark", "umbrellas/canopy", 8, r2=28); m.tube([(x+a*60, y, z+620), (x+a*75, y, z+780), (x+a*75+18, y, z+820), (x+a*75+48, y, z+815), (x+a*75+58, y, z+775)], 7, "wood", "umbrellas/handle", 8)
    if p.type == "tree":
        m.rod((0, 0, 20), (0, 0, H), 18, p.material, "post"); m.lathe([(170, 0), (170, 10), (24, 26)], mat=p.material, name="base", n=36); [m.tube([(0, 0, H*(.97 if i % 2 else .84)-60), (110*math.cos(a), 110*math.sin(a), H*(.97 if i % 2 else .84)-20), (140*math.cos(a), 140*math.sin(a), H*(.97 if i % 2 else .84)+40)], 8, p.material, "hooks/hook", 8) for i, a in enumerate(2*math.pi*i/max(1, p.hooks) for i in range(p.hooks))]
        m.tube([(200*math.cos(a), 200*math.sin(a), H*.33) for a in (2*math.pi*i/32 for i in range(32))], 6, p.material, "ring", 8, closed=True); [m.rod((0, 0, H*.33), (200*math.cos(a), 200*math.sin(a), H*.33), 5, p.material, "ring/spoke", 8) for a in (.5, .5+math.pi*2/3, .5+math.pi*4/3)]; [umb(170*math.cos(a)*1.0, 170*math.sin(a), 12, .1) for a in (2*math.pi*(i+.5)/max(1, p.umbrellas) for i in range(p.umbrellas))] if H > 1200 else None
    elif p.type == "rail":
        [(m.rod((i*(W/2-20), 0, 30), (i*(W/2-20), 0, H), 14, p.material, "frame/post"), m.box(i*(W/2-20), 0, 0, 30, 450, 30, p.material, "frame/foot")) for i in (-1, 1)]; m.rod((-W/2-40, 0, H), (W/2+40, 0, H), 14, p.material, "frame/rail"); m.box(0, 0, 90, W-70, 380, 18, "wood", "frame/shelf"); [(m.tube([(x, 0, H-40), (x, 0, H+16), (x, 18, H+24), (x, 28, H+4)], 3, "metal", "hangers/hook", 6), m.prism([(0, H-40), (-200, H-120), (-200, H-138), (0, H-62), (200, H-138), (200, H-120)], x-6, x+6, "wood", "hangers/bar", "yz")) for x in spread(max(1, p.hooks), -W*.4, W*.4)[:p.hooks]]
    else: r = W/2; m.loft([[(q*math.cos(2*math.pi*k/36), q*math.sin(2*math.pi*k/36), z) for k in range(36)] for q, z in ((r, 0), (r, H), (r-6, H), (r-6, 8), (1, 8))]+[], p.material, "bin"); [umb(r*.5*math.cos(a), r*.5*math.sin(a), 10, .5*math.cos(a)) for a in (2*math.pi*(i+.5)/max(1, p.umbrellas) for i in range(p.umbrellas))]
