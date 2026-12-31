from exkit import *
from exkit.forms import fluted

META = dict(
    zh="欧式柱", en="classical column", category="heritage", mount="floor",
    tags=["罗马柱", "欧式柱", "柱子", "西洋", "立柱", "column", "doric", "ionic"],
    locked="Base and capital scale with the diameter.",
    params=dict(
        height=L(3200, 600, 9000, "总高", "height"),
        diameter=L(360, 100, 1200, "柱径", "shaft diameter"),
        flutes=N(16, 0, 24, "凹槽数", "flutes"),
        taper=N(85, 60, 100, "收分百分比", "top diameter percent"),
        base=B(True, "柱础", "base"),
        broken=B(False, "残柱", "broken top"),
        material=M("stone"),
    ),
    presets={"fluted": {}, "smooth": dict(flutes=0), "ruin": dict(broken=True, height=1800), "pilaster-height": dict(height=5000, diameter=520), "short": dict(height=900, diameter=300)},
)

def build(m, p):
    r = p.diameter/2; z = 0; k = p.taper/100
    if p.base: m.box(0, 0, 0, r*2.9, r*2.9, r*.4, p.material, "base/plinth"); m.lathe([(r*1.4, r*.4), (r*1.45, r*.55), (r*1.35, r*.72), (r*1.12, r*.8), (r*1.2, r*.95), (r*1.02, r*1.05)], mat=p.material, name="base/torus", n=36); z = r*1.05
    H = p.height-(0 if p.broken else r*.95)
    if H-z < r: raise ValueError("column too short for its diameter")
    if p.flutes: fluted(m, 0, 0, z, r, H-z, p.material, "shaft", p.flutes, r*k)
    else: m.cyl(0, 0, z, r, H-z, p.material, "shaft", r*k, 40)
    if p.broken: m.lathe([(r*k*.97, H), (r*k*.7, H+r*.3), (r*k*.2, H+r*.55), (1, H+r*.6)], mat=p.material, name="break", n=11)
    else: m.lathe([(r*k*1.02, H), (r*k*1.1, H+r*.12), (r*k*1.05, H+r*.2), (r*1.35, H+r*.55)], mat=p.material, name="capital/echinus", n=36); m.box(0, 0, H+r*.55, r*2.9, r*2.9, r*.4, p.material, "capital/abacus")
