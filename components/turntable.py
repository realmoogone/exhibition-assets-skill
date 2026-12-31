import math
from exkit import *

META = dict(
    zh="旋转展台", en="rotating platform", category="display", mount="floor",
    tags=["旋转展台", "转盘", "汽车展台", "地台", "产品发布", "turntable", "podium", "stage"],
    locked="Disc sits on a fixed base with one light line.",
    params=dict(
        diameter=L(3000, 400, 9000, "直径", "diameter"),
        height=L(250, 80, 900, "高", "height"),
        steps=N(1, 0, 4, "踏步圈数", "step rings"),
        light=B(True, "灯带", "light line"),
        backdrop=B(False, "弧形背板", "curved backdrop"),
        material=M("white"),
    ),
    presets={"car": dict(diameter=5000), "product": dict(diameter=900, height=850, steps=0), "stage": dict(steps=3, height=450), "backdrop": dict(backdrop=True)},
)

def build(m, p):
    R, H = p.diameter/2, p.height; n = 64; m.cyl(0, 0, 0, R*.97, H*.8, "dark", "base", n=n); m.cyl(0, 0, H*.8+4, R, H*.2-4, p.material, "disc", n=n)
    if p.light: m.cyl(0, 0, H*.8, R*.985, 4, "light", "light line", n=n)
    else: m.cyl(0, 0, H*.8, R*.95, 4, "dark", "gap", n=n)
    for i in range(p.steps): z = H*(p.steps-i)/(p.steps+1); q = R+10+300*i; m.loft([[(r*math.cos(2*math.pi*k/n), r*math.sin(2*math.pi*k/n), e) for k in range(n)] for r, e in ((q, 0), (q+300, 0), (q+300, z), (q, z))], p.material, "steps/ring", closed=True)
    if p.backdrop: q = R+350+300*p.steps; A = [math.radians(35+110*i/24) for i in range(25)]; m.ribbon([(q*math.cos(a), q*math.sin(a)) for a in A], [((q+90)*math.cos(a), (q+90)*math.sin(a)) for a in A], 0, max(2600, R*1.1), p.material, "backdrop")
