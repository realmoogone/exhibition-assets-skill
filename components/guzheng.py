import math
from exkit import *
from exkit.forms import curve

META = dict(
    zh="古筝", en="guzheng zither", category="instrument", mount="floor",
    tags=["古筝", "古琴", "乐器", "民乐", "弦乐", "guzheng", "zither"],
    locked="Arched soundboard, tapered body, one bridge per string on a diagonal. Nine strings or fewer give a guqin with neck, waist and studs.",
    params=dict(
        length=L(1630, 700, 2500, "琴长", "length"),
        width=L(340, 150, 600, "琴宽", "width"),
        strings=N(21, 5, 25, "弦数", "strings"),
        stand=L(620, 0, 900, "架高，0 为无", "stand height, 0 for none"),
        material=M("wood_dark"),
    ),
    presets={"guzheng": {}, "guqin": dict(length=1250, width=190, strings=7, stand=680), "flat": dict(stand=0)},
)

def build(m, p):
    W, D, z = p.length, p.width, p.stand; q = D/340; qin = p.strings <= 9; H = 74*q; A = 40*q; X = [-.5, -.495, -.48, -.45, -.41, -.36, -.27, -.2, 0, .2, .27, .33, .39, .47, .495, .5]
    def wide(t):      # a guqin narrows at the neck and the waist, a guzheng tapers towards the tail
        if not qin: return .93+.07*(t+.5)
        return .86+.14*min(1, (t+.5)/.8)-.10*math.exp(-((t-.30)/.035)**2)-.09*math.exp(-((t+.20)/.045)**2)
    drop = lambda t: 34*q*max(0, (-t-.38)/.12)**2+10*q*max(0, (t-.42)/.08)**2
    top = lambda x, y: z+16*q+H-drop(x/W)+A*(1-min(1, abs(2*y/(D*wide(x/W))))**2)
    def slab(k, lo, hi, e=1):
        """Cross-sections along the length: arched above, flat or arched below."""
        R = []
        for t in X:
            d = D*wide(t)/2*k; x = W*t*e; Y = [d-2*d*j/12 for j in range(13)]; R.append([(x, y, lo(x, y)) for y in Y[::-1]]+[(x, y, hi(x, y)) for y in Y])
        return R
    m.loft(slab(1, lambda x, y: z+16*q, lambda x, y: top(x, y)-(0 if qin else 7*q)), "dark" if qin else p.material, "body/shell"); m.parts[-1].grain = (1, 0, 0)
    if not qin:
        m.loft(slab(.965, lambda x, y: top(x, y)-9*q, top, .994), "wood", "body/soundboard"); m.parts[-1].grain = (1, 0, 0)
        for a, b in ((-.4985, -.40), (.415, .4985)):      # dark end plates over the soundboard
            R = []
            for j in range(6): t = a+(b-a)*j/5; d = D*wide(t)/2*.985; Y = [d-2*d*i/12 for i in range(13)]; R.append([(W*t, y, top(W*t, y)-3*q) for y in Y[::-1]]+[(W*t, y, top(W*t, y)+2.5*q) for y in Y])
            m.loft(R, p.material, "body/end-plate"); m.parts[-1].grain = (1, 0, 0)
    for s in (-1, 1): [m.box(s*W*.42, y*D*.32, z, 46*q, 30*q, 18*q, p.material, "feet/foot") for y in (-1, 1)]
    sad = 13*q; xs = (-W*.445, W*.41)
    for x in xs:
        d = D*wide(x/W)/2*.93; Y = [d-2*d*i/12 for i in range(13)]; m.loft([[(x+a, y, top(x, y)-4*q) for y in Y[::-1]]+[(x+a, y, top(x, y)+e) for y in Y] for a, e in ((-6*q, sad*.75), (-2*q, sad), (2*q, sad), (6*q, sad*.75))], "dark" if qin else "wood_light", "saddles/saddle")
    n = p.strings; r = max(.6, .8*q)
    for i in range(n):
        u = i/max(1, n-1); y = -D*.40+D*.80*u; ends = [(x, y*wide(x/W), top(x, y*wide(x/W))+sad+r*.6) for x in xs]
        if qin: m.rod(*ends, r, "paper", "strings/string", 6)
        else:
            x = -W*.30+W*.56*u; b = 48*q; t = lambda v: top(x, y+v)-.8*q; m.prism([(y-13*q, t(-13*q)), (y-7.5*q, t(-7.5*q)), (y, t(0)+27*q), (y+7.5*q, t(7.5*q)), (y+13*q, t(13*q)), (y+3.4*q, t(0)+b), (y-3.4*q, t(0)+b)], x-4*q, x+4*q, "bamboo", "bridges/bridge", "yz"); m.parts[-1].grain = (0, 0, 1)
            c = (x, y, t(0)+b+r*.5); m.rod(ends[0], c, r, "metal", "strings/string", 6); m.rod(c, ends[1], r, "metal", "strings/string", 6)
        if not qin: m.rod((W*.455, y, top(W*.455, y)-2), (W*.455, y, top(W*.455, y)+7*q), 3.2*q, "metal", "pins/pin", 8, r2=2.6*q)
    if qin:
        for i in range(13): t = (i+1)/14; x = W*(.37-.74*t*(.55+.45*t)); k = 4.2 if i == 6 else 3; m.cyl(x, -D*.44*wide(x/W), top(x, -D*.44*wide(x/W))-1, k*q, 1.8, "paper", "studs/stud", 12)
    if z:
        h = z-3; a = D*.46
        for x in (-W*.34, W*.34):
            for s, o in ((-1, -14), (1, 14)): m.bar((x+o, s*a, 0), (x+o, -s*a, h), 46, 26, p.material, "stand/leg", (1, 0, 0), ends=((0, 0, 1), (0, 0, 1))); m.box(x+o, s*(a+4), 0, 34, 70, 16, p.material, "stand/pad")
            m.box(x, 0, h-22, 62, D*.72, 25, p.material, "stand/rest"); m.rod((x-32, 0, h/2), (x+32, 0, h/2), 11, "brass", "stand/pivot", 14)
        for y in (-1, 1): m.box(0, y*a*.42, h*(.5-.21)-20, W*.68-54, 22, 40, p.material, "stand/rail")
