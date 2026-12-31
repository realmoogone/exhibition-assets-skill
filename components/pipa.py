from exkit import *

META = dict(
    zh="琵琶", en="pipa lute", category="instrument", mount="floor",
    tags=["琵琶", "乐器", "古代乐器", "民乐", "弹拨", "pipa", "lute"],
    locked="Pear outline; four strings; stands upright on its stand.",
    params=dict(
        height=L(1000, 400, 2500, "琴长", "instrument length"),
        frets=N(12, 0, 24, "品数", "frets"),
        stand=B(True, "琴架", "stand"),
        material=M("wood"),
    ),
    presets={"display": {}, "loose": dict(stand=False), "giant": dict(height=2200)},
)

def build(m, p):
    h = p.height; z0 = h*.06 if p.stand else 0; half = [(.012, 0), (.09, .015), (.145, .08), (.155, .17), (.135, .28), (.09, .4), (.05, .52), (.032, .62), (.026, .78)]
    O = [(x*h, z0+y*h) for x, y in half]+[(-x*h, z0+y*h) for x, y in half[::-1]]; m.prism(O, -h*.03, h*.03, p.material, "body", "xz"); m.prism([(x*.94, z0+h*.01+(y-z0)*.965) for x, y in O if y < z0+h*.6], -h*.036, -h*.03, "wood_light", "soundboard", "xz")
    m.tube([(0, 0, z0+h*.77), (0, h*.015, z0+h*.86), (0, h*.06, z0+h*.95), (0, h*.05, z0+h)], h*.022, p.material, "head", 10, r2=h*.03)
    for i in range(4): s = 1 if i % 2 else -1; m.rod((0, h*.02, z0+h*(.83+.035*i)), (s*h*.085, h*.02, z0+h*(.835+.035*i)), h*.008, "wood_dark", "pegs/peg", 8, r2=h*.013); x = (i-1.5)*h*.011; m.rod((x*1.3, -h*.05, z0+h*.09), (x*.7, -h*.036, z0+h*.77), max(.6, h*.0009), "paper", "strings/string", 6)
    m.box(0, -h*.043, z0+h*.08, h*.09, h*.014, h*.018, "wood_dark", "bridge")
    for i in range(p.frets): z = z0+h*(.3+.45*i/max(1, p.frets)); w = h*(.075-.045*i/max(1, p.frets)); m.box(0, -h*.041, z, w, h*.01, h*.007, "bamboo", "frets/fret")
    if p.stand: m.box(0, 0, 0, h*.34, h*.24, h*.03, "dark", "stand/base"); m.box(0, 0, h*.03, h*.16, h*.09, h*.03+h*.004, "dark", "stand/seat")
