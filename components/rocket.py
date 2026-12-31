import math
from exkit import *

META = dict(
    zh="火箭", en="rocket", category="props", mount="floor",
    tags=["火箭", "航天", "太空", "科普", "导弹", "发射", "rocket", "space"],
    locked="Generic staged form, not a scale model of a real vehicle.",
    params=dict(
        height=L(4000, 300, 15000, "高", "height"),
        stages=N(2, 1, 4, "级数", "stages"),
        boosters=N(4, 0, 6, "助推器数", "boosters"),
        fins=N(4, 0, 6, "尾翼数", "fins"),
        stand=B(True, "展台", "stand"),
        material=M("white"),
    ),
    presets={"boosters": {}, "classic": dict(boosters=0, fins=3, stages=1), "tall": dict(stages=3, height=9000), "model": dict(height=600)},
)

def build(m, p):
    z = p.height*.05 if p.stand else 0; H = p.height-z; r = H*.055; m.cyl(0, 0, 0, r*(4.5 if p.boosters else 3.2), z*.5, "dark", "stand/disc", n=48) if p.stand else None; m.cyl(0, 0, z*.5, r*.6, z*.5+H*.02, "metal", "stand/pin") if p.stand else None; Z = z+H*.03; m.lathe([(r*.75, z), (r*.45, Z)], mat="metal", name="engine/nozzle", n=24) if not p.stand else m.lathe([(r*.8, z), (r*.62, Z)], mat="metal", name="engine/nozzle", n=24); t = H*.76/p.stages
    for i in range(p.stages):
        q = r*(1-.13*i); a = Z+t*i; m.cyl(0, 0, a, q, t*.93, p.material, "stages/stage", n=36); m.cyl(0, 0, a+t*.93, q, t*.07, "dark", "stages/ring", r2=r*(1-.13*(i+1)) if i < p.stages-1 else q, n=36); m.cyl(0, 0, a+t*.45, q*1.01, t*.05, "red", "stages/band", n=36)
    a = Z+t*p.stages; q = r*(1-.13*(p.stages-1)); E_ = z+H; m.lathe([(q, a), (q*.93, a+(E_-a)*.35), (q*.6, a+(E_-a)*.72), (q*.2, a+(E_-a)*.93), (1, E_)], mat=p.material, name="nose", n=36)
    for i in range(p.boosters): e = 2*math.pi*(i+.5)/p.boosters; b = r*.62; x, y = (r+b)*math.cos(e), (r+b)*math.sin(e); h = H*.36; m.lathe([(b*.7, z), (b*.5, Z)], x, y, "metal", "boosters/nozzle", 20); m.lathe([(b, Z), (b, Z+h*.8), (b*.6, Z+h*.93), (1, Z+h)], x, y, p.material, "boosters/body", 28)
    for i in range(p.fins): e = 2*math.pi*i/max(1, p.fins); c, s = math.cos(e), math.sin(e); f = Model(); f.prism([(r*.98, Z+3), (r*2.1, Z+3), (r*2.1, Z+H*.03), (r*.98, Z+H*.12)], -r*.05, r*.05, "red", "fin", "xz"); m.place(f, 0, 0, 0, math.degrees(e), "fins")
