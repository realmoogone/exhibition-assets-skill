import math
from exkit import *
META = dict(zh="木推车", en="wooden cart", category="props", mount="floor", tags=["推车", "板车", "斗车", "农具", "集市", "cart", "wagon"], locked="Two spoked wheels.", params=dict(length=L(1500, 700, 3000, "车斗长", "bed length"), width=L(850, 500, 1800, "车斗宽", "bed width"), wheel=L(800, 350, 1500, "轮径", "wheel diameter"), spokes=N(10, 4, 20, "辐条数", "spokes"), sides=L(300, 0, 900, "栏板高，0 为平板", "side height, 0 for flat"), handles=L(900, 0, 2000, "车把长", "handle length"), canopy=B(False, "布棚", "canopy"), material=M("wood")), presets={"farm": {}, "flat": dict(sides=0), "vendor": dict(canopy=True, sides=200, length=1700, width=950)})
def build(m, p):
    R = p.wheel/2; z = max(R*.95, R+40); L, W = p.length, p.width
    m.rod((0, -W/2-150, R), (0, W/2+150, R), 24, "wood_dark", "axle", 14); m.box(0, 0, z+60, L, W, 30, p.material, "bed")
    for s in (-1, 1):
        y = s*(W/2+85); a = 2*math.pi/36; o = circle(R, 36, 0, R); i = circle(R*.86, 36, 0, R); m.prism(o, y-28, y+28, "wood_dark", "wheels/rim", "xz", [i]); m.rod((0, y-55, R), (0, y+55, R), R*.17, "wood_dark", "wheels/hub", 18)
        for k in range(p.spokes): t = 2*math.pi*(k+.5)/p.spokes; m.rod((R*.14*math.cos(t), y, R+R*.14*math.sin(t)), (R*.88*math.cos(t), y, R+R*.88*math.sin(t)), 14, "wood_dark", "wheels/spoke", 8)
        m.box(p.handles/2, s*(W/2-60), z, L+p.handles, 60, 60, "wood_dark", "shafts/shaft"); m.box(0, s*(W/2-60), R+20, 120, 60, max(1, z-R-20), "wood_dark", "shafts/block")
        if p.sides:
            m.box(0, s*(W/2-12), z+90, L, 24, p.sides, p.material, "sides/long")
            m.box(s*(L/2-12), 0, z+90, 24, W-48, p.sides, p.material, "sides/short")
        if p.canopy: [m.box(k*(L/2-50), s*(W/2-50), z+90, 40, 40, 1300, "wood_dark", "canopy/post") for k in (-1, 1)]
    if p.canopy: q = z+1390; m.prism([(-W/2-200, q-120), (0, q+260), (W/2+200, q-120), (W/2+200, q-105), (0, q+280), (-W/2-200, q-105)], -L/2-150, L/2+150, "red", "canopy/cloth", "yz")
    m.box(-L/2+80, 0, 0, 60, 60, z+60, "wood_dark", "prop")
