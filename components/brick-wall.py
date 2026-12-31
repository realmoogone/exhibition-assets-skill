import random
from exkit import *

META = dict(
    zh="砖墙", en="brick wall", category="partition", mount="floor",
    tags=["砖墙", "残墙", "破损墙", "红砖", "老墙", "遗址", "brick wall", "ruin"],
    locked="Running bond; broken edge comes from the seed.",
    params=dict(
        length=L(2400, 500, 6000, "长", "length"),
        height=L(1500, 200, 3000, "高", "height"),
        brick=L(240, 150, 500, "砖长", "brick length"),
        ruin=N(0, 0, 90, "破损百分比", "ruin percent"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("brick"),
    ),
    presets={"intact": {}, "ruin": dict(ruin=60), "low": dict(height=500), "blocks": dict(brick=400, material="stone", height=1600)},
)

def build(m, p):
    g = random.Random(p.seed); b = p.brick; h = b*.25; t = b*.48; j = 8; n = max(1, round(p.length/(b+j))); rows = max(1, round(p.height/(h+j))); W = n*(b+j)-j; F = [g.uniform(.2, 1) for _ in range(6)]
    def lim(x): u = (x/W+.5)*4.999; i = int(max(0, min(4, u))); k = F[i]+(F[i+1]-F[i])*(u-i); return p.height*(1-p.ruin/100*k*1.05)
    if p.ruin == 0: m.box(0, 0, 0, W-10, t-14, rows*(h+j)-j-4, "concrete", "mortar")
    for r in range(rows):
        z = r*(h+j); o = (b+j)/2 if r % 2 else 0
        for i in range(n+(1 if o else 0)):
            a = max(-W/2, -W/2+i*(b+j)-o); c = min(W/2, -W/2+i*(b+j)-o+b); x = (a+c)/2
            if c-a < 20 or z and z+h*.5 > lim(x): continue
            m.box(x, 0, z, c-a, t, h, p.material, "bricks/brick")
