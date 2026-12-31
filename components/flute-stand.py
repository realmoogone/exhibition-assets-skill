from exkit import *

META = dict(
    zh="笛箫架", en="flute stand", category="instrument", mount="floor",
    tags=["笛子", "箫", "竹笛", "乐器架", "乐器", "flute"],
    locked="Flutes get shorter from left to right.",
    params=dict(
        flutes=N(6, 1, 16, "数量", "flutes"),
        length=L(800, 200, 1200, "最长笛长", "longest flute"),
        spacing=L(90, 50, 250, "间距", "spacing"),
        material=M("bamboo"),
    ),
    presets={"six": {}, "single": dict(flutes=1), "wide": dict(flutes=10, spacing=110)},
)

def build(m, p):
    n = p.flutes; W = n*p.spacing+80; H = p.length*.72; m.box(0, 0, 0, W, 220, 30, "wood_dark", "stand/base")
    for i in (-1, 1): m.box(i*(W/2-12), 60, 30, 24, 30, H, "wood_dark", "stand/post")
    m.box(0, 60, 30+H-40, W-48, 24, 40, "wood_dark", "stand/rail")
    for i in range(n):
        x = (i-(n-1)/2)*p.spacing; l = p.length*(1-.4*i/max(1, n)); d = 25; m.lathe([(d/2, 30), (d/2, 30+l), (d/2-4, 30+l), (d/2-4, 40)], x, 28, p.material, "flutes/flute", 16)
        for k in range(6): m.rod((x, 28-d/2+1.5, 30+l*(.25+.07*k)), (x, 28-d/2-.6, 30+l*(.25+.07*k)), 4, "dark", "flutes/hole", 8)
        for e in (.18, .7): m.lathe([(d/2+1.5, 30+l*e), (d/2+1.5, 36+l*e), (d/2-1, 36+l*e), (d/2-1, 30+l*e)], x, 28, "rope", "flutes/binding", 16)
