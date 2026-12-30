import math
from exkit import *
META = dict(zh="窗棂隔断", en="lattice screen", category="partition", mount="floor", tags=["窗棂", "花窗", "隔断", "中式", "隔扇", "屏风", "lattice", "chinese screen"], locked="Bars share one thickness; traditional geometric patterns.", params=dict(panels=N(4, 1, 16, "扇数", "panels"), panel_width=L(600, 300, 1500, "单扇宽", "panel width"), height=L(2400, 600, 4500, "高", "height"), pattern=E("grid", ["grid", "bubu", "diagonal", "wan", "ladder"], "花型：方格、步步锦、斜格、灯笼框、直棂", "pattern: grid, stepped, diagonal, lantern frame, bars"), cell=L(120, 50, 400, "格距", "cell size"), bar=L(18, 8, 40, "棂条宽", "bar width"), frame=L(50, 25, 120, "边框宽", "frame width"), skirt=L(600, 0, 1200, "裙板高，0 为无", "solid lower panel, 0 for none"), material=M("wood_dark")), presets={"grid": {}, "stepped": dict(pattern="bubu"), "diagonal": dict(pattern="diagonal", skirt=0), "lantern": dict(pattern="wan"), "bars": dict(pattern="ladder", skirt=0, cell=80), "window": dict(panels=2, height=1200, skirt=0)})
def build(m, p):
    f, b, w = p.frame, p.bar, p.panel_width; sk = p.skirt
    if p.height-sk < 4*f+100: raise ValueError("skirt leaves no room for the lattice")
    for k in range(p.panels):
        c = -p.panels*w/2+(k+.5)*w; x0, x1, z0, z1 = c-w/2+f, c+w/2-f, (sk+f if sk else f), p.height-f
        with m.group(f"panel-{k+1}"):
            H = [[(x0, z0), (x1, z0), (x1, z1), (x0, z1)]]+([[(x0, f), (x1, f), (x1, sk), (x0, sk)]] if sk else [])
            m.prism([(c-w/2+1, 0), (c+w/2-1, 0), (c+w/2-1, p.height), (c-w/2+1, p.height)], -25, 25, p.material, "frame", "xz", H)
            if sk: m.box(c, 0, f, x1-x0, 16, sk-f, p.material, "skirt")
            W, h = x1-x0, z1-z0; nx, nz = max(1, round(W/p.cell)), max(1, round(h/p.cell)); V = lambda x, a, e: m.box(x, 0, a, b, 24, e-a, p.material, "bar"); U = lambda z, a, e: m.box((a+e)/2, 0, z-b/2, e-a, 20, b, p.material, "bar")
            if p.pattern in ("grid", "ladder"):
                for i in range(1, nx): V(x0+W*i/nx, z0, z1)
                for j in (range(1, nz) if p.pattern == "grid" else sorted({max(1, nz//4), nz-max(1, nz//4)}-{0, nz})): U(z0+h*j/nz, x0, x1)
            elif p.pattern == "bubu":
                n = max(1, min(int(W/2/p.cell), int(h/2/p.cell), 6))
                for i in range(1, n+1):
                    d = i*min(W, h)/2/(n+1); a, e, s, t = x0+d, x1-d, z0+d, z1-d; V(a, s, t); V(e, s, t); U(s, a, e); U(t, a, e); q = min(W, h)/2/(n+1)
                    for y0, y1 in ((s-q, s), (t, t+q)): V(c if i % 2 else c-W/6, y0, y1); (None if i % 2 else V(c+W/6, y0, y1))
                    zc = (z0+z1)/2; U(zc if i % 2 else zc-h/6, a-q, a); U(zc if i % 2 else zc-h/6, e, e+q)
            elif p.pattern == "wan":
                a, e, s, t = x0+W*.22, x1-W*.22, z0+h*.18, z1-h*.18; V(a, z0, z1); V(e, z0, z1); U(s, x0, x1); U(t, x0, x1); r = min(e-a, t-s)*.3
                for x in (a, e): pass
                g = max(2, round((t-s)/p.cell))
                for j in range(1, g): U(s+(t-s)*j/g, x0, a); U(s+(t-s)*j/g, e, x1)
                g = max(2, round((e-a)/p.cell))
                for j in range(1, g): V(a+(e-a)*j/g, z0, s); V(a+(e-a)*j/g, t, z1)
            else:
                st = p.cell*math.sqrt(2)
                for s in (-1, 1):
                    n = math.ceil((W+h)/st)
                    for i in range(1, n):
                        o = -h+i*st; e0, e1 = max(0, -o), min(h, W-o)
                        if e1-e0 < b*2: continue
                        g = lambda e: x0+o+e if s > 0 else x1-o-e
                        m.bar((g(e0), s*3, z0+e0), (g(e1), s*3, z0+e1), 14, b, p.material, "bar")
