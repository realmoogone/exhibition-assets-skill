import math
from exkit import *

META = dict(
    zh="啤酒瓶盖", en="crown cap wall piece", category="props", mount="wall",
    tags=["啤酒盖", "瓶盖", "墙饰", "啤酒博物馆", "酒吧", "crown cap", "beer"],
    locked="Twenty-one flutes like a real crown cap; blank face, no brand.",
    params=dict(
        diameter=L(600, 26, 3000, "直径", "diameter"),
        depth=L(0, 0, 800, "厚（0 为按比例）", "depth, 0 keeps the proportion"),
        columns=N(1, 1, 8, "列", "columns"),
        rows=N(1, 1, 6, "行", "rows"),
        material=M("metal"),
        face=M("red", "盖面", "face"),
    ),
    presets={"single": {}, "grid": dict(columns=4, rows=3, diameter=350), "gold": dict(material="brass", face="white")},
)

def build(m, p):
    R = p.diameter/2; d = p.depth or R*.42; q = Model(); n = 84; Z = lambda k, e, z: [(k*R*(1+e*math.cos(21*2*math.pi*j/n))*math.cos(2*math.pi*j/n), k*R*(1+e*math.cos(21*2*math.pi*j/n))*math.sin(2*math.pi*j/n), z) for j in range(n)]; q.loft([Z(.955, .045, 0), Z(.9, .04, d*.45), Z(.86, .012, d*.8), Z(.8, 0, d*.96), Z(.74, 0, d)], p.material, "cap"); q.parts[-1].crease = .8; q.cyl(0, 0, d, R*.7, d*.015, p.face, "face", n=42)
    for i in range(p.columns):
        for j in range(p.rows): m.place(q, (i-(p.columns-1)/2)*p.diameter*1.12, 0, R+j*p.diameter*1.12, 0, "caps", 90)
