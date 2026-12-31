from exkit import *

META = dict(
    zh="歇山 / 庑殿屋顶", en="hipped roof", category="heritage", mount="surface",
    tags=["屋顶", "庑殿", "攒尖", "翘角", "飞檐", "瓦", "古建", "中式屋顶", "hip roof", "upturned eaves"],
    locked="Slopes sag and corners lift; tile rows run straight down each slope.",
    params=dict(
        length=L(5000, 1200, 20000, "长", "length"),
        depth=L(3600, 1200, 12000, "进深", "depth"),
        rise=L(1500, 300, 6000, "举高", "rise"),
        lift=L(420, 0, 1500, "翼角起翘", "corner lift"),
        tile=L(260, 140, 800, "瓦垄间距", "tile row spacing"),
        ridge=B(True, "正脊吻兽", "ridge ends"),
        material=M("tile"),
    ),
    presets={"hall": {}, "square": dict(length=3600, lift=500), "flat-eaves": dict(lift=0), "golden": dict(material="brass")},
)

def build(m, p):
    A, B_, H = p.length/2, p.depth/2, p.rise; sw = A < B_
    if sw: raise ValueError("length must not be smaller than depth")
    r = max(60, A-B_); z0 = 60; a = lambda t: A+(r-A)*t; b = lambda t: B_+(40-B_)*t; Z = lambda t, c: z0+H*t**1.45+p.lift*(1-t)**2.5*min(1, c)**4; n = 8
    def ring(t, d=0):
        P = []
        for x0, y0, x1, y1 in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)):
            for i in range(n): s = i/n; x, y = x0+(x1-x0)*s, y0+(y1-y0)*s; P.append((x*a(t), y*b(t), Z(t, abs(2*s-1))+d))
        return P
    m.loft([ring(0, -60)]+[ring(t) for t in (0, .12, .3, .55, .8, 1)], p.material, "deck"); q = min(34, p.tile*.16)
    def row(P, k): m.tube(P, q, p.material, k, 4)
    for k in (-1, 1):
        for x in spread(max(2, round(2*(A-100)/p.tile)+1), -A+100, A-100):
            e = 1 if abs(x) <= r else (A-abs(x))/(A-r); e *= .985
            if e > .07: row([(x, k*(b(t)+(12 if t == 0 else 0)), Z(t, abs(x)/a(t))+4) for t in (0, e*.3, e*.65, e)], "tiles/front")
        for y in spread(max(2, round(2*(B_-100)/p.tile)+1), -B_+100, B_-100):
            e = min(1, (B_-abs(y))/(B_-40))*.985
            if e > .07: row([(k*(a(t)+(12 if t == 0 else 0)), y, Z(t, abs(y)/b(t))+4) for t in (0, e*.3, e*.65, e)], "tiles/side")
        for i in (-1, 1): m.tube([(k*A*1.03, i*B_*1.04, Z(0, 1)+p.lift*.4+20)]+[(k*a(t), i*b(t), Z(t, 1)+20) for t in (0, .12, .3, .6, 1)], 52, p.material, "ridges/hip", 6)
    top = z0+H
    if r > 100:
        m.box(0, 0, top-40, 2*r+120, 100, 220, p.material, "ridges/main")
        if p.ridge: u = min(420, H*.3); [m.tube([(i*(r-u*.3), 0, top+170), (i*(r+40), 0, top+180+u*.25), (i*(r+30), 0, top+180+u*.7), (i*(r-u*.25), 0, top+180+u)], 60, p.material, "ridges/end", 8, r2=16) for i in (-1, 1)]
    elif p.ridge: s = min(260, H*.18); m.lathe([(s*.8, top-60), (s*.9, top+s*.3), (s*.4, top+s*.6), (s*.65, top+s*1.2), (s*.45, top+s*1.7), (1, top+s*2.4)], mat=p.material, name="ridges/finial", n=16)
