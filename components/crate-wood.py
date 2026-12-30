from exkit import *
META = dict(zh="木箱", en="wooden crate", category="props", mount="floor", tags=["木箱", "货箱", "老旧", "码头", "crate", "box"], locked="Corner posts inside, slatted sides.",
    params=dict(length=L(600, 200, 2000, "长", "length"), width=L(400, 200, 1500, "宽", "width"), height=L(350, 100, 1500, "高", "height"), slats=N(4, 1, 12, "板条数", "slats per side"), gap=L(12, 0, 60, "缝宽", "gap"), lid=B(False, "盖板", "lid"), brace=B(False, "斜撑", "diagonal brace"), material=M("wood")), presets={"open": {}, "closed": dict(lid=True, gap=2, brace=True, height=600, length=900, width=600), "fruit": dict(slats=3, gap=25, height=280, length=500, width=350)})
def build(m, p):
    t = 15; l, w, h = p.length, p.width, p.height; s = (h-(p.slats-1)*p.gap)/p.slats
    if s < 15: raise ValueError("too many slats or too much gap for this height")
    m.box(0, 0, 0, l-2*t, w-2*t, t, p.material, "bottom")
    with m.group("sides"):
        for i in range(p.slats):
            z = i*(s+p.gap)
            for k in (-1, 1): m.box(0, k*(w/2-t/2), z, l, t, s, p.material, "long-slat"); m.box(k*(l/2-t/2), 0, z, t, w-2*t, s, p.material, "short-slat")
        for i in (-1, 1):
            for j in (-1, 1): m.box(i*(l/2-t-20), j*(w/2-t-12), t, 40, 24, h-t, p.material, "post")
        if p.brace:
            for k in (-1, 1):
                y = k*(w/2+t/2)
                for i in (-1, 1): m.box(i*(l/2-30), y, 0, 60, t, h, p.material, "batten")
                m.prism([(-l/2+60, 0), (-l/2+120, 0), (l/2-60, h), (l/2-120, h)], y-t/2, y+t/2, p.material, "brace", "xz")
    if p.lid: m.box(0, 0, h, l, w+(2*t if p.brace else 0), t, p.material, "lid")
