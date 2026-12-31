import math
from exkit import *

META = dict(
    zh="茶壶", en="teapot", category="props", mount="surface",
    tags=["茶壶", "紫砂", "茶具", "茶", "陶瓷", "teapot"],
    locked="Spout tip is level with the rim.",
    params=dict(
        width=L(150, 60, 1200, "壶身直径", "body diameter"),
        height=L(100, 40, 900, "壶身高", "body height"),
        handle=E("side", ["side", "top"], "壶把：侧把、提梁", "handle: side or overhead"),
        cups=N(0, 0, 8, "茶杯数", "cups"),
        tray=B(False, "茶盘", "tray"),
        material=M("ceramic"),
    ),
    presets={"side": {}, "overhead": dict(handle="top", height=120), "set": dict(cups=4, tray=True), "giant": dict(width=900, height=650)},
)

def build(m, p):
    r, h = p.width/2, p.height; z = 18 if p.tray else 0; m.lathe([(r*.6, z), (r*.62, z+h*.05), (r*.92, z+h*.28), (r, z+h*.5), (r*.9, z+h*.74), (r*.58, z+h*.94), (r*.55, z+h)], mat=p.material, name="body", n=36); m.lathe([(r*.52, z+h), (r*.5, z+h*1.05), (r*.3, z+h*1.13), (r*.08, z+h*1.15), (r*.13, z+h*1.25), (1, z+h*1.29)], mat=p.material, name="lid", n=28)
    m.tube([(-r*.8, 0, z+h*.36), (-r*1.25, 0, z+h*.5), (-r*1.45, 0, z+h*.8), (-r*1.65, 0, z+h*1.0)], min(r*.2, h*.25), p.material, "spout", 14, r2=min(r*.09, h*.12))
    if p.handle == "side": m.tube([(r*.72, 0, z+h*.84), (r*1.25, 0, z+h*.95), (r*1.55, 0, z+h*.7), (r*1.4, 0, z+h*.4), (r*.93, 0, z+h*.27)], min(r*.085, h*.12), p.material, "handle", 12)
    else: m.tube([(r*.78*math.cos(a), 0, z+h*.82+h*1.0*math.sin(a)) for a in (math.pi*k/14 for k in range(15))], r*.07, p.material, "handle", 12)
    S = max(38, r*.42)
    for i in range(p.cups): x = (i-(p.cups-1)/2)*S*2.5; m.lathe([(S*.45, z), (S*.95, z+S*.9), (S*.87, z+S*.9), (S*.42, z+S*.12)], x, -r-S*1.7, p.material, "cups/cup", 24)
    if p.tray: W = max(r*3.8, p.cups*S*2.5+S); m.prism([(a, b-S*.9) for a, b in rrect(W, r*2+S*4.4, 20)], 0, 18, "bamboo", "tray")
