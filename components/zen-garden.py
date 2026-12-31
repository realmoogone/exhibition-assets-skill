import math, random
from exkit import *

META = dict(
    zh="庭院小品", en="courtyard garden set", category="set", mount="floor",
    tags=["庭院", "枯山水", "禅意", "日式", "新中式", "景观小品", "中庭", "置石", "苔藓", "zen garden", "courtyard"],
    locked="Rock, lantern, moss and bamboo are placed by proportion and scale with the bed.",
    params=dict(
        length=L(3600, 1500, 10000, "长", "length"),
        width=L(2000, 900, 6000, "宽", "width"),
        bamboo=N(7, 0, 20, "竹竿数", "bamboo culms"),
        lantern=B(True, "石灯笼", "stone lantern"),
        stones=N(4, 0, 9, "汀步数", "stepping stones"),
        seed=N(3, 0, 9999, "随机种子", "random seed"),
    ),
    presets={"courtyard": {}, "long": dict(length=6000, width=1500, bamboo=12, stones=7), "rocks-only": dict(bamboo=0, lantern=False)},
)

def build(m, p):
    L, W = p.length, p.width; g = random.Random(p.seed); m.prism([(-L/2, -W/2), (L/2, -W/2), (L/2, W/2), (-L/2, W/2)], 0, 160, "stone", "bed/kerb", "xy", [[(-L/2+80, -W/2+80), (L/2-80, -W/2+80), (L/2-80, W/2-80), (-L/2+80, W/2-80)]]); m.box(0, 0, 0, L-160, W-160, 110, "paper", "bed/gravel"); k = min(L*.55, W)
    def moss(x, y, a, b, h): m.lathe([(1, 0), (.86, .5), (.55, .85), (.05, 1)], mat="leaf", name="moss/mound", n=18); q = m.parts[-1]; q.verts = [(x+u*a, y+v*b, 105+w*h) for u, v, w in q.verts]; q.arcs = []
    x, y = -L*.16, W*.02; moss(x, y, k*.31, k*.22, k*.06); moss(L*.3, W*.2, k*.3, k*.2, k*.05); m.place(m.sub("scholar-rock", form=("upright", "leaning", "peak")[p.seed % 3], width=max(120, k*.46), depth=max(80, k*.25), height=max(200, k*.8)), x, y, 110+k*.03, 0, "rock"); [m.place(m.sub("rock", width=max(100, k*a), depth=max(100, k*a*.75), height=max(60, k*b), seed=p.seed+i, detail=2), x+k*u, y+k*v, 110, 40*i, "stones") for i, (a, b, u, v) in enumerate(((.2, .13, .3, -.1), (.13, .08, -.3, -.12)))]
    for i in (1, 2, 3): r = k*(.3+.055*i); q = r-14; R = lambda e: [(x+e*1.05*math.cos(2*math.pi*j/48), y-k*.02+e*.78*math.sin(2*math.pi*j/48)) for j in range(48)]; (y+.78*r < W/2-90 and x-1.05*r > -L/2+90) and m.prism(R(r), 105, 118, "paper", "bed/ripple", "xy", [R(q)])
    if p.lantern: m.place(m.sub("stone-lantern", height=max(500, min(1600, k*.5))), L*.3, W*.18, 110+k*.03, 0, "lantern")
    if p.bamboo: m.place(m.sub("bamboo", culms=p.bamboo, length=max(100, L*.3), width=max(100, W*.12), height=max(800, min(3500, k*1.3)), diameter=28, leaves=6, seed=p.seed), L*.08, W*.36, 110, 0, "bamboo")
    for i in range(p.stones): t = (i+.5)/p.stones; m.cyl(L*(.42-.8*t), -W*.32+W*.05*math.sin(5*t), 100, min(210, W*.1)*(1+.12*math.sin(7*i)), 45, "stone", "path/stone", n=11)
