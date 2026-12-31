import math
from exkit import *
META = dict(zh="太湖石", en="scholar's rock with holes", category="outdoor", mount="floor", tags=["太湖石", "假山", "石头", "瘦皱漏透", "园林", "庭院", "赏石", "scholar rock", "taihu"], locked="Five sculpted forms, open right through and finished on every side. Width, depth and height stretch separately; keep each within about 40 percent of the form's own proportion.",
    params=dict(form=E("upright", ["upright", "leaning", "peak", "low", "mountain"], "石形：立峰、欹侧、瘦峰、卧石、连峰", "form"), width=L(1440, 120, 6000, "宽", "width"), depth=L(730, 80, 4000, "深", "depth"), height=L(2300, 150, 8000, "高", "height"), base=B(False, "木座", "wooden stand")),
    presets={"upright": {}, "leaning": dict(form="leaning", width=1690, depth=720, height=2470), "peak": dict(form="peak", width=1060, depth=710, height=2580), "low": dict(form="low", width=2470, depth=860, height=1280), "mountain": dict(form="mountain", width=2220, depth=790, height=1930), "desk": dict(form="leaning", width=230, depth=110, height=330, base=True)})

def build(m, p):
    w, d, h = p.width, p.depth, p.height; b = max(18, h*.13) if p.base else 0
    m.asset("taihu-"+p.form, 0, 0, b*.86, w, d, h-b*.86, "rock")
    if p.base:
        o = lambda k: [(x, y) for x, y in rrect(w*.98*k, d*1.25*k, d*.45*k, 6)]
        m.loft([[(x, y, z) for x, y in o(k)] for k, z in ((.93, b*.22), (.97, b*.3), (.9, b*.42), (.9, b*.62), (1, b*.8), (1, b*.96), (.96, b))], "wood_dark", "stand/body")
        for i in (-1, 1):
            for j in (-1, 1): m.prism([(-b*.5, 0), (b*.36, 0), (b*.5, b*.24), (-b*.5, b*.24)] if i > 0 else [(b*.5, 0), (-b*.36, 0), (-b*.5, b*.24), (b*.5, b*.24)], j*d*.36-b*.18, j*d*.36+b*.18, "wood_dark", "stand/foot", "xz"); q = m.parts[-1]; q.verts = [(x+i*w*.32, y, z) for x, y, z in q.verts]
