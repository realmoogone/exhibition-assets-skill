import math
from exkit import *

META = dict(
    zh="二胡", en="erhu fiddle", category="instrument", mount="floor",
    tags=["二胡", "胡琴", "乐器", "民乐", "拉弦", "erhu", "fiddle"],
    locked="Two strings; bow rests on the sound box.",
    params=dict(
        height=L(820, 400, 2000, "高", "height"),
        bow=B(True, "琴弓", "bow"),
        base=B(True, "展示座", "display base"),
        box=E("hexagon", ["hexagon", "round"], "琴筒", "sound box"),
        material=M("wood_dark"),
    ),
    presets={"hexagon": {}, "round": dict(box="round"), "loose": dict(base=False, bow=False)},
)

def build(m, p):
    h = p.height; z = h*.03 if p.base else 0; n = 6 if p.box == "hexagon" else 24; r = h*.055
    if p.base: m.box(0, 0, 0, h*.3, h*.3, z, "dark", "base")
    m.prism([(x, z+r*(math.cos(math.pi/6) if n == 6 else 1)+y) for x, y in circle(r, n)], -h*.08, h*.08, p.material, "box", "xz"); m.rod((0, 0, z+r*1.6), (0, 0, z+h*.95), h*.011, p.material, "neck"); m.tube([(0, 0, z+h*.94), (0, h*.012, z+h*.97), (0, h*.045, z+h)], h*.013, p.material, "scroll", 10)
    for i, e in enumerate((.8, .88)): m.rod((0, -h*.01, z+h*e), (0, h*.12, z+h*e), h*.009, p.material, "pegs/peg", 10, r2=h*.016); x = (-1, 1)[i]*h*.004; m.rod((x, -h*.075, z+r*1.9), (x, -h*.012, z+h*e), max(.6, h*.001), "metal", "strings/string", 6)
    if p.bow: m.tube([(-h*.42, -h*.05, z+h*.2), (0, -h*.06, z+h*.235), (h*.42, -h*.05, z+h*.2)], h*.005, "bamboo", "bow/stick", 8); m.rod((-h*.42, -h*.05, z+h*.2), (h*.42, -h*.05, z+h*.2), h*.003, "paper", "bow/hair", 6)
