import math
from exkit import *
META = dict(zh="围栏", en="fence", category="partition", mount="floor", tags=["围栏", "栅栏", "篱笆", "木围栏", "栏杆", "fence", "picket", "lattice"], locked="Posts at bay ends, equal gaps worked out from the count.",
    params=dict(bays=N(3, 1, 30, "跨数", "bays"), bay_width=L(1800, 600, 3000, "单跨宽", "bay width"), height=L(1100, 300, 2400, "高", "height"), style=E("picket", ["picket", "horizontal", "lattice", "cross", "solid"], "样式", "style"), board=L(80, 20, 200, "板宽", "board width"), gap=L(50, 0, 300, "目标间隙", "target gap"), top=E("pointed", ["pointed", "round", "flat"], "板头（立板式）", "picket top"), post=L(90, 40, 200, "柱宽", "post size"), material=M("wood")),
    presets={"picket": {}, "white-round": dict(top="round", material="white"), "horizontal": dict(style="horizontal", height=1600, gap=25), "lattice": dict(style="lattice", board=35, gap=110), "ranch": dict(style="cross", bay_width=2400), "privacy": dict(style="solid", height=2000, board=140, material="wood_dark")})
def build(m, p):
    W = p.bays*p.bay_width; q = p.post
    for x in spread(p.bays+1, -W/2, W/2): m.box(x, 0, 0, q, q, p.height+40, p.material, "posts/post"); m.loft([[(x+i*(q/2+a), j*(q/2+a), z) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, z in ((10, p.height+40), (10, p.height+55), (-q*.35, p.height+85))], p.material, "posts/cap")
    u = p.bay_width-q; b = min(p.board, u/3); z0 = 60; h = p.height-z0
    for k in range(p.bays):
        c = -W/2+(k+.5)*p.bay_width
        with m.group("bays"):
            if p.style in ("picket", "solid"):
                g = 0 if p.style == "solid" else p.gap; n = max(1, round((u-g)/(b+g))); s = (u-n*b)/(n+1) if g else 0; bw = b if g else u/n; t = "flat" if p.style == "solid" else p.top
                for i in range(n):
                    x = c-u/2+s+bw/2+i*(bw+s); z1 = p.height; o = {"flat": [(x+bw/2, z1), (x-bw/2, z1)], "pointed": [(x+bw/2, z1-bw*.6), (x, z1), (x-bw/2, z1-bw*.6)], "round": circle(bw/2, 11, x, z1-bw/2, 0, 180)}[t]; m.prism([(x-bw/2, z0), (x+bw/2, z0)]+o, -q*.2-20, -q*.2, p.material, "picket", "xz")
                for z in (z0+h*.15, z0+h*.75): m.box(c, -q*.2+15, z, u, 30, 70, p.material, "rail")
            elif p.style == "horizontal":
                n = max(1, round((h+p.gap)/(b+p.gap))); s = (h-n*b)/max(1, n-1)
                if n > 1 and s < 0: n -= 1; s = (h-n*b)/max(1, n-1)
                for i in range(n): m.box(c, 0, z0+i*(b+s), u, 22, b, p.material, "board")
            else:
                r = min(60, h*.12)
                for z in (z0, p.height-r): m.box(c, 0, z, u, 40, r, p.material, "rail")
                a0, a1, B0, B1 = c-u/2, c+u/2, z0+r, p.height-r
                if p.style == "cross":
                    for s in (-1, 1): m.bar((c-s*u/2, s*8, B0), (c+s*u/2, s*8, B1), 16, 60, p.material, "cross", (0, 0, 1))
                else:
                    st = (p.gap+b)*math.sqrt(2); H = B1-B0; n = math.ceil((u+H)/st)
                    for s in (-1, 1):
                        for i in range(1, n):
                            x = a0-H+i*st; e0 = max(0, a0-x); e1 = min(H, a1-x)
                            if e1-e0 < b*1.5: continue
                            f = lambda e: (x+e if s > 0 else a0+a1-x-e); m.bar((f(e0), s*6, B0+e0), (f(e1), s*6, B0+e1), 12, b, p.material, "lattice")
