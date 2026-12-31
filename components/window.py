import math
from exkit import *
META = dict(zh="窗", en="window", category="opening", mount="floor", tags=["窗", "窗户", "拱窗", "花格窗", "老虎窗", "window"], locked="Muntins share one width. Drawn standing on its own sill line at z = 0.", params=dict(width=L(1200, 400, 6000, "宽", "width"), height=L(1500, 400, 4000, "高", "height"), columns=N(2, 1, 12, "分格列", "columns"), rows=N(3, 1, 12, "分格行", "rows"), head=E("flat", ["flat", "arch", "gothic"], "窗头", "head shape"), frame=L(60, 25, 150, "框宽", "frame width"), muntin=L(25, 10, 60, "分格条宽", "muntin width"), depth=L(100, 40, 400, "厚", "depth"), sill=B(True, "窗台", "sill"), material=M("white")), presets={"casement": {}, "arch": dict(head="arch", height=2000), "gothic": dict(head="gothic", width=900, height=2200, material="wood_dark"), "grid": dict(columns=4, rows=5, material="metal_black", muntin=15), "picture": dict(columns=1, rows=1, width=2400)})
def build(m, p):
    w, h, f, z = p.width/2, p.height, p.frame, 40 if p.sill else 0
    def shape(o):
        a = w-o; 
        if p.head == "flat": return [(-a, z+o), (a, z+o), (a, h-o), (-a, h-o)]
        if p.head == "arch": s = h-w; top = [(a*math.cos(math.pi*k/24), s+a*math.sin(math.pi*k/24)) for k in range(25)]
        else:
            s = h-w*math.sqrt(3); R = 2*w-o; e = math.acos(w/R); top = [(-w+R*math.cos(e*k/12), s+R*math.sin(e*k/12)) for k in range(13)]; top += [(-x, y) for x, y in top[-2::-1]]
        if s < z+o+50: raise ValueError("height too small for this head shape and width")
        return [(-a, z+o), (a, z+o)]+top
    I = shape(f); m.prism(shape(0), -p.depth/2, p.depth/2, p.material, "frame", "xz", [I]); m.prism(shape(f-5), -4, 4, "glass", "glass", "xz")
    def span(t, ax):
        q = []
        for a, b in zip(I, I[1:]+I[:1]):
            if (a[ax]-t)*(b[ax]-t) < 0: q.append(a[1-ax]+(b[1-ax]-a[1-ax])*(t-a[ax])/(b[ax]-a[ax]))
        return min(q), max(q)
    b = p.muntin
    for i in range(1, p.columns):
        x = -w+f+(2*w-2*f)*i/p.columns; e = min(span(x-b/2+.01, 0)[1], span(x+b/2-.01, 0)[1]); m.box(x, 0, z+f, b, 40, e-z-f, p.material, "muntins/bar")
    for j in range(1, p.rows):
        t = z+f+(h-z-2*f)*j/p.rows; a, e = span(t+b/2, 1)
        if e-a > 60: m.box((a+e)/2, 0, t-b/2, e-a, 36, b, p.material, "muntins/bar")
    if p.sill: m.box(0, -25, 0, 2*w+80, p.depth+50, 40, p.material, "sill")
