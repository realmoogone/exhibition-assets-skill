import math
from exkit import *
META = dict(zh="围栏", en="fence", category="partition", mount="floor", tags=["围栏", "栅栏", "篱笆", "木围栏", "栏杆", "fence", "picket", "lattice", "竹篱笆", "木门", "百叶"], locked="Posts at bay ends, equal gaps worked out from the count.",
    params=dict(bays=N(3, 1, 30, "跨数", "bays"), bay_width=L(1800, 600, 3000, "单跨宽", "bay width"), height=L(1100, 300, 2400, "高", "height"), style=E("picket", ["picket", "horizontal", "lattice", "cross", "solid", "lattice-top", "bamboo", "stake", "woven", "shadowbox", "louvre"], "样式", "style"), line=E("flat", ["flat", "arch", "dip"], "顶边线形（立板类）", "top line of upright boards"), gate=B(False, "中间跨做门", "gate in the middle bay"), board=L(80, 20, 200, "板宽", "board width"), gap=L(50, 0, 300, "目标间隙", "target gap"), top=E("pointed", ["pointed", "round", "flat"], "板头（立板式）", "picket top"), post=L(90, 40, 200, "柱宽", "post size"), material=M("wood")),
    presets={"picket": {}, "white-round": dict(top="round", material="white"), "horizontal": dict(style="horizontal", height=1600, gap=25), "lattice": dict(style="lattice", board=35, gap=110), "ranch": dict(style="cross", bay_width=2400), "privacy": dict(style="solid", height=2000, board=140, material="wood_dark"), "arched": dict(line="arch", top="round", height=1300), "scalloped": dict(line="dip", material="white"), "lattice-top": dict(style="lattice-top", height=1800, board=120), "bamboo": dict(style="bamboo", height=1700, board=45, material="bamboo"), "stakes": dict(style="stake", height=1300, board=70, gap=15), "woven": dict(style="woven", height=1500, board=120, gap=6), "shadowbox": dict(style="shadowbox", height=1800, board=140, gap=70), "louvre": dict(style="louvre", height=1800, board=90, gap=20), "gate": dict(gate=True, line="arch")})
