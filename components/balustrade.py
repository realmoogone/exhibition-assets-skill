from exkit import *

META = dict(
    zh="栏杆", en="balustrade", category="barrier", mount="floor",
    tags=["栏杆", "护栏", "楼梯扶手", "阳台", "石栏杆", "围栏", "balustrade", "railing"],
    locked="Posts at both ends and at even bays.",
    params=dict(
        length=L(3000, 500, 12000, "长", "length"),
        height=L(1050, 500, 1500, "高", "height"),
        style=E("bars", ["bars", "lattice", "stone", "cable", "panel"], "样式", "style"),
        bay=L(1200, 500, 2400, "柱距", "post spacing"),
        material=M("wood_dark"),
    ),
    presets={"bars": dict(material="metal_black"), "lattice": dict(style="lattice"), "stone": dict(style="stone", material="stone", bay=1500), "cable": dict(style="cable", material="metal"), "panel": dict(style="panel", material="white")},
)

def build(m, p):
    n = max(1, round(p.length/p.bay)); s = {"stone": 180, "lattice": 90, "bars": 40, "cable": 50, "panel": 70}[p.style]; X = spread(n+1, -p.length/2+s/2, p.length/2-s/2); H = p.height; t = 55 if p.style != "stone" else 120
    for x in X:
        m.box(x, 0, 0, s, s, H if p.style != "stone" else H-80, p.material, "posts/post")
        if p.style == "stone": m.lathe([(s*.4, H-80), (s*.55, H-30), (s*.5, H+60), (s*.2, H+130), (1, H+140)], x, 0, p.material, "posts/finial", 20)
    for a, b in zip(X, X[1:]):
        c, w = (a+b)/2, b-a-s; m.box(c, 0, H-t-20, w, t*.9, t, p.material, "rails/top")
        if p.style == "bars": m.box(c, 0, 90, w, 30, 30, p.material, "rails/bottom"); k = max(1, round(w/110)-1); [m.box(a+s/2+w*(i+1)/(k+1), 0, 120, 14, 14, H-t-140, p.material, "bars/bar") for i in range(k)]
        elif p.style == "cable": k = 7; [m.rod((a+s/2, 0, 90+(H-t-160)*i/(k-1)), (b-s/2, 0, 90+(H-t-160)*i/(k-1)), 3, p.material, "cables/cable", 8) for i in range(k)]
        elif p.style == "panel": m.box(c, 0, 80, w, 20, H-t-140, p.material, "panels/panel")
        elif p.style == "stone": m.box(c, 0, 60, w, 80, H*.52, p.material, "panels/panel"); m.box(c, 0, 0, w, 140, 60, p.material, "rails/bottom"); [m.box(a+s/2+w*f, 0, 60+H*.52, 110, 80, H-t-80-H*.52, p.material, "panels/block") for f in (.25, .75)]
        else:
            m.box(c, 0, 100, w, 40, 45, p.material, "rails/bottom"); z0, z1 = 145, H-t-20; k = max(2, round(w/220)); h = z1-z0
            for f in (.33, .67): m.box(c, 0, z0+h*f-12, w, 24, 24, p.material, "lattice/rail")
            for i in range(1, k): x = a+s/2+w*i/k; m.box(x, 0, z0, 24, 24, h*.33-12, p.material, "lattice/bar"); m.box(x, 0, z0+h*.67+12, 24, 24, h*.33-12, p.material, "lattice/bar")
            for i in range(k): x = a+s/2+w*(i+.5)/k; m.box(x, 0, z0+h*.33+12, 24, 24, h*.34-24, p.material, "lattice/bar")
