import math
from exkit import *

META = dict(
    zh="玻璃罩", en="glass dome", category="display", mount="surface",
    tags=["玻璃罩", "钟形罩", "文物", "标本", "展示罩", "glass dome", "cloche", "bell jar"],
    locked="Glass 4 mm; dome is a half sphere.",
    params=dict(
        diameter=L(300, 60, 1500, "直径", "diameter"),
        height=L(450, 80, 2000, "高", "height"),
        base=L(30, 10, 200, "座高", "base height"),
        mount=B(False, "内部托架", "object mount"),
        material=M("wood_dark"),
    ),
    presets={"dome": {}, "specimen": dict(mount=True, height=600), "low": dict(height=260, diameter=400)},
)

def build(m, p):
    r, b = p.diameter/2, p.base; H = max(p.height, b+r+10); m.lathe([(r+20, 0), (r+20, b*.7), (r+12, b)], mat=p.material, name="base", n=48); z = H-r; O = [(r, b), (r, z)]+[(r*math.cos(math.pi/2*i/9), z+r*math.sin(math.pi/2*i/9)) for i in range(1, 9)]+[(1, H)]; t = min(4, r*.05); I = [(max(.6, a-t), e-(t if i == len(O)-1 else t*(i-1)/9 if i > 1 else 0)) for i, (a, e) in enumerate(O)]; q = lambda r_, e: [(r_*math.cos(2*math.pi*k/48), r_*math.sin(2*math.pi*k/48), e) for k in range(48)]; m.loft([q(*v) for v in O]+[q(*v) for v in I[::-1]], "glass", "dome", closed=True)
    if p.mount: m.cyl(0, 0, b, r*.3, 12, "metal", "mount/foot"); m.cyl(0, 0, b+12, 4, (H-b)*.45, "metal", "mount/rod", n=12); m.cyl(0, 0, b+12+(H-b)*.45, r*.16, 6, "metal", "mount/plate")
