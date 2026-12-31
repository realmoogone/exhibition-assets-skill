import math
from exkit import *
from exkit.forms import exact

META = dict(
    zh="壳体椅", en="shell chair", category="seating", mount="floor",
    tags=["椅子", "洽谈椅", "塑料椅", "休闲椅", "餐椅", "会议椅", "shell chair"],
    locked="Generic one-piece shell, not a copy of a named design.",
    params=dict(
        width=L(480, 350, 700, "宽", "width"),
        seat=L(450, 300, 800, "座高", "seat height"),
        back=L(380, 200, 800, "靠背高", "back height"),
        arms=B(False, "扶手翼", "raised sides"),
        base=E("wood", ["wood", "wire", "sled", "pedestal", "star"], "椅脚", "base"),
        pad=B(False, "坐垫", "seat pad"),
        shell=M("white", "壳体", "shell"),
        material=M("wood", "椅脚材质", "base material"),
    ),
    presets={"wood": {}, "wire": dict(base="wire", material="metal_black"), "sled": dict(base="sled", material="metal"), "pedestal": dict(base="pedestal", arms=True, material="white"), "bar": dict(seat=750, back=220, base="wire", material="metal_black"), "armchair": dict(arms=True, pad=True, shell="dark"), "meeting": dict(base="star", material="metal", arms=True)},
)

def build(m, p):
    W, S, B = p.width, p.seat, p.back; D = W*.95; t = 9; prof = [(-D*.48, -18), (-D*.4, 0), (-D*.15, -12), (D*.12, -16), (D*.3, 6), (D*.4, B*.3), (D*.45, B*.65), (D*.5, B)]; n = 10; R = []; K = len(prof)-1
    for j in range(n+1):
        u = -1+2*j/n; ring = []
        for i, (y, z) in enumerate(prof):
            f = i/K; w = W/2*(.86+.14*math.sin(math.pi*min(1, f*1.4)))*(1 if f < .75 else 1-.3*(f-.75)/.25); lift = u**4*((70 if 2 <= i <= 5 else 25) if not p.arms else (190 if 2 <= i <= 5 else 70)); wrap = -u*u*(35 if i >= 5 else 0)*(2.2 if p.arms else 1); ring.append((u*w, y+wrap, S+z+lift*(1 if i < 6 else .2)-(abs(u)**3*B*.12 if i == K else 0)))
        R.append(ring)
    N_ = []
    for ring in R: P = [(x, y, z) for x, y, z in ring]; N_.append(P+[(x, y+t*(1 if i > 4 else .3), z-t*(1 if i <= 4 else .25)) for i, (x, y, z) in enumerate(P)][::-1])
    m.loft(N_, p.shell, "shell"); exact(m); a = S-30; mt = p.material
    if p.pad: m.cushion(0, -D*.06, S-14, W*.74, D*.6, 32, "fabric", "pad", 14)
    if p.base in ("wood", "wire"):
        r = 14 if p.base == "wood" else 7
        for i in (-1, 1):
            for y0, y1 in ((-D*.45, -D*.2), (D*.45, D*.2)): m.rod((i*W*.45, y0, 0), (i*W*.24, y1, a), r*.75, mt, "base/leg", 12, r2=r)
            m.rod((i*W*.24, -D*.2, a), (i*W*.24, D*.2, a), 8, "metal_black", "base/rail")
        for y in (-1, 1): m.rod((-W*.24, y*D*.2, a), (W*.24, y*D*.2, a), 8, "metal_black", "base/rail")
        if S > 600 or p.base == "wire": z = S*.32; k = z/a; X, Y = W*(.45-.21*k), D*(.45-.25*k); [m.rod(u, v, 6, mt, "base/brace") for u, v in (((-X, -Y, z), (X, -Y, z)), ((-X, Y, z), (X, Y, z)), ((-X, -Y, z), (-X, Y, z)), ((X, -Y, z), (X, Y, z)))]
    elif p.base == "sled": [m.tube([(i*W*.24, D*.2, a), (i*W*.44, D*.42, 6.5), (i*W*.44, -D*.42, 6.5), (i*W*.24, -D*.2, a)], 8, mt, "base/sled", 10) for i in (-1, 1)]; [m.rod((-W*.24, y*D*.2, a), (W*.24, y*D*.2, a), 8, mt, "base/rail") for y in (-1, 1)]
    elif p.base == "pedestal": m.lathe([(W*.5, 0), (W*.48, 10), (W*.16, 40), (W*.06, S*.35), (W*.07, S*.7), (W*.2, S-24)], mat=mt, name="base/pedestal", n=36)
    else: m.cyl(0, 0, 60, 24, S-90, mt, "base/column"); m.box(0, 0, S-36, W*.4, W*.4, 12, mt, "base/plate"); [(m.bar((0, 0, 75), (W*.55*math.cos(e), W*.55*math.sin(e), 58), 36, 24, mt, "base/arm"), m.lathe([(18, 0), (26, 20), (22, 48)], W*.53*math.cos(e), W*.53*math.sin(e), "dark", "base/castor", 14)) for e in (2*math.pi*i/5+.3 for i in range(5))]
