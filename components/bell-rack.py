import math
from exkit import *
META = dict(zh="编钟架", en="chime bell rack", category="instrument", mount="floor", tags=["编钟", "乐器", "古代乐器", "钟", "bianzhong", "chime bells"], locked="Bells shrink evenly along each tier. A generic prop, not a copy of an excavated set.", params=dict(tiers=N(2, 1, 4, "层数", "tiers"), bells=N(7, 2, 20, "每层钟数", "bells per tier"), length=L(3200, 800, 10000, "长", "length"), tier_height=L(800, 350, 1500, "层高", "tier height"), bell=L(420, 100, 1000, "最大钟高", "largest bell height"), taper=N(50, 30, 100, "最小钟百分比", "smallest bell percent"), material=M("wood_dark", "架", "rack"), bronze=M("bronze", "钟", "bells")), presets={"two-tier": {}, "single": dict(tiers=1, bells=5, length=2200), "grand": dict(tiers=3, bells=12, length=7000, tier_height=950)})
def build(m, p):
    cos, sin, pi = math.cos, math.sin, math.pi; H = p.bell; k = p.taper/100; s = p.length/p.bells
    if H*1.24 > p.tier_height-60: raise ValueError("bells are too tall for tier_height")
    if H*.75 > s: raise ValueError("bells overlap; increase length or reduce bells")
    top = p.tiers*p.tier_height; X = p.length/2+60; many = p.tiers*p.bells > 24
    def bell(q):
        """Almond section, arched mouth, bosses in four fields on each face, shank with a collar and ring."""
        b = Model(); a0, b0 = q*.33, q*.235; t = max(3, q*.018); N_ = 14 if many else 20
        def ring(f, z, mouth=0, inset=0):
            R = []
            for j in range(N_):
                u = 2*pi*j/N_; x = cos(u); y = (1 if sin(u) >= 0 else -1)*(1-abs(x)**2.1)**.8 if abs(sin(u)) > 1e-9 else 0; R.append(((a0*f-inset)*x, (b0*f-inset)*y, z+mouth*(1-abs(x)**2)))
            return R
        w = lambda z: 1-.23*z/(q*.76); h = q*.76; e = .012
        b.loft([ring(w(h), h-t, 0, t), ring(w(0), 0, q*.13, t), ring(w(0), 0, q*.13), ring(w(h*.33), h*.33, q*.02), ring(w(h*.35)+e, h*.35, q*.015), ring(w(h*.38)+e, h*.38, q*.01), ring(w(h*.40), h*.40), ring(w(h*.93), h*.93), ring(w(h*.95)+e, h*.95), ring(w(h)+e, h)], p.bronze, "bell"); b.parts[-1].edge = 0
        for r in range(2 if many else 3):
            z = h*(.47+.17*r) if not many else h*(.52+.26*r); f = w(z)
            for v in (-1, 1):
                for i in (-1, 1):
                    for c in (.24, .56):
                        x = i*c; y = (1-abs(x)**2.1)**.8; P = (a0*f*x, v*b0*f*y, z); n = (x*.75, v*1.25*y, .16); l = math.hypot(*n); o = lambda d: tuple(P[g]+n[g]/l*d*q for g in range(3)); b.rod(o(-.008), o(.042), q*.021, p.bronze, "boss", 5 if many else 6, r2=q*.011); b.parts[-1].edge = 0
        b.lathe([(q*.062, h-1), (q*.058, h+q*.07), (q*.08, h+q*.075), (q*.08, h+q*.105), (q*.055, h+q*.11), (q*.046, h+q*.3)], mat=p.bronze, name="shank", n=14); b.parts[-1].edge = 0
        b.tube([(q*.05*cos(u)+q*.07, 0, h+q*.09+q*.05*sin(u)) for u in (2*pi*j/12 for j in range(8 if many else 12))], q*.013, p.bronze, "ring", 5, closed=True); return b
    for i in (-1, 1):
        x = i*X; m.loft([[(x+u*a, v*c, z) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, c, z in ((125, 320, 0), (125, 320, 55), (95, 230, 100), (85, 120, 130))], "stone", "rack/foot"); m.box(x, 0, 130, 110, 110, top-10, p.material, "rack/post")
        for z, h in ((130, 90), (top+80, 60)): m.box(x, 0, z, 122, 122, h, p.bronze, "rack/sleeve")
        m.loft([[(x+u*a, v*a, z) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, z in ((61, top+140), (74, top+150), (74, top+165), (20, top+215))], p.bronze, "rack/finial")
    for t in range(p.tiers):
        z = (t+1)*p.tier_height
        for i in (-1, 1): m.box(i*(X+55+(120-55)/2), 0, z+2, 65, 86, 106, p.material, "rack/beam-end"); m.box(i*(X+155), 0, z-6, 70, 104, 122, p.bronze, "rack/beam-cap")
        m.box(0, 0, z, 2*X-110, 90, 110, p.material, "rack/beam"); m.box(0, -47, z+18, 2*X-130, 6, 14, "rope", "rack/line"); m.box(0, -47, z+78, 2*X-130, 6, 14, "rope", "rack/line")
        for i in range(p.bells):
            q = (H*(1-(1-k)*i/(p.bells-1)))*(1-.12*t); x = -p.length/2+(i+.5)*s; o = z-q*1.06-q*.07; m.place(bell(q), x, 0, o, 0, f"tier-{t+1}")
            for y in (-1, 1): m.tube([(x+q*.07, y*q*.02, o+q*.80), (x+q*.05, y*q*.06, z-q*.05), (x, y*30, z+2)], max(2.5, q*.012), "rope", f"tier-{t+1}/cord", 4 if many else 6)
    m.info["bells"] = p.tiers*p.bells
