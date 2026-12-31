import math
from exkit import *

META = dict(
    zh="电机", en="electric motor", category="props", mount="surface",
    tags=["电机", "马达", "机械", "转子", "工业", "发电机", "motor"],
    locked="Cooling fins are evenly spaced.",
    params=dict(
        diameter=L(300, 80, 1500, "机座直径", "frame diameter"),
        length=L(420, 120, 2500, "机身长", "body length"),
        fins=N(24, 0, 60, "散热筋数", "fins"),
        cutaway=B(False, "露出转子", "show rotor"),
        material=M("#3f5f78"),
    ),
    presets={"motor": {}, "cutaway": dict(cutaway=True), "large": dict(diameter=900, length=1300, fins=36)},
)

def build(m, p):
    r, L_ = p.diameter/2, p.length; z = r*1.15; X = lambda a, b, q, mat, n, s=32: m.rod((a, 0, z), (b, 0, z), q, mat, n, s)
    if p.cutaway:
        O = circle(r*.9, 33, 0, z, 90, 360); m.prism(O+circle(r*.72, 33, 0, z, 90, 360)[::-1], -L_/2, L_/2, p.material, "stator", "yz"); X(-L_*.42, L_*.42, r*.5, "metal", "rotor/core")
        for i in range(12): a = 2*math.pi*i/12; y, h = r*.52*math.cos(a), z+r*.52*math.sin(a); m.rod((-L_*.45, y, h), (L_*.45, y, h), r*.05, "brass", "rotor/bar", 8)
        X(L_*.42, L_*.5, r*.3, "brass", "rotor/ring")
    else:
        X(-L_/2, L_/2, r*.88, p.material, "frame")
        for i in range(p.fins):
            a = 2*math.pi*(i+.5)/p.fins
            if math.sin(a) > -.75: c, s = math.cos(a), math.sin(a); m.bar((-L_*.47, r*.92*c, z+r*.92*s), (L_*.47, r*.92*c, z+r*.92*s), r*.03, r*.16, p.material, "fins/fin", (0, c, s))
        X(-L_/2-r*.12, -L_/2, r, p.material, "ends/drive"); X(L_/2, L_/2+r*.5, r*.96, p.material, "ends/fan"); m.box(0, 0, z+r*.8, L_*.36, r*.7, r*.42, p.material, "terminal box")
    X(-L_/2-r*.75, -L_/2+5, r*.16, "metal", "shaft", 20)
    for i in (-1, 1): m.box(0, i*r*.72, 0, L_*.8, r*.5, r*.14, p.material, "feet/pad"); m.box(0, i*r*.66, r*.14, L_*.7, r*.14, r*.56, p.material, "feet/web")
