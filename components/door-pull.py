import math
from exkit import *

META = dict(
    zh="门拉手", en="door pull handle", category="opening", mount="floor",
    tags=["门拉手", "把手", "大门拉手", "五金", "铜拉手", "门环", "handle", "pull"],
    locked="Standoff and fixing discs stay fixed; length sets the bar.",
    params=dict(
        style=E("bar", ["bar", "square", "ring", "disc", "arc"], "样式", "style"),
        length=L(800, 80, 2400, "长", "length"),
        size=L(32, 10, 80, "杆径", "bar size"),
        standoff=L(65, 25, 150, "离门距", "standoff"),
        pair=B(True, "成对", "pair"),
        material=M("brass"),
    ),
    presets={"round-bar": {}, "square-bar": dict(style="square", length=1200, material="metal_black"), "ring": dict(style="ring", length=180, size=16), "half-disc": dict(style="disc", length=600, size=20), "arc": dict(style="arc", length=500)},
)

def build(m, p):
    s, H, o = p.size, p.length, p.standoff
    def one(k):
        q = Model()
        if p.style in ("bar", "square"):
            if p.style == "bar": q.cyl(0, 0, 0, s/2, H, p.material, "grip")
            else: q.box(0, 0, 0, s, s, H, p.material, "grip")
            c = max(H*.14, s*.62)
            for z in (c, H-c): q.rod((0, o, z), (0, 0, z), s*.32, p.material, "stud"); q.rod((0, o-5, z), (0, o, z), s*.62, p.material, "disc")
        elif p.style == "ring": r = H/2; q.tube([(r*math.cos(a), 0, r+s/2+r*math.sin(a)) for a in (2*math.pi*j/32 for j in range(32))], s/2, p.material, "grip", 10, closed=True); q.rod((0, 8, H+s/2), (0, o, H+s/2), H*.17, p.material, "plate", 28); q.rod((0, -s*.7, H+s/2), (0, 10, H+s/2), s*.8, p.material, "boss")
        elif p.style == "disc": r = H/2; q.prism([(0, 0), (0, H)]+[(-k*r*math.sin(math.pi*j/20), r+r*math.cos(math.pi*j/20)) for j in range(1, 20)], -s/2, s/2, p.material, "grip", "xz"); [q.rod((-k*r*.35, o, z), (-k*r*.35, 0, z), s*.4, p.material, "stud") for z in (H*.25, H*.75)]
        else: q.tube([(-k*H*.22*math.sin(math.pi*j/14), 0, s/2+(H-s)*(1-math.cos(math.pi*j/14))/2) for j in range(15)], s/2, p.material, "grip", 12); [q.rod((0, o, z), (0, -s*.2, z), s*.42, p.material, "stud") for z in (s*.6, H-s*.6)]
        return q
    if p.pair: g = max(60, s*2)+(p.length if p.style == "ring" else 0); [m.place(one(-k), k*g/2, 0, 0, 0, "pull") for k in (-1, 1)]
    else: m.place(one(1), 0, 0, 0, 0, "pull")
