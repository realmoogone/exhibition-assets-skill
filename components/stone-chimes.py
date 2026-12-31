from exkit import *

META = dict(
    zh="编磬", en="stone chimes", category="instrument", mount="floor",
    tags=["编磬", "磬", "礼乐", "编钟", "出土文物", "古代乐器", "chimes"],
    locked="Stones shrink evenly from left to right.",
    params=dict(
        stones=N(8, 1, 16, "每排磬数", "stones per row"),
        rows=N(2, 1, 3, "排数", "rows"),
        length=L(2600, 800, 6000, "架长", "frame length"),
        height=L(1700, 700, 3000, "架高", "frame height"),
        material=M("wood_dark"),
    ),
    presets={"double": {}, "single": dict(rows=1, height=1100), "long": dict(stones=12, length=4200), "one": dict(stones=1, rows=1, length=900, height=1100)},
)

def build(m, p):
    W, H = p.length, p.height; s = 80
    for i in (-1, 1): m.box(i*(W/2-s/2), 0, 60, s, s, H-60, p.material, "frame/post"); m.box(i*(W/2-s/2), 0, 0, s*1.6, H*.34, 60, p.material, "frame/foot"); m.lathe([(s*.35, H), (s*.55, H+50), (s*.3, H+100), (1, H+120)], i*(W/2-s/2), 0, "brass", "frame/finial", 16)
    for r in range(p.rows):
        zt = 60+(H-60)*(r+1)/p.rows-90; m.box(0, 0, zt, W-2*s, 60, 90, p.material, "frame/beam"); w = (W-2*s)/p.stones
        for i in range(p.stones):
            k = min(w*.86, (H-60)/p.rows*1.05)*(1-.45*i/max(1, p.stones-1)); x = -W/2+s+w*(i+.5); t = zt-60
            m.prism([(x+a*k, t+b*k) for a, b in ((-.5, -.3), (-.42, -.42), (-.1, -.2), (.2, -.25), (.42, -.52), (.5, -.42), (.08, 0), (-.08, .02))], -k*.05, k*.05, "stone", "stones/stone", "xz"); m.rod((x, 0, t-k*.05), (x, 0, zt), 5, "rope", "stones/cord", 6)
