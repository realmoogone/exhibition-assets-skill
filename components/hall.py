from exkit import *

META = dict(
    zh="殿堂 / 祠堂", en="timber hall", category="heritage", mount="floor",
    tags=["祠堂", "殿堂", "大殿", "古建", "寺庙", "戏楼", "茶馆", "门屋", "temple", "ancestral hall"],
    locked="Bays widen in the middle; columns, doors and roof follow the grid. Not a survey of a real building.",
    params=dict(
        bays=N(3, 1, 7, "开间数", "bays"),
        bay=L(3000, 1800, 5000, "次间宽", "side bay"),
        depth=L(4800, 2400, 9000, "进深", "depth"),
        height=L(3300, 2400, 6000, "檐柱高", "column height"),
        base=L(450, 0, 1500, "台基高", "base height"),
        front=E("doors", ["doors", "open"], "正面：隔扇、敞开", "front"),
        back=B(True, "后墙与山墙", "back and side walls"),
        material=M("red"),
    ),
    presets={"three-bay": {}, "five-bay": dict(bays=5, height=3800), "open": dict(front="open", back=False), "tea-house": dict(bays=3, material="wood_dark", base=200)},
)

def build(m, p):
    n = p.bays; W = [p.bay*(1.2 if i == n//2 and n % 2 else 1) for i in range(n)]; T = sum(W); X = [-T/2]; [X.append(X[-1]+w) for w in W]; D, H, z = p.depth, p.height, p.base; c = max(200, p.bay*.085)
    if z:
        m.box(0, 0, 0, T+1400, D+1400, z, "stone", "base/platform"); k = max(1, round(z/165)); [m.box(0, -D/2-700-280*(k-i-.5), 0, W[n//2], 280, z*(i+1)/(k+1), "stone", "base/step") for i in range(k)]
    for x in X:
        for y in (-D/2, D/2): m.cyl(x, y, z-(5 if z else 0), c*.8, 110+(5 if z else 0), "stone", "columns/plinth", r2=c*.62); m.cyl(x, y, z+110, c/2, H-110, p.material, "columns/column", n=16); m.box(x, y, z+H, c*1.1, c*1.6, 120, "wood", "brackets/block"); m.box(x, y, z+H+120, c*1.7, c*2.6, 120, "wood", "brackets/arm")
    for y in (-D/2, D/2):
        for a, b in zip(X, X[1:]):
            m.box((a+b)/2, y, z+H-340, b-a-c*.9, c*.55, 300, p.material, "beams/beam")
            for i in (1, 2): x = a+(b-a)*i/3; m.box(x, y, z+H, c*.9, c*1.3, 120, "wood", "brackets/block"); m.box(x, y, z+H+120, c*1.4, c*2.2, 120, "wood", "brackets/arm")
    for x in (X[0], X[-1]): m.box(x, 0, z+H-340, c*.55, D-c*.9, 300, p.material, "beams/side")
    if p.front == "doors":
        q = Model(); hd = H-360; k = 4; w = min(b-a for a, b in zip(X, X[1:]))
        for a, b in zip(X, X[1:]):
            L = (b-a-c)/4
            for i in range(4):
                x = a+c/2+(i+.5)*L
                for s in (-1, 1): m.box(x+s*(L/2-32), -D/2, z, 58, 60, hd, p.material, "doors/stile")
                m.box(x, -D/2, z, L-122, 40, hd*.36, p.material, "doors/panel"); [m.box(x, -D/2, z+e, L-122, 56, 60, p.material, "doors/rail") for e in (hd*.36, hd-60)]
                for e in spread(5, x-L/2+61, x+L/2-61)[1:-1]: m.box(e, -D/2+2, z+hd*.36+60, 18, 26, hd*.64-120, "wood_dark", "doors/bar")
                for e in spread(8, z+hd*.36+60, z+hd-60)[1:-1]: m.box(x, -D/2-2, e-9, L-122, 24, 18, "wood_dark", "doors/bar-across")
    if p.back:
        m.box(0, D/2, z, T-c, 160, H-340, "white", "walls/back"); [m.box(x, 0, z, 160, D-c, H-340, "white", "walls/side") for x in (X[0], X[-1])]
    m.box(0, 0, z+H+240, T+500, D+500, 120, "wood_dark", "roof/frame"); m.place(m.sub("hip-roof", length=min(20000, max(T, D)+2000), depth=min(12000, D+2000), rise=(D+2000)*.36, tile=300), 0, 0, z+H+300, 0, "roof")
