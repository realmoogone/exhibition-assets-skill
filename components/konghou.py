import math
from exkit import *

META = dict(
    zh="箜篌 / 竖琴", en="bow harp", category="instrument", mount="floor",
    tags=["箜篌", "竖琴", "古代乐器", "弹拨乐器", "敦煌", "harp"],
    locked="Bow, neck and strings keep one curve at any size.",
    params=dict(
        height=L(1300, 300, 3000, "高", "height"),
        strings=N(14, 5, 30, "弦数", "strings"),
        base=B(True, "底座", "stand"),
        material=M("red"),
    ),
    presets={"display": {}, "loose": dict(base=False, strings=9, material="wood"), "giant": dict(height=2600, strings=22)},
)

def build(m, p):
    b = p.height*.06 if p.base else 0; H = p.height-b; W = H*.62; P = [(-W*.34+W*.02*0, 0)]; C = [(W*(-.42+.98*(1-math.cos(t))*.55), 0, b+H*(.06+.9*math.sin(t)**.9)) for t in (math.pi/2*k/14 for k in range(15))]; C += [(W*.62, 0, b+H*.985), (W*.68, 0, b+H*.93)]; m.tube(C, H*.02, p.material, "neck", 12, r2=H*.012)
    m.loft([[(x, y*d, b+H*z) for y in (-1, 1) for _ in (0,)]+[(x, y*d*.6, b+H*z+H*t) for y in (1, -1)] for x, z, d, t in ((-W*.5, 0, H*.03, H*.09/H*1), (-W*.2, 0, H*.055, .13), (W*.25, .015, H*.05, .1), (W*.62, .05, H*.025, .04))], p.material, "soundbox")
    for i in range(p.strings): t = (i+1)/(p.strings+1); x = -W*.4+W*.98*t; k = next(j for j in range(1, len(C)) if C[j][0] >= x); e = (x-C[k-1][0])/max(1e-6, C[k][0]-C[k-1][0]); u = (x, 0, C[k-1][2]+(C[k][2]-C[k-1][2])*e); z = b+H*(.1-.05*t); m.rod((x, 0, z), (u[0], 0, u[2]), max(.8, H*.0011), "brass", "strings/string", 5); m.rod((u[0], -H*.035, u[2]), (u[0], H*.02, u[2]), H*.005, "wood_dark", "pegs/peg", 6)
    if p.base: m.box(-W*.0, 0, 0, W*1.1, H*.24, b*.5, "wood_dark", "stand/plate"); m.box(0, 0, b*.5, W*.8, H*.14, b*.5+H*.005, "wood_dark", "stand/block")
