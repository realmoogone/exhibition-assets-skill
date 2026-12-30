import math
from exkit import *
META = dict(zh="办公椅", en="task chair", category="seating", mount="floor", tags=["办公椅", "转椅", "电脑椅", "会议椅", "office chair", "swivel"],
    locked="Five-star base with castors.", params=dict(width=L(500, 440, 600, "座宽", "seat width"), seat_height=L(470, 400, 560, "座高", "seat height"), back=L(560, 300, 800, "靠背高", "back height"), arms=B(True, "扶手", "armrests"), fabric=M("dark", "面料", "upholstery"), frame=M("metal_black", "框架", "frame")),
    presets={"task": {}, "meeting": dict(back=420, arms=False, fabric="fabric"), "executive": dict(back=760, fabric="leather", width=540)})
def build(m, p):
    w, s = p.width, p.seat_height
    with m.group("base"):
        for i in range(5):
            a = math.radians(90+72*i); c, k = math.cos(a), math.sin(a); m.bar((30*c, 30*k, 105), (300*c, 300*k, 75), 42, 28, p.frame, "arm"); m.rod((300*c-14*k, 300*k+14*c, 28), (300*c+14*k, 300*k-14*c, 28), 28, "dark", "castor"); m.cyl(300*c, 300*k, 50, 7, 20, p.frame, "stem")
        m.cyl(0, 0, 80, 34, 60, p.frame, "hub"); m.cyl(0, 0, 140, 22, s-80-140-20, "metal", "gas-lift"); m.box(0, 0, s-100, 200, 240, 30, p.frame, "plate")
    m.cushion(0, 0, s-70, w, 480, 70, p.fabric, "seat", 28)
    with m.group("back"):
        m.bar((0, 180, s-85), (0, 290, s-85), 70, 14, p.frame, "bracket"); m.bar((0, 285, s-90), (0, 290, s+p.back*.55), 60, 16, p.frame, "spine", (0, 1, 0))
        c = Model(); c.cushion(0, 0, 0, w-30, p.back, 60, p.fabric, "backrest", 25); m.place(c, 0, 285-15+p.back*.5*math.sin(.14), s+50+p.back/2, 0, None, 82)
    if p.arms:
        for k in (-1, 1):
            with m.group("arms"): m.bar((k*150, 0, s-85), (k*(w/2+35), 0, s-85), 50, 12, p.frame, "bracket"); m.box(k*(w/2+35), 0, s-91, 14, 50, 281, p.frame, "post"); m.box(k*(w/2+35), -20, s+190, 70, 250, 25, "dark", "pad")