def build(m, p):
    W = p.bays*p.bay_width; q = p.post
    for x in spread(p.bays+1, -W/2, W/2): m.box(x, 0, 0, q, q, p.height+40, p.material, "posts/post"); m.loft([[(x+i*(q/2+a), j*(q/2+a), z) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, z in ((10, p.height+40), (10, p.height+55), (-q*.35, p.height+85))], p.material, "posts/cap")
    u = p.bay_width-q; b = min(p.board, u/3); z0 = 60; h = p.height-z0
    if p.gate and p.bays % 2 == 0: raise ValueError("a gate needs an odd number of bays")
    def rail(c, z, r, d=40): m.box(c, 0, z, u, d, r, p.material, "rail")
    def lattice(c, z0, z1):
        bb = min(b, 45); st = (p.gap+bb)*math.sqrt(2); H = z1-z0; n = math.ceil((u+H)/st); a0, a1 = c-u/2, c+u/2
        for s in (-1, 1):
            for i in range(1, n):
                x = a0-H+i*st; e0 = max(0, a0-x); e1 = min(H, a1-x)
                if e1-e0 < bb*1.5: continue
                f = lambda e: (x+e if s > 0 else a0+a1-x-e); m.bar((f(e0), s*6, z0+e0), (f(e1), s*6, z0+e1), 12, bb, p.material, "lattice")
    for k in range(p.bays):
        c = -W/2+(k+.5)*p.bay_width; top = lambda x: p.height-(0 if p.line == "flat" else p.height*.22*((2*(x-c)/u)**2 if p.line == "arch" else 1-(2*(x-c)/u)**2)); gate = p.gate and k == p.bays//2
        with m.group("gate" if gate else "bays"):
            if p.style in ("picket", "solid", "shadowbox"):
                g = 0 if p.style == "solid" else p.gap; n = max(1, round((u-g)/(b+g))); n += gate and n % 2; s = (u-n*b)/(n+1) if g else 0; bw = b if s > 0 or not g else u/n*.9; s = (u-n*bw)/(n+1); bw = u/n if not g else bw; s = 0 if not g else s; t = p.top if p.style == "picket" else "flat"
                for i in range(n):
                    x = c-u/2+s+bw/2+i*(bw+s); z1 = top(x); o = {"flat": [(x+bw/2, z1), (x-bw/2, z1)], "pointed": [(x+bw/2, z1-bw*.6), (x, z1), (x-bw/2, z1-bw*.6)], "round": circle(bw/2, 9, x, z1-bw/2, 0, 180)}[t]; m.prism([(x-bw/2, z0), (x+bw/2, z0)]+o, -35, -15, p.material, "picket", "xz")
                    if p.style == "shadowbox" and i < n-1: x += (bw+s)/2; m.box(x, 25, z0, bw, 20, top(x)-z0, p.material, "picket-back")
                low = min(top(c), top(c+u/2))
                for z in (z0+h*.15, z0+(low-z0)*.75): m.box(c, 0, z, u, 30, 70, p.material, "rail")
                if gate: m.bar((c-u/2+20, 0, z0+h*.15+70), (c-20, 0, z0+(low-z0)*.75), 28, 60, p.material, "brace"); m.bar((c+u/2-20, 0, z0+h*.15+70), (c+20, 0, z0+(low-z0)*.75), 28, 60, p.material, "brace"); [m.box(c+i*(u/2-90), -42, z0+h*.15+20, 180, 8, 30, "metal_black", "hinge") for i in (-1, 1)]
            elif p.style in ("bamboo", "stake"):
                n = max(2, round((u-p.gap)/(b+(p.gap if p.style == "stake" else 0)))); d = (u-b)/(n-1)
                for i in range(n):
                    x = c-u/2+b/2+i*d; j = (i*7+k*3) % 5
                    if p.style == "bamboo": m.cyl(x, -b*.6, z0, min(b, d)/2, top(x)-z0, p.material, "pole", n=8)
                    else: z1 = top(x)*(.9+.025*j); m.lathe([(b*.5, 0), (b*(.42+.02*j), z1-b), (b*.12, z1)], x, -b*.6, p.material, "stake", 7)
                for z in (z0+h*.18, z0+h*.72*(1 if p.line == "flat" else .8)):
                    if p.style == "bamboo": m.rod((c-u/2, b*.35, z), (c+u/2, b*.35, z), b*.45, p.material, "rail", 8)
                    else: rail(c, z, 60, 45)
            elif p.style == "woven":
                n = max(1, round((h+p.gap)/(b+p.gap))); e = (h-(n-1)*p.gap)/n; v = max(2, 2*round(u/700)); X = spread(v+1, c-u/2, c+u/2)
                for x in X[1:-1]: m.box(x, 0, z0-20, 34, 24, h+20, p.material, "upright")
                for i in range(n):
                    s = 1 if i % 2 else -1; P = []
                    for a, x in enumerate(X): P.append((x, 0 if a in (0, v) else s*22*(-1)**a))
                    Q = [(x0+(x1-x0)*t, y0+(y1-y0)*(3*t*t-2*t**3)) for (x0, y0), (x1, y1) in zip(P, P[1:]) for t in (0, .33, .67)]+[P[-1]]; m.ribbon([(x, y-5) for x, y in Q], [(x, y+5) for x, y in Q], z0+i*(e+p.gap), z0+i*(e+p.gap)+e, p.material, "board")
            elif p.style in ("horizontal", "louvre"):
                n = max(1, round((h+p.gap)/(b+p.gap))); s = (h-n*b)/max(1, n-1)
                if n > 1 and s < 0: n -= 1; s = (h-n*b)/max(1, n-1)
                for i in range(n):
                    z = z0+i*(b+s)
                    if p.style == "horizontal": m.box(c, 0, z, u, 22, b, p.material, "board")
                    else: m.prism([(-b*.35, z), (-b*.35+14, z), (b*.35, z+b-8), (b*.35, z+b), (b*.35-14, z+b), (-b*.35, z+8)], c-u/2, c+u/2, p.material, "louvre", "yz")
            elif p.style == "lattice-top":
                zt = z0+h*.68; n = max(1, round(u/b)); rail(c, zt, 50); rail(c, p.height-40, 40); lattice(c, zt+50, p.height-40)
                for i in range(n): m.box(c-u/2+(i+.5)*u/n, 0, z0, u/n-3, 20, zt-z0, p.material, "board")
            else:
                r = min(60, h*.12); rail(c, z0, r); rail(c, p.height-r, r)
                if p.style == "cross":
                    for s in (-1, 1): m.bar((c-s*u/2, s*8, z0+r), (c+s*u/2, s*8, p.height-r), 16, 60, p.material, "cross", (0, 0, 1))
                else: lattice(c, z0+r, p.height-r)
