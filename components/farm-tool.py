from exkit import *

META = dict(
    zh="农具", en="farm tools", category="props", mount="floor",
    tags=["农具", "锄头", "镰刀", "铁锹", "耙子", "木叉", "农耕", "乡村", "hoe", "rake", "shovel"],
    locked="Tools lean on a simple rack.",
    params=dict(
        tools=N(4, 1, 6, "数量", "tools"),
        length=L(1500, 600, 2500, "柄长", "handle length"),
        rack=B(True, "陈列架", "rack"),
        spacing=L(260, 150, 600, "间距", "spacing"),
        material=M("wood"),
    ),
    presets={"rack": {}, "single": dict(tools=1), "six": dict(tools=6), "floor": dict(rack=False)},
)

def build(m, p):
    n = p.tools; H = p.length; s = p.spacing; W = n*s+100
    if p.rack: m.box(0, 0, 0, W, 300, 40, "wood_dark", "rack/base"); [m.box(i*(W/2-20), 90, 40, 40, 40, H*.75, "wood_dark", "rack/post") for i in (-1, 1)]; m.box(0, 90, H*.75, W-80, 40, 40, "wood_dark", "rack/rail")
    z = 40 if p.rack else 0
    for i in range(n):
        x = (i-(n-1)/2)*s; m.rod((x, 40, z), (x, 40, z+H), 15, p.material, "tools/handle"); t = z+H; k = i % 6
        if k == 0: m.bar((x, 60, t-40), (x, -190, t-90), 130, 8, "metal", "tools/hoe", (0, 0, 1))
        elif k == 1: m.box(x, 40, t-10, 220, 24, 24, "metal", "tools/rake"); [m.tube([(x+v, 40, t), (x+v, -40, t+2), (x+v, -60, t-60)], 4, "metal", "tools/tine", 6) for v in spread(8, -100, 100)]
        elif k == 2: m.prism([(x+a, t-60+b) for a, b in ((-85, 0), (85, 0), (85, 200), (50, 270), (0, 290), (-50, 270), (-85, 200))], 36, 44, "metal", "tools/spade", "xz")
        elif k == 3: m.tube([(x, 40, t-40), (x+120, 40, t+10), (x+210, 40, t-40), (x+240, 40, t-130)], 9, "metal", "tools/sickle", 8, r2=2) if s > 230 else m.tube([(x, 40, t-40), (x+60, 40, t+10), (x+105, 40, t-20), (x+120, 40, t-65)], 9, "metal", "tools/sickle", 8, r2=2)
        elif k == 4: [m.tube([(x, 40, t-60), (x+v*.8, 40, t), (x+v, 20, t+200)], 7, p.material, "tools/fork", 8, r2=3) for v in (-80, 0, 80)]
        else: m.box(x, 40, t-20, 60, 200, 60, "metal", "tools/mallet")
