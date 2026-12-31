import math, random
from exkit import *
from exkit.forms import branches, blob

META = dict(
    zh="树", en="tree", category="plant", mount="floor",
    tags=["树", "乔木", "行道树", "绿植", "景观", "庭院", "枯树", "tree"],
    locked="Branching comes from the seed; faceted crown.",
    params=dict(
        height=L(5000, 800, 15000, "高", "height"),
        spread=L(3200, 300, 10000, "冠幅", "crown spread"),
        type=E("broadleaf", ["broadleaf", "conifer", "bare", "columnar"], "树形", "type"),
        branches_=N(3, 1, 4, "分枝级数", "branching levels"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("leaf", "树冠", "crown"),
    ),
    presets={"broadleaf": {}, "conifer": dict(type="conifer", spread=2400), "bare": dict(type="bare"), "columnar": dict(type="columnar", spread=1400), "autumn": dict(material="#c9772b", seed=8)},
)

def build(m, p):
    g = random.Random(p.seed); H, S = p.height, p.spread; r = H*.022
    if p.type == "conifer":
        m.rod((0, 0, 0), (0, 0, H*.9), r, "wood_dark", "trunk", 10, r2=r*.3); n = 3+p.branches_*2
        for i in range(n): a = H*(.14+.72*i/n); b = min(H, a+H*1.35/n); q = S/2*(1-.82*i/n); m.loft([[(e*q*(1 if k % 2 else .82)*math.cos(math.pi*k/9+i), e*q*(1 if k % 2 else .82)*math.sin(math.pi*k/9+i), z) for k in range(18)] for e, z in ((1, a), (.96, a+H*.012), (.08 if i < n-1 else .01, b))], p.material, "crown/tier"); m.parts[-1].crease = .995
    elif p.type == "columnar": m.rod((0, 0, 0), (0, 0, H*.3), r, "wood_dark", "trunk", 10); [blob(m, g.uniform(-.06, .06)*S, g.uniform(-.06, .06)*S, H*(.28+.6*i/(p.branches_+1)), S*.45*(1-.12*i), S*.45*(1-.12*i), H*.2*(1 if i < p.branches_+1 else .6), g, .06, p.material, "crown/part", 2) for i in range(p.branches_+1)]
    else:
        tips = branches(m, (0, 0, 0), (g.uniform(-.06, .06), g.uniform(-.06, .06), 1), H*(.34 if p.type == "broadleaf" else .3), r, p.branches_+(1 if p.type == "bare" else 0), g, 3, .75*S/H*1.5)
        if p.type == "broadleaf":
            for i in range(7): a = 2.4*i; q = S*.27*(0 if i == 0 else 1); blob(m, q*math.cos(a), q*math.sin(a), H*(.76 if i == 0 else .6+.05*(i % 3)), S*.25, S*.25, H*.18, g, .1, p.material, "crown/part", 2)
