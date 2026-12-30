import math
from exkit import *
META = dict(zh="格栅隔断", en="slat partition", category="partition", mount="floor", tags=["格栅", "隔断", "木格栅", "竖条", "slat", "screen"], locked="Even spacing worked out from the target gap.", params=dict(length=L(2400, 300, 12000, "长", "length"), height=L(2700, 600, 6000, "高", "height"), slat_width=L(40, 10, 200, "条宽", "slat width"), slat_depth=L(80, 10, 400, "条深", "slat depth"), gap=L(60, 5, 400, "目标间隙", "target gap"), rotate=N(0, 0, 80, "旋转角（度）", "slat rotation in degrees"), rails=B(True, "上下槛", "top and bottom rails"), material=M("wood")), presets={"standard": {}, "fins": dict(slat_width=20, slat_depth=200, gap=130, rotate=45), "dense": dict(slat_width=25, gap=20)})
def build(m, p):
    r = 40 if p.rails else 0; n = max(2, round((p.length+p.gap)/(p.slat_width+p.gap))); a = math.radians(p.rotate); e = (p.slat_width*math.cos(a)+p.slat_depth*math.sin(a))/2
    if p.length < 2*e+10: raise ValueError("length too short for rotated slats")
    D = p.slat_depth*math.cos(a)+p.slat_width*math.sin(a)+10
    if r: [m.box(0, 0, z, p.length, D, r, p.material, "rails/rail") for z in (0, p.height-r)]
    c = Model(); c.box(0, 0, 0, p.slat_width, p.slat_depth, p.height-2*r, p.material, "slat")
    for x in spread(n, -p.length/2+e, p.length/2-e): m.place(c, x, 0, r, p.rotate, "slats")
    m.info["slats"] = n
