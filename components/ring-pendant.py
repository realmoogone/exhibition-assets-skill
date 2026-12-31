import math
from exkit import *

META = dict(
    zh="环形吊灯", en="ring pendant light", category="lighting", mount="ceiling",
    tags=["环形灯", "圆环吊灯", "现代吊灯", "大堂", "中庭", "ring light", "chandelier"],
    locked="Rings hang level or tilted from thin cables; light strip faces inward.",
    params=dict(
        diameter=L(1200, 300, 6000, "最大环径", "largest ring"),
        rings=N(3, 1, 6, "环数", "rings"),
        drop=L(1800, 300, 9000, "吊高", "drop"),
        profile=L(40, 12, 150, "灯环断面", "ring profile"),
        tilt=N(12, 0, 40, "倾角", "tilt in degrees"),
        material=M("brass"),
    ),
    presets={"three-rings": {}, "single": dict(rings=1, tilt=0), "lobby": dict(diameter=3200, rings=5, drop=5000, profile=60), "black": dict(material="metal_black", tilt=25)},
)

def build(m, p):
    R = p.diameter/2; n = p.rings; q = p.profile; m.cyl(0, 0, -30, max(70, R*.16), 30, p.material, "canopy"); lo = -p.drop
    if n > 1 and R*(1-.17*(n-1)) < q*2: raise ValueError("ring profile too thick for this diameter")
    sz = max(0, p.drop-30-R*2*math.sin(math.radians(p.tilt))-q)
    if sz < 60: raise ValueError("drop too short for this diameter and tilt")
    for i in range(n):
        r = R*(1-.17*i); t = p.tilt*(-1)**i*(1-.1*i); zc = lo+q/2+R*math.sin(math.radians(p.tilt))+(sz*.55*i/max(1, n-1) if n > 1 else 0); k = Model(); N_ = 48 if r > 400 else 36; k.prism(circle(r, N_), -q/2, q/2, p.material, "ring", "xy", [circle(r-q*.4, N_)]); k.prism(circle(r-q*.41, N_), -q*.3, q*.3, "light", "strip", "xy", [circle(r-q*.55, N_)]); rot = 60*i; m.place(k, 0, 0, zc, rot, "rings", t); c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        for j in range(3): a = 2*math.pi*j/3+.3; x, y = (r-q*.2)*math.cos(a), (r-q*.2)*math.sin(a); y, z = y*c, y*s+q*.4; b = math.radians(rot); X, Y = x*math.cos(b)-y*math.sin(b), x*math.sin(b)+y*math.cos(b); m.rod((X, Y, zc+z), (X*.08, Y*.08, -28), 1.2, "metal", "cables/cable", 5)
