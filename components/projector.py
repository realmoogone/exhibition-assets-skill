import math
from exkit import *
META = dict(zh="投影机", en="ceiling projector", category="media", mount="ceiling", tags=["投影", "投影机", "投影仪", "projector"], locked="Lens on the front face.", params=dict(drop=L(600, 150, 3000, "吊杆长", "drop"), width=L(450, 250, 800, "机身宽", "body width"), depth=L(400, 200, 800, "机身深", "body depth"), body=L(160, 80, 320, "机身高", "body height"), tilt=N(0, 0, 45, "俯角（度）", "downward tilt in degrees"), cage=B(False, "吊笼", "cage"), material=M("white")), presets={"standard": {}, "large-venue": dict(width=600, depth=700, body=250, cage=True), "tilted": dict(tilt=20)})
def build(m, p):
    c = Model(); c.box(0, 0, -p.body, p.width, p.depth, p.body, p.material, "body"); r = min(p.body*.33, 70); c.rod((p.width*.15, -p.depth/2-70, -p.body/2), (p.width*.15, -p.depth/2, -p.body/2), r, "dark", "lens-barrel", 24); c.rod((p.width*.15, -p.depth/2-74, -p.body/2), (p.width*.15, -p.depth/2-70, -p.body/2), r*.8, "glass", "lens", 24)
    m.cyl(0, 0, -15, 75, 15, "metal", "plate"); m.cyl(0, 0, -p.drop, 20, p.drop-15, "metal", "pole"); m.box(0, 0, -p.drop-20, 180, 180, 20, "metal", "bracket"); m.place(c, 0, 0, -p.drop-20-math.sin(math.radians(p.tilt))*p.depth/2, 0, None, p.tilt)
    if p.cage:
        a, b = p.width/2+60, p.depth/2+60; z0, z1 = -p.drop-p.body-80, -p.drop
        for i in (-1, 1):
            for j in (-1, 1): m.box(i*a, j*b, z0, 25, 25, z1-z0, "metal_black", "cage/post")
        for z in (z0, z1-25):
            for s in (-1, 1): m.box(0, s*b, z, 2*a-25, 25, 25, "metal_black", "cage/rail"); m.box(s*a, 0, z, 25, 2*b-25, 25, "metal_black", "cage/rail")
