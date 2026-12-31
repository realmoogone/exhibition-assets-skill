from exkit import *

META = dict(
    zh="串灯", en="string lights", category="lighting", mount="ceiling",
    tags=["串灯", "灯串", "氛围", "集市", "露营", "节日", "户外", "string lights", "festoon"],
    locked="Cable sags as a parabola; bulbs are evenly spaced.",
    params=dict(
        length=L(5000, 800, 12000, "跨度", "span"),
        bulbs=N(12, 2, 60, "灯泡数", "bulbs"),
        sag=L(400, 0, 2500, "下垂", "sag"),
        bulb=L(95, 25, 250, "灯泡直径", "bulb diameter"),
        rows=N(1, 1, 8, "排数", "rows"),
        spacing=L(1000, 200, 3000, "排距", "row spacing"),
    ),
    presets={"single": {}, "canopy": dict(rows=4), "tight": dict(sag=80, bulbs=24)},
)

def build(m, p):
    W, r = p.length, p.bulb/2; z = lambda x: -10-p.sag*(1-(2*x/W)**2)
    for j in range(p.rows):
        y = (j-(p.rows-1)/2)*p.spacing; m.tube([(-W/2+W*i/20, y, z(-W/2+W*i/20)) for i in range(21)], 4, "metal_black", "cables/cable", 6); [m.cyl(i*W/2, y, -20, 14, 20, "metal", "cables/hook", n=10) for i in (-1, 1)]
        for i in range(p.bulbs): x = -W/2+W*(i+.5)/p.bulbs; t = z(x); m.cyl(x, y, t-r*1.1, r*.42, r*1.1, "metal_black", "bulbs/socket", n=12); m.lathe([(1, t-r*3.1), (r*.75, t-r*2.75), (r, t-r*2.1), (r*.75, t-r*1.5), (r*.4, t-r*1.1)], x, y, "light", "bulbs/bulb", 14)
