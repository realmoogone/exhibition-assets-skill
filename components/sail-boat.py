import math
from exkit import *

META = dict(
    zh="帆船", en="sailing boat", category="props", mount="floor",
    tags=["帆船", "古船", "木船", "航海", "海洋", "船模", "sailing ship", "boat model"],
    locked="Hull, mast and rigging keep their proportions.",
    params=dict(
        length=L(3000, 200, 12000, "船长", "hull length"),
        sails=B(True, "船帆", "sails"),
        masts=N(1, 1, 2, "桅杆数", "masts"),
        stand=B(True, "支架", "stand"),
        material=M("wood_dark", "船身", "hull"),
        sail=M("paper", "帆", "sail"),
    ),
    presets={"single-mast": {}, "two-mast": dict(masts=2, length=6000), "desk-model": dict(length=600, material="wood"), "bare": dict(sails=False)},
)

def build(m, p):
    L = p.length; B_, D = L*.26, L*.2; z0 = L*.05 if p.stand else 0; n = 12; w = lambda u: max(.03, math.sin(math.pi*min(1, .12+.95*u))**.6 if u < .93 else max(.03, .55*(1-u)/.07)); K = lambda u: L*.05*max(0, (u-.75)/.25)**2+L*.012*max(0, (.12-u)/.12); T = lambda u: D*(.82+.34*abs(2*u-1)**2.2); t = L*.008
    def ring(u, o): x = (u-.5)*L*(1-2*o/L); a = max(L*.004, B_/2*w(u)-o); z = z0+K(u)+o; h = z0+T(u); return [(x, -a, h), (x, -a*.86, (z+h)/2), (x, -a*.25, z), (x, a*.25, z), (x, a*.86, (z+h)/2), (x, a, h)]
    m.loft([ring(i/n, 0)+ring(i/n, t)[::-1] for i in range(n+1)], p.material, "hull/shell"); m.loft([[(x, y, z0+D*.62) for x, y in ((( i/n-.5)*L*.94, -B_/2*w(i/n)*.84), ((i/n-.5)*L*.94, B_/2*w(i/n)*.84))]+[(x, y, z0+D*.62+t) for x, y in (((i/n-.5)*L*.94, B_/2*w(i/n)*.84), ((i/n-.5)*L*.94, -B_/2*w(i/n)*.84))] for i in range(n+1)], "wood", "hull/deck")
    X = [L*.06] if p.masts == 1 else [L*.18, -L*.2]; m.rod((L*.44, 0, z0+T(.95)*.97), (L*.68, 0, z0+D*1.45), L*.009, "wood", "rig/bowsprit", 10, r2=L*.005)
    for i, x in enumerate(X):
        H = L*(.95 if i == 0 else .75); b = z0+D*.55; m.rod((x, 0, b), (x, 0, b+H), L*.013, "wood", "rig/mast", 12, r2=L*.006); m.cyl(x, 0, b+H*.82, L*.022, L*.03, "wood", "rig/top", r2=L*.03, n=12)
        for s in (-1, 1): [m.rod((x+q*L, s*B_*.44, z0+D*.85), (x, 0, b+H*.82), max(.6, L*.0012), "dark", "rig/shroud", 4) for q in (-.05, .05)]
        if p.sails:
            for a, e, q in ((.2, .52, .32), (.55, .79, .25)):
                S = [[(x+L*.018+L*.055*math.sin(math.pi*j/6)*(1 if k else 1), (k_*q*L/2)*(1-.12*j/6), b+H*(a+(e-a)*j/6)) for k_ in (-1, -.5, 0, .5, 1)] for k in (0, 1) for j in range(7)]; F_ = S[:7]; m.loft([[(v[0]+L*.03*(1-(2*c/4-1)**2), v[1], v[2]) for c, v in enumerate(r)]+[(v[0]+L*.03*(1-(2*c/4-1)**2)-t*.5, v[1], v[2]) for c, v in reversed(list(enumerate(r)))] for r in F_], p.sail, "sails/sail"); m.rod((x+L*.014, -q*L*.52*.9, b+H*e), (x+L*.014, q*L*.52*.9, b+H*e), L*.006, "wood", "rig/yard", 8)
    m.rod((L*.67, 0, z0+D*1.43), (X[0], 0, z0+D*.55+L*.93), max(.6, L*.0012), "dark", "rig/stay", 4)
    if p.stand: [m.box(x, 0, 0, L*.03, B_*.7, z0*1.6, "wood", "stand/cradle") for x in (-L*.22, L*.2)]
