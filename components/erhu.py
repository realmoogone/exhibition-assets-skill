import math
from exkit import *
from exkit.forms import curve

META = dict(
    zh="二胡", en="erhu fiddle", category="instrument", mount="floor",
    tags=["二胡", "胡琴", "乐器", "民乐", "拉弦", "erhu", "fiddle"],
    locked="Snakeskin front, lattice back, curved head, two ribbed pegs and two strings; the bow is strung between them.",
    params=dict(
        height=L(820, 400, 2000, "高", "height"),
        bow=B(True, "琴弓", "bow"),
        base=B(True, "展示座", "display base"),
        box=E("hexagon", ["hexagon", "round"], "琴筒", "sound box"),
        material=M("wood_dark"),
    ),
    presets={"hexagon": {}, "round": dict(box="round"), "loose": dict(base=False, bow=False)},
)

def build(m, p):
    h = p.height; pi, cos, sin = math.pi, math.cos, math.sin; z = h*.05 if p.base else h*.012; six = p.box == "hexagon"; n = 6 if six else 32; r = h*.054; zc = z+r*(cos(pi/6) if six else 1); L = h*.078; ri = r*.86
    ring = lambda q, y: [(q*cos(2*pi*j/n), y, zc+q*sin(2*pi*j/n)) for j in range(n)]
    m.loft([ring(q, y) for q, y in ((ri, -L), (r*1.02, -L), (r*1.02, -L*.80), (r*.96, -L*.74), (r*.90, 0), (r*.96, L*.74), (r*1.02, L*.80), (r*1.02, L), (ri, L), (ri, -L))][:-1], p.material, "box/shell", closed=True); m.parts[-1].grain = (0, 1, 0)
    m.prism([(x, y+zc) for x, y in circle(ri*.995, n)], -L-h*.0006, -L+h*.004, "hide", "box/skin", "xz"); m.prism([(x, y+zc) for x, y in circle(ri*.995, n)], L*.90, L*.94, "dark", "box/back", "xz")
    for k in (-1, 0, 1): [m.box(k*ri*.5, L*.965, zc-ri*(.72 if k else .84), h*.004, h*.006, 2*ri*(.72 if k else .84), p.material, "box/lattice"), m.box(0, L*.965+h*.0005, zc+k*ri*.5-h*.002, 2*ri*(.68 if k else .96), h*.005, h*.004, p.material, "box/lattice")]
    b = h*.0105; T = z+h; P = curve([(0, 0, zc+r*.80), (0, 0, zc+h*.45), (0, 0, z+h*.86), (0, h*.004, z+h*.925), (0, h*.022, z+h*.965), (0, h*.046, T-h*.018), (0, h*.066, T-h*.012)], 4); m.tube(P, b, p.material, "neck/pole", 14, r2=b*.86); m.parts[-1].grain = (0, 0, 1); m.lathe([(b*.9, -h*.008), (b*1.5, -h*.006), (b*1.5, h*.004), (b*.9, h*.008)], 0, 0, "bamboo", "neck/collar", 18); q = m.parts[-1]; q.verts = [(x, y, c+zc+r*.97) for x, y, c in q.verts]; q.arcs = []
    m.rod((0, h*.064, T-h*.012), (0, h*.080, T-h*.0125), b*1.25, "bamboo", "neck/tip", 14, r2=b*.9)
    for i, e in enumerate((.800, .885)):
        Z = z+h*e; o = lambda y: (0, h*y, Z); m.rod(o(-.018), o(.052), h*.0060, p.material, "pegs/shaft", 12); m.rod(o(.050), o(.128), h*.0088, p.material, "pegs/grip", 12, r2=h*.0150); m.rod(o(.128), o(.136), h*.0150, "bamboo", "pegs/cap", 14, r2=h*.0070)
        for k in range(3): y = .066+.020*k; m.rod(o(y), o(y+.004), h*(.0108+.0016*k), "bamboo", "pegs/ring", 12)
        x = (-1, 1)[i]*h*.0042; w = max(.45, h*.0007); g = (x, -L-h*.013, zc+h*.002); t = (x*.6, -h*.020, z+h*.66); m.rod(g, t, w, "metal", "strings/string", 6); m.rod(t, (x*.6, -h*.013, Z), w, "metal", "strings/string", 6); m.rod((x, -L-h*.003, zc-r*.86), g, w, "metal", "strings/string", 6)
    m.prism([(-h*.010, 0), (-h*.004, 0), (0, h*.004), (h*.004, 0), (h*.010, 0), (h*.007, h*.012), (-h*.007, h*.012)], 0, 1, "bamboo", "bridge/bridge"); q = m.parts[-1]; q.verts = [(x, -L-c*h*.0125, zc-h*.004+y) for x, y, c in q.verts]
    m.tube([(cos(a)*b*1.12, sin(a)*b*1.12 if sin(a) > 0 else sin(a)*h*.021, z+h*.66) for a in (2*pi*j/16 for j in range(16))], h*.0016, "rope", "neck/loop", 6, closed=True)
    m.box(0, 0, z-h*.012, h*.050, h*.140, h*.0135, p.material, "box/foot")
    if p.base: m.prism(rrect(h*.30, h*.26, h*.02), 0, h*.026, "dark", "base/plinth"); m.prism(rrect(h*.10, h*.19, h*.012), h*.026, z-h*.012, "wood_dark", "base/seat")
    if p.bow:
        y = -L-h*.030; Z = zc+h*.050; S = curve([(-h*.47, y, Z+h*.006), (-h*.40, y, Z+h*.012), (-h*.15, y, Z+h*.034), (h*.15, y, Z+h*.036), (h*.36, y, Z+h*.020), (h*.45, y, Z+h*.004)], 4); m.tube(S, h*.0048, "bamboo", "bow/stick", 10, r2=h*.0036); m.parts[-1].grain = (1, 0, 0)
        for k in (.18, .36, .64, .82): c = S[round(k*(len(S)-1))]; d = S[round(k*(len(S)-1))+1]; m.rod(c, tuple(c[g]+(d[g]-c[g])*.12 for g in range(3)), h*.0060, "wood_dark", "bow/joint", 10)
        m.box(-h*.445, y, Z-h*.012, h*.050, h*.012, h*.022, p.material, "bow/frog"); m.box(h*.444, y, Z-h*.008, h*.012, h*.010, h*.014, p.material, "bow/tip"); m.box(0, y, Z-h*.007, h*.876, h*.009, h*.0022, "paper", "bow/hair"); m.parts[-1].grain = (1, 0, 0)
