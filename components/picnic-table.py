from exkit import *

META = dict(
    zh="户外连体桌椅", en="picnic table", category="table", mount="floor",
    tags=["户外桌椅", "野餐桌", "连体桌椅", "花园", "公园", "picnic table"],
    locked="Benches are fixed to the frame.",
    params=dict(
        length=L(1800, 900, 4000, "长", "length"),
        table_width=L(750, 500, 1100, "桌宽", "table width"),
        height=L(740, 450, 1050, "桌高", "table height"),
        bench=L(440, 250, 650, "凳高", "bench height"),
        slats=N(5, 2, 9, "桌面板数", "table slats"),
        umbrella=B(False, "遮阳伞", "parasol"),
        material=M("wood"),
    ),
    presets={"park": {}, "kids": dict(length=1200, height=520, bench=300, table_width=600), "umbrella": dict(umbrella=True)},
)

def build(m, p):
    W, D, H, b = p.length, p.table_width, p.height, p.bench; w = D/p.slats; [m.box(0, -D/2+w*(i+.5), H-38, W, w-6, 38, p.material, "top/slat") for i in range(p.slats)]; e = D/2+260
    for x in (-W*.36, W*.36):
        m.box(x, 0, H-128, 45, D-40, 90, p.material, "frame/top beam"); m.box(x, 0, b-128, 45, 2*e+240, 90, p.material, "frame/seat beam"); [m.bar((x+48, s*(D/2+190), 0), (x+48, s*D*.28, H-38), 45, 90, p.material, "frame/leg", (0, 1, 0)) for s in (-1, 1)]
    for s in (-1, 1): [m.box(0, s*e+q, b-38, W, 128, 38, p.material, "benches/slat") for q in (-68, 68)]
    if p.umbrella: m.place(m.sub("parasol", span=2600, height=2500, base=450), 0, 0, 0, 0, "umbrella")
