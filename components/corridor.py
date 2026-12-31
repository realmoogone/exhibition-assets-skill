from exkit import *

META = dict(
    zh="连廊", en="covered walkway", category="heritage", mount="floor",
    tags=["连廊", "长廊", "廊道", "古建", "园林", "walkway", "gallery"],
    locked="Bays repeat; roof runs the full length.",
    params=dict(
        bays=N(4, 1, 10, "间数", "bays"),
        bay=L(2400, 1500, 3600, "每间宽", "bay width"),
        depth=L(1800, 1200, 4000, "廊宽", "depth"),
        height=L(2700, 2200, 4500, "檐口高", "eaves height"),
        bench=B(True, "坐凳栏杆", "bench rail"),
        back=B(False, "后墙", "back wall"),
        material=M("wood_dark"),
    ),
    presets={"open": {}, "wall-side": dict(back=True), "short": dict(bays=2), "red": dict(material="red", bays=4, bay=2700)},
)

def build(m, p):
    L_ = p.bays*p.bay
    if L_ > 11400: raise ValueError("corridor longer than 11.4 m; use fewer bays or a narrower bay")
    m.box(0, 0, 0, L_+400, p.depth+400, 120, "stone", "base")
    X = spread(p.bays+1, -L_/2, L_/2); Y = p.depth/2-90
    for x in X:
        for y in (-Y, Y): m.cyl(x, y, 120, 85, p.height-120, p.material, "columns/column")
        m.box(x, 0, p.height-200, 90, 2*Y-170, 160, p.material, "beams/cross")
    for y in (-Y, Y):
        for a, b in zip(X, X[1:]):
            m.box((a+b)/2, y, p.height-200, b-a-170, 80, 200, p.material, "beams/beam"); m.box((a+b)/2, y, p.height-460, b-a-170, 35, 50, p.material, "beams/frieze")
            for x in spread(max(2, round((b-a)/300)), a+260, b-260): m.box(x, y, p.height-410, 30, 30, 210, p.material, "beams/spindle")
            if p.bench and not (p.back and y > 0): m.box((a+b)/2, y, 480, b-a-170, 300, 50, "wood", "bench/seat"); m.box((a+b)/2, y, 120, b-a-170, 50, 360, p.material, "bench/apron")
    if p.back: m.box(0, Y+130, 120, L_, 90, p.height-120, "white", "wall")
    m.place(m.sub("tile-roof", length=min(12000, L_+600), span=p.depth+900, pitch=30, overhang=200), 0, 0, p.height, 0, "roof")
