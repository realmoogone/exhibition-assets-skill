import math
from exkit import *

META = dict(
    zh="壁灯", en="wall lamp", category="lighting", mount="wall",
    tags=["壁灯", "工业风", "床头灯", "过道", "画灯", "picture light", "sconce"],
    locked="Mounted with its back on the wall.",
    params=dict(
        height=L(1700, 0, 6000, "安装高度", "mounting height"),
        width=L(220, 80, 1500, "灯宽", "lamp width"),
        projection=L(200, 60, 800, "挑出", "projection"),
        style=E("shade", ["shade", "picture", "box", "cage"], "样式", "style"),
        material=M("metal_black"),
    ),
    presets={"shade": {}, "picture-light": dict(style="picture", width=450, material="brass"), "up-down": dict(style="box", width=100, projection=120), "industrial": dict(style="cage")},
)

def build(m, p):
    W, D, z = p.width, p.projection, p.height; r = W/2
    if p.style == "box": m.box(0, -D/2-10, z, W, D, W*2, p.material, "body"); [m.box(0, -D/2-10, e, W*.8, D*.8, 4, "light", "light") for e in (z-4, z+2*W)]; m.box(0, -5, z+W*.6, W*.6, 10, W*.8, p.material, "plate")
    elif p.style == "picture": q = min(22, D*.2); m.box(0, -6, z, W*.25, 12, 60, p.material, "plate"); m.tube([(0, -12, z+30), (0, -D*.5, z+60), (0, -D+q, z+40)], 6, p.material, "arm"); m.rod((-r, -D+q, z+25), (r, -D+q, z+25), q, p.material, "shade", 20); m.box(0, -D+q, z+25-q-3, W*.9, q, 5, "light", "light")
    else:
        k = Model(); k.lathe([(max(30, r*.4), 0), (max(28, r*.38), 14)], mat=p.material, name="plate"); m.place(k, 0, 0, z, 0, None, 90); y = -max(D-r, D*.4); y = min(y, -30); m.tube([(0, -10, z), (0, y*.5, z+D*.3), (0, y, z+D*.25)]+[(0, y, z+D*.1)], 8, p.material, "arm"); t = z+D*.1
        if p.style == "shade": m.lathe([(r*.98, t-r*.75), (r, t-r*.75), (r*.55, t-r*.2), (r*.2, t), (r*.18, t-4), (r*.52, t-r*.22)], 0, y if -y >= r else -r-2, p.material, "lampshade", 32) if -y >= r+2 else m.lathe([(r*.98, t-r*.75), (r, t-r*.75), (r*.55, t-r*.2), (r*.2, t), (r*.18, t-4), (r*.52, t-r*.22)], 0, -r-12, p.material, "lampshade", 32); m.lathe([(1, t-r*.7), (r*.2, t-r*.55), (r*.1, t-r*.2)], 0, min(y, -r-12) if -y < r+2 else y, "light", "bulb", 18)
        else: q = min(r*.6, -y-14); m.lathe([(q*.3, t-q*2), (q*.7, t-q*1.6), (q*.6, t-q*.4), (q*.35, t-q*.1)], 0, y, "light", "bulb", 20); m.cyl(0, y, t-q*.1, q*.6, q*.4, p.material, "socket"); [m.tube([(q*e*math.cos(a), y+q*e*math.sin(a), t+f*q) for e, f in ((.6, 0), (1, -.5), (1, -1.7), (.3, -2.3), (.02, -2.35))], q*.05, p.material, "cage/wire", 6) for a in (2*math.pi*i/6 for i in range(6))]; m.tube([(q*math.cos(a), y+q*math.sin(a), t-q*1.1) for a in (2*math.pi*i/24 for i in range(24))], q*.05, p.material, "cage/ring", 6, closed=True)
