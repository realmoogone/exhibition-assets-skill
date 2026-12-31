import math
from exkit import *

META = dict(
    zh="酒瓶", en="bottle", category="props", mount="surface",
    tags=["酒瓶", "红酒", "瓶子", "香水瓶", "玻璃瓶", "葡萄酒", "bottle", "wine"],
    locked="Blank label for your own artwork.",
    params=dict(
        height=L(300, 60, 2500, "高", "height"),
        diameter=L(76, 25, 700, "直径", "diameter"),
        type=E("wine", ["wine", "beer", "spirits", "perfume"], "瓶型", "type"),
        count=N(1, 1, 24, "数量", "count"),
        label=B(True, "酒标", "label"),
        material=M("#2f4a38"),
    ),
    presets={"wine": {}, "beer": dict(type="beer", height=230, diameter=62, material="#6b3f1c"), "spirits": dict(type="spirits", height=260, diameter=90, material="#c9d8d6"), "perfume": dict(type="perfume", height=110, diameter=70, material="#d9c9a8"), "row": dict(count=8), "giant": dict(height=2000, diameter=520)},
)

def build(m, p):
    h, r = p.height, p.diameter/2; q = Model(); S = {"wine": [(.9, 0), (1, .02), (1, .62), (.88, .69), (.42, .78), (.36, .97), (.4, .98), (.4, 1)], "beer": [(.95, 0), (1, .02), (1, .55), (.8, .66), (.42, .85), (.4, .96), (.44, 1)]}
    if p.type in S: q.lathe([(a*r, b*h) for a, b in S[p.type]], mat=p.material, name="glass", n=32); q.cyl(0, 0, h*.86 if p.type == "wine" else h*.975, r*(.41 if p.type == "wine" else .5), h*(.141 if p.type == "wine" else .03), "red", "seal", n=24)
    else: k = .68 if p.type == "spirits" else .7; q.loft([[(x, y, z*h) for x, y in rrect(2*r*s, r*1.1*s, r*.2, 4)] for s, z in ((.96, 0), (1, .02), (1, k-.04), (.9, k), (.35, k+.05))], p.material, "glass"); q.cyl(0, 0, (k+.05)*h, r*.3, h*.06, "brass", "collar"); q.cyl(0, 0, (k+.11)*h, r*(.4 if p.type == "spirits" else .6), h*(.89-k), "wood_dark" if p.type == "spirits" else "glass", "stopper")
    if p.label:
        if p.type in S: a = [(r*1.012*math.cos(e), r*1.012*math.sin(e)) for e in (math.radians(-155+130*i/16) for i in range(17))]; q.ribbon(a, [(x*.985, y*.985) for x, y in a], h*.16, h*.46, "paper", "label")
        else: q.box(0, -r*.55-h*.002, h*.14, r*1.2, h*.006, h*.34, "paper", "label")
    for i in range(p.count): m.place(q, (i-(p.count-1)/2)*r*2.5, 0, 0, 0, "bottle")
