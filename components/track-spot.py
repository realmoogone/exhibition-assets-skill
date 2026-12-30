import math
from exkit import *
META = dict(zh="轨道射灯", en="track spotlights", category="lighting", mount="ceiling", tags=["射灯", "轨道灯", "导轨灯", "展厅灯", "track light", "spotlight"], locked="One head shape. Pair with an IES file from the ies command.", params=dict(length=L(2000, 500, 12000, "轨道长", "track length"), heads=N(4, 0, 40, "灯头数", "heads"), diameter=L(75, 40, 160, "灯头直径", "head diameter"), head_length=L(150, 80, 300, "灯头长", "head length"), tilt=N(30, 0, 90, "俯仰角（度，0 垂直向下）", "aim in degrees from straight down"), drop=L(0, 0, 3000, "吊装高度", "suspension drop"), material=M("metal_black")), presets={"four-head": {}, "wall-wash": dict(heads=6, length=3000, tilt=35), "suspended": dict(drop=600), "white": dict(material="white")})
def build(m, p):
    if p.heads*(p.diameter+20) > p.length: raise ValueError("too many heads for this track length")
    z = -p.drop-34; m.box(0, 0, z, p.length, 34, 34, p.material, "track")
    if p.drop: [m.rod((x, 0, -p.drop), (x, 0, 0), 2, "metal", "wires/wire", 8) for x in spread(max(2, math.ceil(p.length/1500)+1), -p.length/2+100, p.length/2-100)]
    r = p.diameter/2; L = p.head_length; h = Model(); h.lathe([(r*.75, L*.42), (r*.92, L*.36), (r, L*.2), (r, -L*.58), (r*.86, -L*.58), (r*.8, -L*.5)], 0, 0, p.material, "body"); h.cyl(0, 0, -L*.5-3, r*.78, 3, "light", "lens")
    s = p.length/max(1, p.heads)
    for i in range(p.heads): x = -p.length/2+(i+.5)*s; m.box(x, 0, z-16, 90, 30, 16, p.material, "adapters/adapter"); m.cyl(x, 0, z-46-L*.12, 7, 30+L*.12, p.material, "adapters/stem", n=12); m.place(h, x, 0, z-46-L*.12-r*.5, 0, f"head-{i+1}", -p.tilt)
