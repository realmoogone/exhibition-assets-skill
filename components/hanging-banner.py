from exkit import *

META = dict(
    zh="吊旗", en="hanging banners", category="signage", mount="ceiling",
    tags=["吊旗", "挂幅", "布幔", "展览", "悬挂", "横幅", "banner", "hanging", "textile"],
    locked="Banners share one size; drop to the top rail is adjustable.",
    params=dict(
        width=L(900, 200, 6000, "幅宽", "banner width"),
        height=L(3000, 300, 9000, "幅高", "banner height"),
        count=N(1, 1, 16, "数量", "count"),
        spacing=L(1200, 200, 4000, "间距", "spacing"),
        drop=L(500, 0, 6000, "吊挂高差", "drop"),
        layers=N(1, 1, 6, "前后层数", "layers in depth"),
        material=M("paper"),
    ),
    presets={"single": {}, "row": dict(count=5), "layered": dict(layers=4, spacing=700), "wide": dict(width=4000, height=1500)},
)

def build(m, p):
    for j in range(p.layers):
        for i in range(p.count):
            x, y = (i-(p.count-1)/2)*max(p.spacing, p.width+50), (j-(p.layers-1)/2)*p.spacing; z = -p.drop-30; m.rod((x-p.width/2-15, y, z+15), (x+p.width/2+15, y, z+15), 15, "metal_black", "rails/top"); m.box(x, y, z-p.height, p.width, 3, p.height, p.material, "banners/banner"); m.rod((x-p.width/2-5, y, z-p.height), (x+p.width/2+5, y, z-p.height), 10, "metal_black", "rails/bottom")
            if p.drop: [m.rod((x+s*p.width*.4, y, z+30), (x+s*p.width*.4, y, 0), 1.5, "metal", "wires/wire", 6) for s in (-1, 1)]
