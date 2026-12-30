import random
from exkit import *
META = dict(zh="柴火堆", en="log pile", category="props", mount="floor", tags=["柴火", "木头", "原木", "劈柴", "log", "firewood"], locked="Triangular stacking; radius varies slightly with the seed.", params=dict(base=N(6, 1, 30, "底层根数", "logs in the bottom row"), rows=N(4, 1, 20, "层数", "rows"), diameter=L(140, 40, 600, "直径", "log diameter"), length=L(600, 200, 6000, "长", "log length"), seed=N(1, 0, 9999, "随机种子", "random seed"), material=M("wood")), presets={"pyramid": {}, "single": dict(base=1, rows=1, diameter=300, length=1500), "timber": dict(base=8, rows=5, diameter=300, length=4000)})
def build(m, p):
    if p.rows > p.base: raise ValueError("rows cannot exceed base")
    r = random.Random(p.seed); d = p.diameter
    for j in range(p.rows):
        for i in range(p.base-j):
            q = d/2*(1 if j == 0 else r.uniform(.9, .995)); x = (i-(p.base-j-1)/2)*d; z = d/2+j*d*.866; l = p.length*r.uniform(.92, 1); o = r.uniform(-1, 1)*(p.length-l)/2; m.rod((x, o-l/2, z), (x, o+l/2, z), q, p.material, "logs/log", 14); m.rod((x, o-l/2-2, z), (x, o-l/2, z), q*.85, "wood_light", "ends/end", 14)
