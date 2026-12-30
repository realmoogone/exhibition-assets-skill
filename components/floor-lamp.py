import math
from exkit import *
META = dict(zh="落地灯", en="floor lamp", category="lighting", mount="floor", tags=["落地灯", "三脚灯", "探照灯", "工业灯", "floor lamp", "tripod"], locked="Drum or studio head on a tripod or column.", params=dict(height=L(1600, 900, 2400, "高", "height"), base=E("tripod", ["tripod", "column"], "底座", "base"), head=E("drum", ["drum", "studio"], "灯头", "head"), diameter=L(400, 150, 700, "灯罩直径", "shade diameter"), material=M("wood", "支架", "stand"), shade=M("light", "灯罩", "shade")), presets={"tripod": {}, "studio": dict(head="studio", diameter=320, shade="metal_black"), "column": dict(base="column", material="metal_black")})
def build(m, p):
    d = p.diameter; h = d*.65; z = p.height-h if p.head == "drum" else p.height-d*.6
    if p.base == "tripod":
        R = p.height*.2; m.cyl(0, 0, z-60, 35, 40, "metal_black", "hub")
        for i in range(3): a = math.radians(90+120*i); m.rod((R*math.cos(a), R*math.sin(a), 0), (22*math.cos(a), 22*math.sin(a), z-40), 11, p.material, "legs/leg", r2=15)
    else: m.lathe([(150, 0), (150, 14), (20, 24), (12, 40)], mat=p.material, name="base"); m.cyl(0, 0, 40, 12, z-60, p.material, "column")
    if p.head == "drum": m.cyl(0, 0, z-20, 8, 20+h*.3, "metal", "neck"); m.loft([[(q*math.cos(2*math.pi*k/36), q*math.sin(2*math.pi*k/36), z+b) for k in range(36)] for q, b in ((d*.5-3, 0), (d*.42-3, h), (d*.42, h), (d*.5, 0))], p.shade, "shade", closed=True)
    else:
        m.cyl(0, 0, z-20, 9, 30, "metal", "neck"); c = Model(); r = d/2; c.loft([[(q*math.cos(2*math.pi*k/36), q*math.sin(2*math.pi*k/36), b) for k in range(36)] for q, b in ((r*.4, d*.5), (r*.8, d*.42), (r*.85, -d*.35), (r, -d*.42), (r*.94, -d*.42), (r*.78, -d*.3))], p.shade, "housing"); c.cyl(0, 0, -d*.3-4, r*.77, 4, "light", "lens"); m.place(c, 0, 0, z+d*.1, 0, "head", -70)
