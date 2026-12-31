import math
from exkit import *
from exkit.forms import curve

META = dict(
    zh="琵琶", en="pipa lute", category="instrument", mount="floor",
    tags=["琵琶", "乐器", "古代乐器", "民乐", "弹拨", "pipa", "lute"],
    locked="Bowl back, flat soundboard, wedge frets on the neck; four strings and pegs; stands in a forked stand.",
    params=dict(
        height=L(1000, 400, 2500, "琴长", "instrument length"),
        frets=N(12, 0, 24, "品数", "frets"),
        stand=B(True, "琴架", "stand"),
        material=M("wood"),
    ),
    presets={"display": {}, "loose": dict(stand=False), "giant": dict(height=2200)},
)

def build(m, p):
    h = p.height; z0 = h*.075 if p.stand else 0; C = curve([(.006, 0), (.075, .010), (.128, .055), (.152, .125), (.150, .200), (.128, .290), (.094, .390), (.062, .490), (.040, .580), (.030, .670), (.026, .780)], 3); f = h*.022; R = []
    for x, y in C:      # flat front, bowl-shaped back that runs out into the neck
        d = h*(.018+.052*math.sin(math.pi*min(1, max(0, (y+.02)/.62)))**.8 if y < .60 else .020); w = x*h; R.append([(-w, -f, z0+y*h), (w, -f, z0+y*h)]+[(w*math.cos(a), -f*.55+(d+f*.55)*math.sin(a)**.8, z0+y*h) for a in (math.pi*j/12 for j in range(13))])
    m.loft(R, p.material, "body/bowl"); m.parts[-1].grain = (0, 0, 1); fr = -f
    B = [(x*h*.955, z0+h*.008+y*h*.985) for x, y in C if y < .50]; m.prism(B+[(-x, y) for x, y in B[::-1]], fr-h*.006, fr+h*.002, "wood_light", "body/soundboard", "xz"); m.parts[-1].grain = (0, 0, 1); top = fr-h*.006
    N_ = [(x*h*.98, z0+y*h) for x, y in C if .485 < y < .775]; m.prism(N_+[(-x, y) for x, y in N_[::-1]], fr-h*.007, fr+h*.003, "wood_dark", "neck/fingerboard", "xz"); m.parts[-1].grain = (0, 0, 1)
    m.box(0, top-h*.007, z0+h*.092, h*.115, h*.014, h*.016, "wood_dark", "bridge/block"); m.box(0, top-h*.004, z0+h*.108, h*.095, h*.008, h*.007, "bamboo", "bridge/rest")
    for s in (-1, 1): m.prism([(s*h*.068+s*h*.016*math.cos(a), z0+h*.265+h*.034*math.sin(a)) for a in (math.pi*(-.5+j/8) for j in range(9))]+[(s*h*.068+s*h*.009*math.cos(a), z0+h*.265+h*.034*math.sin(a)) for a in (math.pi*(.5-j/8) for j in range(1, 8))], top-h*.0015, top+h*.002, "dark", "body/sound-hole", "xz")
    n = p.frets; X = lambda z: next(x+(u-x)*(z-y)/(v-y) for (x, y), (u, v) in zip(C, C[1:]) if y <= z <= v)*h
    for i in range(n):      # tall wedge frets on the neck, thin bamboo frets on the soundboard
        t = (1-(1-.62)**((i+1)/max(1, n)))/.62; y = .765-.44*t; Z = z0+y*h
        if y > .55: w = X(y)*.96; m.loft([[(-w*k, top+h*.001, Z-e), (w*k, top+h*.001, Z-e), (w*k, top+h*.001, Z+e), (-w*k, top+h*.001, Z+e)] if not j else [(-w*k, top-h*.013, Z-e), (w*k, top-h*.013, Z-e), (w*k, top-h*.013, Z+e), (-w*k, top-h*.013, Z+e)] for j, (k, e) in enumerate(((1, h*.010), (.82, h*.0025)))][::-1], "bamboo", "frets/wedge")
        else: m.box(0, top-h*.0055, Z, h*(.050+.045*t), h*.013, h*.0055, "bamboo", "frets/fret")
    m.box(0, top-h*.007, z0+h*.768, h*.050, h*.017, h*.010, "bamboo", "neck/nut")
    S = curve([(0, h*.77, 0), (.004, h*.84, 0), (.022, h*.90, 0), (.040, h*.945, 0), (.034, h*.985, 0), (.010, h*1.0-h*.004, 0)], 4); L_ = len(S)-1
    m.loft([[(u*w*h, y*h+v*d*h-f*.1, z0+z) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for (y, z, _), w, d in ((c, .027+.016*max(0, i/L_-.55)*2, .020-.008*(i/L_)) for i, c in enumerate(S))], p.material, "head/scroll"); m.parts[-1].grain = (0, 0, 1); m.rod((0, h*.004, z0+h*.972), (0, -h*.012, z0+h*.972), h*.014, "bamboo", "head/inlay", 18, r2=h*.011)
    for i in range(4):
        s = 1 if i % 2 else -1; z = z0+h*(.805+.031*i); y = h*(.004+.010*i/3); o = lambda d: (s*h*d, y, z); m.rod(o(.020), o(.050), h*.0055, "wood_dark", "pegs/shaft", 10); m.rod(o(.048), o(.100), h*.0075, "wood_dark", "pegs/peg", 14, r2=h*.0135); m.rod(o(.100), o(.106), h*.0135, "bamboo", "pegs/cap", 14, r2=h*.006)
        x = (i-1.5)*h*.0165; yy = top-h*.0165; m.rod((x*1.35, yy, z0+h*.112), (x*.62, yy, z0+h*.778), max(.5, h*.0009), "paper", "strings/string", 6); m.rod((x*.62, yy, z0+h*.777), (x*.4, -h*.012, z), max(.5, h*.0009), "paper", "strings/string", 6)
    if p.stand:
        W, D, t = h*.34, h*.26, h*.028; m.prism(rrect(W, D, h*.03), 0, t, "wood_dark", "stand/base"); m.box(0, h*.095, t, h*.045, h*.022, h*.66, "wood_dark", "stand/post")
        m.box(0, h*.012, t, h*.15, h*.12, h*.030, "wood_dark", "stand/seat"); m.box(0, h*.012, t+h*.030, h*.13, h*.095, h*.017, "wood_red", "stand/pad"); z = t+h*.61; w = h*.047; m.box(0, h*.066, z, w*2+h*.02, h*.036, h*.024, "wood_dark", "stand/fork-back"); [m.box(s*(w+h*.002), h*.012, z, h*.014, h*.072, h*.024, "wood_dark", "stand/fork") for s in (-1, 1)]
