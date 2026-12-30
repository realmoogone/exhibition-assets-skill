import math
from exkit import *
META = dict(zh="圆桌", en="round table", category="table", mount="floor", tags=["圆桌", "餐桌", "洽谈桌", "茶几", "边几", "round table", "bistro"],
    locked="Concentric base.", params=dict(diameter=L(800, 350, 2400, "直径", "diameter"), height=L(750, 350, 1100, "高", "height"), top=L(28, 10, 60, "台面厚", "top thickness"), base=E("pedestal", ["pedestal", "splayed", "hairpin"], "底座", "base"), legs=N(4, 3, 8, "腿数", "number of legs"), top_material=M("wood", "台面", "top"), base_material=M("metal_black", "底座材质", "base material")),
    presets={"bistro": {}, "dining": dict(diameter=1400, base="splayed", base_material="wood"), "coffee": dict(diameter=900, height=400, base="hairpin", legs=3), "side": dict(diameter=450, height=550), "bar": dict(diameter=600, height=1050), "glass-top": dict(top_material="glass", top=12, diameter=1100, base="splayed")})
def build(m, p):
    r = p.diameter/2; z = p.height-p.top; m.lathe([(r-4, z), (r, z+4), (r, p.height-4), (r-4, p.height)], mat=p.top_material, name="top", n=48)
    if p.base == "pedestal":
        b = max(160, r*.62); c = max(25, r*.08); m.lathe([(b, 0), (b, 12), (c*1.6, 26), (c, 60), (c, z-30), (c*2.2, z)], mat=p.base_material, name="pedestal", n=36); return
    with m.group("legs"):
        for i in range(p.legs):
            a = 2*math.pi*(i+.5)/p.legs; c, s = math.cos(a), math.sin(a)
            if p.base == "splayed": m.rod((r*.72*c, r*.72*s, 0), (r*.4*c, r*.4*s, z), 16, p.base_material, "leg", r2=26)
            else:
                q = r*.72; e = min(60, r*.2); m.tube([((q-20)*c-e*s, (q-20)*s+e*c, z), (q*c-8*s, q*s+8*c, 5.2), (q*c+8*s, q*s-8*c, 5.2), ((q-20)*c+e*s, (q-20)*s-e*c, z)], 6, p.base_material, "hairpin", 8)
    if p.base == "splayed": m.cyl(0, 0, z-22, r*.45, 22, p.base_material, "collar")
