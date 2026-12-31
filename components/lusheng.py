import math
from exkit import *
from exkit.forms import settle

META = dict(
    zh="芦笙", en="mouth organ", category="instrument", mount="floor",
    tags=["芦笙", "笙", "苗族", "侗族", "民族乐器", "mouth organ"],
    locked="Pipes fan out from one wind chest.",
    params=dict(
        height=L(1500, 300, 4000, "高", "height"),
        pipes=N(6, 4, 10, "管数", "pipes"),
        stand=B(True, "支架", "stand"),
        material=M("bamboo"),
    ),
    presets={"display": {}, "giant": dict(height=3500, pipes=8), "small": dict(height=600)},
)

def build(m, p):
    H = p.height; b = H*.22 if p.stand else H*.02; r = H*.014; z = b+H*.1; m.loft([[(x, w*math.cos(a), z+w*.8*math.sin(a)) for a in (2*math.pi*k/14 for k in range(14))] for x, w in ((-H*.34, H*.008), (-H*.22, H*.012), (-H*.13, H*.035), (0, H*.045), (H*.1, H*.032), (H*.13, H*.01))], "wood_dark", "wind chest")
    for i in range(p.pipes): t = i/(p.pipes-1); x = H*(-.08+.15*t); h = H*(.55+.33*(1-abs(2*t-1))); m.tube([(x, (-1)**i*r*.9, z-H*.09), (x+H*.02*(t-.5), (-1)**i*r*.9, z+h*.5), (x+H*.1*(t-.5), (-1)**i*r*.9, z+h)], r*.8, p.material, "pipes/pipe", 10, r2=r*.6)
    for k in (.2, .45): m.box(0, 0, z+H*k, H*.2, r*5, H*.012, "red", "bands/band")
    if p.stand: m.cyl(0, 0, 0, H*.13, H*.02, "wood_dark", "stand/disc"); m.cyl(0, 0, H*.02, H*.012, z-H*.06, "wood_dark", "stand/post"); m.box(0, 0, z-H*.055, H*.12, H*.07, H*.022, "wood_dark", "stand/cradle")
    else: settle(m)
