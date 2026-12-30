import math
from exkit import *
META = dict(zh="台灯", en="table lamp", category="lighting", mount="surface", tags=["台灯", "床头灯", "工作灯", "table lamp", "desk lamp"], locked="Generic forms.", params=dict(style=E("shade", ["shade", "arm"], "形式：罩灯、摇臂", "form: shade or jointed arm"), height=L(500, 250, 900, "高", "height"), diameter=L(300, 100, 600, "灯罩直径", "shade diameter"), body=M("ceramic", "灯体", "body"), shade=M("paper", "灯罩", "shade")), presets={"shade": {}, "task": dict(style="arm", height=600, diameter=170, body="metal_black", shade="metal_black")})
def build(m, p):
    h, d = p.height, p.diameter; ring = lambda q, b: [(q*math.cos(2*math.pi*k/32), q*math.sin(2*math.pi*k/32), b) for k in range(32)]
    if p.style == "shade":
        b = h*.55; r = d*.28; m.lathe([(r*.7, 0), (r*.75, b*.04), (r*.6, b*.08), (r, b*.4), (r*.85, b*.7), (r*.3, b*.95), (r*.3, b)], mat=p.body, name="body"); m.cyl(0, 0, b, 6, h*.25, "metal", "stem"); m.loft([ring(q, z) for q, z in ((d/2-3, h*.52), (d*.36-3, h), (d*.36, h), (d/2, h*.52))], p.shade, "shade", closed=True)
    else:
        m.cyl(0, 0, 0, 85, 22, p.body, "base"); a, b = (0, 90, h*.62), (0, -130, h*.92); m.rod((0, 0, 22), a, 7, p.body, "lower-arm"); m.rod(a, b, 7, p.body, "upper-arm"); m.rod((-14, 90, h*.62), (14, 90, h*.62), 12, p.body, "joint"); c = Model(); c.loft([ring(q, z) for q, z in ((d*.12, d*.35), (d*.2, d*.2), (d/2, -d*.35), (d/2-3, -d*.35), (d*.18, d*.1))], p.shade, "shade"); m.place(c, 0, -130-d*.1, h-d*.42, 0, "head", -20)
