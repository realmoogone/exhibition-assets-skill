import math
from exkit import *
META = dict(zh="模块沙发", en="modular sofa", category="seating", mount="floor", tags=["沙发", "单人沙发", "双人沙发", "三人沙发", "转角沙发", "贵妃", "sofa", "couch"],
    locked="Cushion radius, arm profile and leg shape. Width follows seats x seat_width + arms.",
    params=dict(seats=N(3, 1, 8, "座数", "number of seats"), seat_width=L(650, 500, 1000, "单座宽", "width per seat"), depth=L(900, 700, 1200, "深", "depth"), seat_height=L(420, 340, 500, "座高", "seat height"), back_height=L(780, 550, 1100, "靠背总高", "overall back height"),
        arms=E("both", ["both", "left", "right", "none"], "扶手", "arms, seen from the front"), arm_width=L(160, 60, 300, "扶手宽", "arm width"), chaise=E("none", ["none", "left", "right"], "贵妃位", "chaise side, seen from the front"), chaise_depth=L(1600, 1200, 2000, "贵妃深", "chaise depth"), pillows=N(0, 0, 8, "抱枕数", "loose pillows"), fabric=M("fabric", "布料", "upholstery"), legs=M("wood_dark", "腿材质", "leg material")),
    presets={"one-seat": dict(seats=1, seat_width=700), "two-seat": dict(seats=2), "three-seat": {}, "four-seat": dict(seats=4, pillows=2), "chaise": dict(seats=3, chaise="right", pillows=2), "armless": dict(seats=2, arms="none")})
def build(m, p):
    if p.back_height < p.seat_height+150: raise ValueError("back_height must be at least seat_height + 150")
    if p.chaise != "none" and p.chaise_depth < p.depth+200: raise ValueError("chaise_depth must be at least depth + 200")
    W = p.seats*p.seat_width; al = p.arm_width if p.arms in ("both", "left") else 0; ar = p.arm_width if p.arms in ("both", "right") else 0
    T = W+al+ar; x0 = -T/2; leg = 110; bt = 200; by = p.depth/2; sc = 150; base = p.seat_height-sc; fy = -p.depth/2
    if base-leg < 60: leg = base-60
    with m.group("base"):
        for i in range(p.seats):
            cx = x0+al+(i+.5)*p.seat_width; ch = (p.chaise == "left" and i == 0) or (p.chaise == "right" and i == p.seats-1); f = by-p.chaise_depth if ch else fy
            m.box(cx, (f+by)/2, leg, p.seat_width, by-f, base-leg, p.fabric, "plinth"); m.legs = f
            for yy in ((f+60,) if ch else ()):
                for k in (-1, 1): m.cyl(cx+k*(p.seat_width/2-60), yy, 0, 16, leg, p.legs, "leg", 22, 16)
    for i in range(p.seats):
        cx = x0+al+(i+.5)*p.seat_width; ch = (p.chaise == "left" and i == 0) or (p.chaise == "right" and i == p.seats-1); f = by-p.chaise_depth if ch else fy
        with m.group(f"seat-{i+1}"):
            m.cushion(cx, (f+by-bt)/2, base, p.seat_width-6, by-bt-f, sc, p.fabric, "seat", 45)
            m.box(cx, by-45, base, p.seat_width, 90, p.back_height-base-60, p.fabric, "back-frame")
            m.cushion(cx, by-90-60, p.seat_height-10, p.seat_width-10, 120, p.back_height-p.seat_height+10, p.fabric, "back", 40)
    with m.group("arms"):
        for a, cx in ((al, x0+al/2), (ar, -x0-ar/2)):
            if a: m.cushion(cx, 0, leg, a, p.depth, max(p.seat_height+170, base+80)-leg, p.fabric, "arm", 28)
    with m.group("legs"):
        for x in spread(max(2, math.ceil(T/1800)+1), x0+70, -x0-70):
            for y in (fy+70, by-70): m.cyl(x, y, 0, 16, leg, p.legs, "leg", 22, 16)
    with m.group("pillows"):
        for i in range(p.pillows):
            c = Model(); c.cushion(0, 0, 0, 420, 420, 120, "fabric_warm", "pillow", 55); s = p.seats; k = i % (2*s)
            m.place(c, x0+al+(k//2+.5)*p.seat_width+(-1 if k % 2 else 1)*p.seat_width*.18, by-bt-190, p.seat_height+5, 0, None, 68)
    m.info.update(seats=p.seats, overall_width=T)
