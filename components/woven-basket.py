import math, random
from exkit import *
from exkit.forms import blob

META = dict(
    zh="箩筐", en="woven basket", category="props", mount="floor",
    tags=["箩筐", "竹筐", "篮子", "农具", "编织", "麻袋", "basket", "bamboo"],
    locked="Weave bands follow the height.",
    params=dict(
        diameter=L(450, 120, 1500, "口径", "rim diameter"),
        height=L(380, 80, 1200, "高", "height"),
        taper=N(78, 40, 110, "底口比例百分比", "base as percent of rim"),
        bands=N(9, 2, 24, "编条数", "weave bands"),
        staves=N(20, 8, 48, "竖条数", "staves"),
        handle=B(False, "提梁", "handle"),
        content=E("none", ["none", "grain", "balls"], "内容物", "content"),
        material=M("bamboo"),
    ),
    presets={"empty": {}, "grain": dict(content="grain"), "handle": dict(handle=True, diameter=320, height=220), "fruit": dict(content="balls")},
)

def build(m, p):
    R, H = p.diameter/2, p.height; k = p.taper/100; ra = lambda z: R*(k+(1-k)*z/H); m.cyl(0, 0, 0, R*k*1.02, 12, p.material, "bottom")
    for i in range(p.bands): z = 12+(H-30)*(i+.5)/p.bands; h = (H-30)/p.bands*.8; r = ra(z)+(3 if i % 2 else -1); m.loft([[(q*math.cos(2*math.pi*j/36), q*math.sin(2*math.pi*j/36), e) for j in range(36)] for q, e in ((r, z-h/2), (r+2, z+h/2), (r-4, z+h/2), (r-6, z-h/2))], p.material, "weave/band", closed=True)
    for i in range(p.staves): a = 2*math.pi*i/p.staves; m.bar((ra(0)*math.cos(a), ra(0)*math.sin(a), 0), (ra(H)*math.cos(a), ra(H)*math.sin(a), H-6), 14, 8, p.material, "weave/stave", (math.cos(a), math.sin(a), 0))
    m.tube([(R*math.cos(2*math.pi*i/36), R*math.sin(2*math.pi*i/36), H-10) for i in range(36)], 11, p.material, "rim", 8, closed=True)
    if p.handle: m.tube([(R*math.cos(math.pi*i/14), 0, H-10+R*1.1*math.sin(math.pi*i/14)) for i in range(15)], 10, p.material, "handle", 8)
    if p.content == "grain": m.lathe([(ra(H*.7)-9, H*.7), (ra(H*.85)-9, H*.85), (R*.5, H*.98), (1, H*1.04)], mat="wood_light", name="grain", n=30)
    if p.content == "balls": g = random.Random(3); b = R*.27; [blob(m, x, y, H*.86+z, b, b, b, g, .03, "#c8452f", "fruit", 1) for x, y, z in [(0, 0, b*.7)]+[(R*.58*math.cos(a), R*.58*math.sin(a), 0) for a in (2*math.pi*i/6 for i in range(6))]]
