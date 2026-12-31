from exkit import *

META = dict(
    zh="戏台", en="opera stage", category="heritage", mount="floor",
    tags=["戏台", "古戏台", "乡村", "民俗", "舞台", "古建", "opera stage"],
    locked="Open on the audience side; roof follows the platform.",
    params=dict(
        width=L(7000, 3000, 12000, "宽", "width"),
        depth=L(5000, 2500, 9000, "深", "depth"),
        platform=L(1000, 200, 2200, "台高", "platform height"),
        height=L(4200, 2800, 7000, "台面到檐口", "platform to eaves"),
        backdrop=B(True, "屏风", "backdrop screen"),
        rail=B(True, "栏杆", "side railings"),
        steps=B(True, "侧台阶", "side steps"),
        material=M("red"),
    ),
    presets={"village": {}, "low": dict(platform=400, rail=False), "large": dict(width=11000, depth=8000, height=5500), "plain": dict(material="wood_dark", backdrop=False)},
)

def build(m, p):
    W, D, z, H = p.width, p.depth, p.platform, p.height; c = 260
    m.box(0, 0, 0, W, D, z-120, "stone", "platform/base"); m.box(0, 0, z-120, W+160, D+160, 120, "wood", "platform/floor")
    X = [-W/2+c, -W*.24, W*.24, W/2-c]
    for x in X:
        for y in (-D/2+c, D/2-c): m.cyl(x, y, z, c*.75, 90, "stone", "columns/plinth"); m.cyl(x, y, z+90, c/2, H-90, p.material, "columns/column")
    for y in (-D/2+c, D/2-c):
        for a, b in zip(X, X[1:]):
            m.box((a+b)/2, y, z+H-330, b-a-c, 120, 280, p.material, "beams/beam"); w = min(420, (b-a)*.25)
            for s, x in ((1, a+c/2), (-1, b-c/2)): m.prism([(x, z+H-330), (x+s*w, z+H-330), (x+s*w*.5, z+H-330-w*.35), (x, z+H-330-w*.8)], y-25, y+25, "wood", "beams/bracket", "xz")
    for x in (X[0], X[-1]): m.box(x, 0, z+H-330, 120, D-3*c, 280, p.material, "beams/side")
    for x in X:
        for y in (-D/2+c, D/2-c): m.place(m.sub("dougong", module=40, tiers=2, beam=False, material="wood_dark"), x, y, z+H, 0, "brackets")
    if p.backdrop:
        y = D/2-c*2.2; m.box(0, y, z, W*.44, 60, H-500, "wood", "backdrop/screen"); m.box(0, y-35, z+H*.5, W*.36, 10, H*.3, "paper", "backdrop/panel")
    if p.rail:
        for i in (-1, 1): m.place(m.sub("balustrade", length=D-3*c, height=900, style="lattice", material=p.material), i*(W/2-c), 0, z-2, 90, "rails")
    if p.steps:
        n = max(2, round(z/165)); q = Model(); [q.box(0, 280*(k+.5), 0, 1200, 280, z*(k+1)/n, "stone", "step") for k in range(n)]; m.place(q, W/2+80+280*n, D*.2, 0, 90, "steps")
    m.box(0, 0, z+H+180, W-300, D-300, 120, "wood_dark", "roof/frame"); m.place(m.sub("tile-roof", length=min(12000, W+1200), span=min(8000, D+1400), pitch=33, tile=240), 0, 0, z+H+300, 0, "roof")
