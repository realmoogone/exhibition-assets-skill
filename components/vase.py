import math, random
from exkit import *
from exkit.forms import branches, blob

META = dict(
    zh="花瓶", en="vase with branches", category="props", mount="surface",
    tags=["花瓶", "插花", "花艺", "枯枝", "瓷器", "摆件", "vase", "ikebana"],
    locked="Profile family with one wall thickness.",
    params=dict(
        height=L(320, 60, 2500, "瓶高", "vase height"),
        width=L(180, 40, 1500, "最大直径", "widest diameter"),
        shape=E("bottle", ["bottle", "meiping", "cylinder", "bowl", "gourd"], "瓶形", "profile"),
        branches=N(3, 0, 9, "枝数", "branches"),
        branch_height=L(700, 100, 3000, "枝高", "branch height"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("white"),
    ),
    presets={"bottle": {}, "meiping": dict(shape="meiping", branches=1), "cylinder": dict(shape="cylinder", width=130, branches=5), "bowl": dict(shape="bowl", height=140, width=300, branches=2), "gourd": dict(shape="gourd", branches=0, material="ceramic"), "floor-vase": dict(height=1100, width=420, shape="meiping", branch_height=1400)},
)

def build(m, p):
    h, r = p.height, p.width/2; S = {"bottle": [(.55, 0), (.95, .2), (1, .36), (.8, .55), (.3, .74), (.24, .92), (.36, 1)], "meiping": [(.5, 0), (.62, .3), (.95, .68), (1, .8), (.75, .92), (.28, .96), (.34, 1)], "cylinder": [(.96, 0), (1, .02), (1, 1)], "bowl": [(.35, 0), (.75, .3), (.95, .7), (1, 1)], "gourd": [(.6, 0), (1, .22), (.92, .42), (.42, .58), (.62, .76), (.5, .88), (.22, .96), (.26, 1)]}[p.shape]
    O = [(a*r, b*h) for a, b in S]; t = max(2, r*.05); m.lathe(O+[(max(2, a-t), b) for a, b in O[:0:-1]]+[(max(2, O[0][0]-t), t)], mat=p.material, name="vase", n=36); g = random.Random(p.seed); mouth = max(2, O[-1][0]-t)*.5
    for i in range(p.branches):
        a = 2*math.pi*i/p.branches+g.uniform(-.4, .4); H = p.branch_height; k = Model(); c, s = math.cos(a), math.sin(a); m.rod((-c*mouth*.3, -s*mouth*.3, t+2), (c*mouth*.8, s*mouth*.8, h), max(1.5, H*.006), "wood_dark", "branches/stem", 6); tips = branches(m, (c*mouth*.8, s*mouth*.8, h), (c*.3, s*.3, 1), H*.42, max(1.5, H*.006), 2, g, 2, .55)
        for q, d in tips[::2]: blob(m, q[0], q[1], q[2], H*.012, H*.012, H*.014, g, .1, "paper", "blossom", 0)
