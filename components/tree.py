import math, random
from exkit import *
from exkit.forms import branches, blob, leafy

META = dict(
    zh="树", en="tree", category="plant", mount="floor",
    tags=["树", "乔木", "行道树", "绿植", "景观", "庭院", "枯树", "tree"],
    locked="Branching comes from the seed; leaves are repeated clusters, so files stay small.",
    params=dict(
        height=L(5000, 800, 15000, "高", "height"),
        spread=L(3200, 300, 10000, "冠幅", "crown spread"),
        type=E("broadleaf", ["broadleaf", "conifer", "bare", "columnar"], "树形", "type"),
        branches_=N(3, 1, 4, "分枝级数", "branching levels"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("leaf", "树冠", "crown"),
    ),
    presets={"broadleaf": {}, "conifer": dict(type="conifer", spread=2400), "bare": dict(type="bare"), "columnar": dict(type="columnar", spread=1400), "autumn": dict(material="#c9772b", seed=8)},
)

def build(m, p):
    g = random.Random(p.seed); H, S = p.height, p.spread; r = H*.02; s = min(H, S*1.5)*.05
    def crown(P, q, n):
        """Leaves in three repeated clusters; the drawing shows plain rounded masses."""
        C = [leafy(g, q, n, s, p.material) for _ in range(3)]
        for c in C: b = Model(); blob(b, 0, 0, 0, q*.86, q*.86, q*.8, g, .05, p.material, "leaves", 1); c.parts[0].draw = b.parts[0]; c.parts[0].draw.crease = .3
        for i, (x, y, z) in enumerate(P): m.place(C[i % 3], x, y, z, g.uniform(0, 360), "crown", g.uniform(-25, 25))
    def fit():
        """Keep leaves inside the ordered height."""
        k = H/m.bbox()[1][2]
        for q in m.parts:
            q.verts = [(x, y, max(0, z*k)) for x, y, z in q.verts]; q.arcs = []
            if q.draw: q.draw.verts = [(x, y, z*k) for x, y, z in q.draw.verts]
    def flare(top, r2, b=0): m.lathe([(r*1.75, 0), (r*1.25, r*.9), (r*1.02, r*3), (r*.92, top*.45), (r2, top)], mat="wood_dark", name="trunk", n=14)
    if p.type == "conifer":
        flare(H*.95, r*.14); n = 4+p.branches_*2; 
        for i in range(n):
            t = i/(n-1); z = H*(.14+.78*t); q = S/2*(1-.88*t); k = 9 if i % 2 else 8; w = Model()
            # one bough per tier size: a drooping stem with needle blades on both sides
            w.tube([(0, 0, 0), (q*.5, 0, -q*.07), (q, 0, -q*.02)], max(4, r*.16*(1-.6*t)), "wood_dark", "stem", 5, r2=2); V = []; F = []; c = 9
            for j in range(c):
                e = .16+.84*j/(c-1); l = q*(.36*(1-e)+.13)
                for y in (-1, 1): o = (q*e, 0, -q*.07*math.sin(math.pi*e)*.9); d = (l*.8, y*l, -l*.18); u = (l*.13, -y*l*.1, 0); a = len(V); V += [o, tuple(o[x]+d[x]*.5+u[x] for x in range(3)), tuple(o[x]+d[x] for x in range(3)), tuple(o[x]+d[x]*.5-u[x] for x in range(3)), tuple(o[x]+d[x]*.5+(0, 0, l*.12)[x] for x in range(3))]; F += [tuple(a+x for x in f)[::-y] for f in ((0, 1, 3), (1, 2, 3), (1, 0, 4), (2, 1, 4), (3, 2, 4), (0, 3, 4))]
            w.mesh(V, F, p.material, "needles"); [m.place(w, 0, 0, z, 360*j/k+i*23, "boughs") for j in range(k)]
        fit(); return
    if p.type == "columnar":
        flare(H*.9, r*.2); q = S*.27; s *= 1.35; n = 18+10*p.branches_; m.lathe([(S*.05, H*.13), (S*.27, H*.2), (S*.33, H*.4), (S*.30, H*.62), (S*.16, H*.84), (S*.03, H*.95)], mat="#33502a" if p.material == "leaf" else p.material, name="crown/core", n=12); m.parts[-1].draw = False; crown([(S*.24*math.cos(2.4*i)*(1-.75*max(0, i/n-.55)), S*.24*math.sin(2.4*i)*(1-.75*max(0, i/n-.55)), H*(.17+.74*i/n)) for i in range(n)], q, 34); fit(); return
    if p.type == "bare": branches(m, (0, 0, 0), (g.uniform(-.06, .06), g.uniform(-.06, .06), 1), H*.3, r, p.branches_+1, g, 3, .75*S/H*1.5); return
    flare(H*.36, r*.8); tips = branches(m, (0, 0, H*.34), (g.uniform(-.05, .05), g.uniform(-.05, .05), 1), H*.12, r*.8, min(2, p.branches_), g, 3, .95*S/H*1.5, up=.1); n = 22+16*p.branches_; q = S*.135; P = []
    for i in range(n):      # an even shell of clusters, flatter below, open here and there
        t = (i+.5)/n; z = 1-1.55*t; e = math.sqrt(max(0, 1-z*z)); k = g.uniform(.72, 1) if i % 4 else g.uniform(.3, .6); lump = 1+.10*math.sin(3*2.4*i+p.seed)+.06*math.sin(5*z+p.seed); P.append((math.cos(2.4*i)*e*S*.365*k*lump, math.sin(2.4*i)*e*S*.365*k*lump, H*.67+z*H*.245*k*lump))
    crown(P, q, 32); fit()
