import math
from exkit import *

META = dict(
    zh="扇谷风车", en="winnowing machine", category="props", mount="floor",
    tags=["风车", "扇谷机", "农具", "乡村", "民俗", "谷仓", "农耕", "winnower"],
    locked="Drum, hopper and chutes scale together; fan blades turn inside the drum.",
    params=dict(
        length=L(1700, 600, 3000, "长", "length"),
        height=L(1400, 500, 2500, "高", "height"),
        depth=L(480, 180, 1000, "深", "depth"),
        blades=N(6, 3, 8, "扇叶数", "blades"),
        material=M("wood"),
    ),
    presets={"full-size": {}, "model": dict(length=700, height=580, depth=200), "dark": dict(material="wood_dark")},
)

def build(m, p):
    L, H, D = p.length, p.height, p.depth; r = min(H*.32, L*.27); cx = L/2-r-L*.02; cz = H*.56; t = max(12, H*.018); s = max(30, H*.045)
    for y in (-1, 1): m.prism(circle(r, 32, cx, cz), y*(D/2-t/2)-t/2, y*(D/2-t/2)+t/2, p.material, "drum/side", "xz", [circle(r*.3, 20, cx, cz)]); m.box(-L*.2, y*(D/2-t/2), cz-r*.55, L*.6-r*.4, t, r*1.25, p.material, "body/side")
    O = [(cx+(r+t)*math.cos(a), cz+(r+t)*math.sin(a)) for a in (math.radians(-150+300*k/24) for k in range(25))]; I = [(cx+r*math.cos(a), cz+r*math.sin(a)) for a in (math.radians(-150+300*k/24) for k in range(25))]; m.prism(O+I[::-1], -D/2, D/2, p.material, "drum/rim", "xz")
    for i in range(p.blades): a = 2*math.pi*i/p.blades; m.bar((cx+r*.12*math.cos(a), 0, cz+r*.12*math.sin(a)), (cx+r*.86*math.cos(a), 0, cz+r*.86*math.sin(a)), D-4*t, t*.6, "wood_light", "fan/blade", (-math.sin(a), 0, math.cos(a)))
    m.rod((cx, -D/2-H*.09, cz), (cx, D/2+t, cz), H*.016, "wood_dark", "fan/shaft", 12); m.bar((cx, -D/2-H*.08, cz), (cx+r*.4, -D/2-H*.08, cz-r*.35), t, t*1.6, "wood_dark", "fan/crank"); m.rod((cx+r*.4, -D/2-H*.17, cz-r*.35), (cx+r*.4, -D/2-H*.07, cz-r*.35), H*.013, "wood_dark", "fan/handle", 10)
    hx = -L*.12; w0, w1 = L*.09, L*.2; z0, z1 = cz+r*.7, H; m.loft([[(hx+i*(a-q), j*(b-q), z) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, b, z, q in ((w0, D*.4, z0, 0), (w1, D*.5, z1, 0), (w1, D*.5, z1, t), (w0, D*.4, z0+t, t))], p.material, "hopper")
    m.box(-L*.2, 0, cz+r*.7-t, L*.6-r*.4, D-2*t, t, p.material, "body/top"); m.bar((-L*.12, -D/2-H*.14, cz-r*.98), (-L*.12, D*.3, cz-r*.5), L*.17, t, p.material, "chutes/grain", (0, 0, 1)); m.bar((-L*.36, -D/2-H*.1, cz-r*.95), (-L*.36, D*.3, cz-r*.5), L*.13, t, p.material, "chutes/chaff", (0, 0, 1))
    for x in (-L/2+s, cx-r*.55, cx+r*.72):
        for y in (-1, 1): m.box(x, y*(D/2+s*.35), 0, s, s*.7, cz+(0 if x > 0 else r*.7), "wood_dark", "frame/leg")
    for y in (-1, 1): m.box((cx+r*.72-L/2+s)/2, y*(D/2+s*.35), H*.16, cx+r*.72+L/2-s, s*.6, s, "wood_dark", "frame/rail")
