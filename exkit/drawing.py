"""Hidden-line plan, front and side views, written as an R12 DXF."""
import math
from .geom import newell, norm, dot, sub

VIEWS = {  # view: (u axis, v axis, direction towards the viewer)
    "PLAN": ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
    "FRONT": ((1, 0, 0), (0, 0, 1), (0, -1, 0)),
    "SIDE": ((0, 1, 0), (0, 0, 1), (1, 0, 0)),
}
_k = lambda x, y, z: norm((x, y, z))
for _n, _w in (("AXO", _k(.52, -.72, .46)), ("AXO_UP", _k(.52, -.72, -.42))):   # line-art view from the front right, above or below
    _u = norm((-_w[1], _w[0], 0.)); VIEWS_3D = {**globals().get("VIEWS_3D", {}), _n: (_u, (_w[1]*_u[2]-_w[2]*_u[1], _w[2]*_u[0]-_w[0]*_u[2], _w[0]*_u[1]-_w[1]*_u[0]), _w)}
LAYER = {"glass": "EX-GLASS", "light": "EX-LIGHT", "screen": "EX-SCREEN"}

def _hull(p):
    p = sorted(set((round(a, 4), round(b, 4)) for a, b in p))
    if len(p) < 3: return []
    def half(q):
        h = []
        for c in q:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(c[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(c[0]-h[-2][0]) <= 1e-9: h.pop()
            h.append(c)
        return h
    return half(p)[:-1]+half(p[::-1])[:-1]

def _clip(a, b, H, eps=.05):
    """Parameter interval of segment ab strictly inside the convex hull H."""
    t0, t1 = 0., 1.
    for p, q in zip(H, H[1:]+H[:1]):
        ex, ey = q[0]-p[0], q[1]-p[1]; l = math.hypot(ex, ey)
        if l < 1e-9: continue
        d0 = (ex*(a[1]-p[1])-ey*(a[0]-p[0]))/l-eps; d1 = (ex*(b[1]-p[1])-ey*(b[0]-p[0]))/l-eps
        if d0 <= 0 and d1 <= 0: return None
        if d0 < 0: t0 = max(t0, d0/(d0-d1))
        elif d1 < 0: t1 = min(t1, d0/(d0-d1))
        if t1-t0 < 1e-6: return None
    return t0, t1

def edges(part):
    """[(i, j, normals)] with coincident vertices merged."""
    key = {}; rep = []
    for v in part.verts: rep.append(key.setdefault(tuple(round(c, 3) for c in v), len(rep)))
    E = {}
    for f in part.faces:
        n = norm(newell([part.verts[i] for i in f[0]]))
        for l in f:
            for i, j in zip(l, l[1:]+l[:1]):
                a, b = rep[i], rep[j]
                if a != b: E.setdefault((min(a, b), max(a, b)), []).append(n)
    return [(a, b, n) for (a, b), n in E.items()]

def view_lines(model, view):
    """Visible 2D linework: [(layer, 'L', x0, y0, x1, y1) | (layer, 'A', cx, cy, r, a0, a1)]."""
    U, V, W = VIEWS.get(view) or VIEWS_3D[view]; pieces = []; axis = max(range(3), key=lambda i: abs(W[i])); parts = [p.draw or p for p in model.parts if p.draw is not False]
    for part in parts:
        if part.mat == "glass": continue            # glass never hides what is behind it
        P = [(dot(v, U), dot(v, V), dot(v, W)) for v in part.verts]
        for pc in part.pieces:
            H = _hull([P[i][:2] for i in pc])
            if len(H) < 3: continue
            ds = [P[i][2] for i in pc]; n = len(pc)//2
            if part.is_mesh: T = [pc] if len(pc) == 3 else part.tris()
            elif len(pc) < 6: T = [(pc[0], pc[i], pc[i+1]) for i in range(1, len(pc)-1)]
            else:                                   # two matching rings
                T = [(pc[o], pc[o+i], pc[o+i+1]) for o in (0, n) for i in range(1, n-1)]
                for i in range(n): j = (i+1) % n; T += [(pc[i], pc[j], pc[n+j]), (pc[i], pc[n+j], pc[n+i])]
            pts = [t for t in ([P[i] for i in t] for t in T) if abs((t[1][0]-t[0][0])*(t[2][1]-t[0][1])-(t[1][1]-t[0][1])*(t[2][0]-t[0][0])) > 1e-6]
            pieces.append((min(h[0] for h in H), max(h[0] for h in H), min(h[1] for h in H), max(h[1] for h in H), max(ds), min(ds), H, pts))
    cell = 100.; grid = {}
    big = []
    for k, p in enumerate(pieces):
        xs = range(int(p[0]//cell), int(p[1]//cell)+1); ys = range(int(p[2]//cell), int(p[3]//cell)+1)
        if len(xs)*len(ys) > 400: big.append(k); continue
        for i in xs:
            for j in ys: grid.setdefault((i, j), []).append(k)
    out = []
    for part in parts:
        P = [(dot(v, U), dot(v, V), dot(v, W)) for v in part.verts]; lay = LAYER.get(part.mat, "EX-OUTLINE")
        arcs = {}
        for k, (c, r, ax, idx) in enumerate(part.arcs):
            if ax == axis and abs(W[ax]) > .999:
                for q, (i, j) in enumerate(zip(idx, idx[1:]+idx[:1])):
                    key = lambda i: tuple(round(x, 3) for x in part.verts[i])
                    arcs[frozenset((key(i), key(j)))] = (k, q)
        hits = {}
        for i, j, ns in edges(part):
            f = [dot(n, W) for n in ns]
            if len(ns) == 2:
                if f[0] <= 1e-6 and f[1] <= 1e-6: continue
                if min(f) > 1e-6 and dot(*ns) > (part.crease or (.99 if part.is_mesh else .75)): continue   # smooth surface, not a drawn edge
            elif max(f) < -1e-6: continue
            a, b = P[i], P[j]
            if math.dist(a[:2], b[:2]) < .3: continue
            near = set(big)
            for gx in range(int(min(a[0], b[0])//cell), int(max(a[0], b[0])//cell)+1):
                for gy in range(int(min(a[1], b[1])//cell), int(max(a[1], b[1])//cell)+1): near.update(grid.get((gx, gy), ()))
            hidden = []
            for k in near:
                x0, x1, y0, y1, dmax, dmin, H, pts = pieces[k]
                if dmax <= min(a[2], b[2])+.05 or max(a[0], b[0]) <= x0 or min(a[0], b[0]) >= x1 or max(a[1], b[1]) <= y0 or min(a[1], b[1]) >= y1: continue
                t = _clip(a, b, H)
                if not t: continue
                if dmin <= max(a[2], b[2])+.05: t = _behind(pts, a, b, t)
                if not t: continue
                hidden.append(t)
            vis = []; t = 0.; gap = max(1e-4, .4/math.dist(a[:2], b[:2]))   # seams between touching pieces are not openings
            for h0, h1 in sorted(hidden):
                if h0 > t+gap: vis.append((t, h0))
                t = max(t, h1)
            if t < 1-gap: vis.append((t, 1.))
            tag = arcs.get(frozenset((tuple(round(x, 3) for x in part.verts[i]), tuple(round(x, 3) for x in part.verts[j]))))
            for t0, t1 in vis:
                if tag and (t0, t1) == (0., 1.): hits.setdefault(tag[0], set()).add(tag[1]); continue
                L = [a[0]+(b[0]-a[0])*t0, a[1]+(b[1]-a[1])*t0, a[0]+(b[0]-a[0])*t1, a[1]+(b[1]-a[1])*t1]
                if math.dist(L[:2], L[2:]) > .2: out.append((lay, "L", *L))
        for k, seg in hits.items():     # rejoin facets into true circles and arcs
            c, r, ax, idx = part.arcs[k]; n = len(idx); cu, cv = dot(c, U), dot(c, V)
            if len(seg) == n: out.append((lay, "A", cu, cv, r, 0, 360)); continue
            for q in sorted(seg):
                if (q-1) % n in seg: continue
                e = q
                while (e+1) % n in seg: e += 1
                p0, p1 = P[idx[q]], P[idx[(e+1) % n]]
                out.append((lay, "A", cu, cv, r, math.degrees(math.atan2(p0[1]-cv, p0[0]-cu)) % 360, math.degrees(math.atan2(p1[1]-cv, p1[0]-cu)) % 360))
    seen = set(); res = []
    for e in out:
        if e[1] == "L":
            k = (e[0],)+tuple(sorted([(round(e[2], 1), round(e[3], 1)), (round(e[4], 1), round(e[5], 1))]))
        else: k = (e[0],)+tuple(round(x, 1) for x in e[2:])
        if k not in seen: seen.add(k); res.append(e)
    return res

def _behind(tris, a, b, t, eps=.05):
    """Part of the interval t in which segment ab lies behind a convex piece.
    The clearance is concave along the segment, so the answer is a single interval."""
    g = lambda s: _front(tris, a[0]+(b[0]-a[0])*s, a[1]+(b[1]-a[1])*s)-(a[2]+(b[2]-a[2])*s)-eps
    d = (t[1]-t[0])*1e-6; lo, hi = t[0]+d, t[1]-d; g0, g1 = g(lo), g(hi)
    if g0 > 0 and g1 > 0: return t
    x, y = lo, hi; top = lo if g0 > 0 else hi if g1 > 0 else None
    for _ in range(24):
        if top is not None: break
        p, q = x+(y-x)*.382, x+(y-x)*.618; gp, gq = g(p), g(q)
        if gp > 0: top = p
        elif gq > 0: top = q
        elif gp < gq: x = p
        else: y = q
    if top is None: return None
    def cut(inside, outside):
        for _ in range(18):
            c = (inside+outside)/2
            if g(c) > 0: inside = c
            else: outside = c
        return inside
    return (t[0] if g0 > 0 else cut(top, lo)), (t[1] if g1 > 0 else cut(top, hi))

def _front(tris, x, y):
    """Depth of a convex piece's nearest surface over (x, y)."""
    best = -1e18
    for a, b, c in tris:
        D = (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]); u = ((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/D; v = ((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/D
        if u >= -1e-6 and v >= -1e-6 and u+v <= 1+1e-6: best = max(best, a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]))
    return best

def dxf(model, title):
    """Three blocks (<ID>_PLAN, _FRONT, _SIDE) laid out in model space, in mm."""
    o = []; w = lambda *a: o.extend(str(round(x, 4)) if isinstance(x, float) else str(x) for x in a)
    lo, hi = model.bbox(); gap = max(500., (hi[0]-lo[0])*.25)
    name = "".join(c if c.isalnum() else "_" for c in title.upper())[:24]
    w(0, "SECTION", 2, "HEADER", 9, "$ACADVER", 1, "AC1009", 9, "$INSUNITS", 70, 4, 9, "$EXTMIN", 10, lo[0], 20, lo[1], 30, 0.0, 9, "$EXTMAX", 10, hi[0]*2, 20, hi[1]+hi[2], 30, 0.0, 0, "ENDSEC")
    layers = [("0", 7), ("EX-OUTLINE", 7), ("EX-GLASS", 4), ("EX-LIGHT", 2), ("EX-SCREEN", 5), ("EX-DIM", 8)]
    w(0, "SECTION", 2, "TABLES", 0, "TABLE", 2, "LTYPE", 70, 1, 0, "LTYPE", 2, "CONTINUOUS", 70, 0, 3, "Solid line", 72, 65, 73, 0, 40, 0.0, 0, "ENDTAB", 0, "TABLE", 2, "LAYER", 70, len(layers))
    for n, c in layers: w(0, "LAYER", 2, n, 70, 0, 62, c, 6, "CONTINUOUS")
    w(0, "ENDTAB", 0, "ENDSEC", 0, "SECTION", 2, "BLOCKS")
    for v in VIEWS:
        w(0, "BLOCK", 8, "0", 2, f"{name}_{v}", 70, 0, 10, 0.0, 20, 0.0, 30, 0.0, 3, f"{name}_{v}")
        for e in view_lines(model, v):
            if e[1] == "L": w(0, "LINE", 8, e[0], 10, float(e[2]), 20, float(e[3]), 30, 0.0, 11, float(e[4]), 21, float(e[5]), 31, 0.0)
            elif e[6]-e[5] == 360: w(0, "CIRCLE", 8, e[0], 10, float(e[2]), 20, float(e[3]), 30, 0.0, 40, float(e[4]))
            else: w(0, "ARC", 8, e[0], 10, float(e[2]), 20, float(e[3]), 30, 0.0, 40, float(e[4]), 50, float(e[5]), 51, float(e[6]))
        w(0, "ENDBLK", 8, "0")
    w(0, "ENDSEC", 0, "SECTION", 2, "ENTITIES")
    at = {"PLAN": (0., 0.), "FRONT": (0., hi[1]+gap-lo[2]), "SIDE": (hi[0]+gap-lo[1], hi[1]+gap-lo[2])}
    th = max(20., min(120., (hi[0]-lo[0])/20))
    size = {"PLAN": (lo[0], lo[1], hi[0], hi[1]), "FRONT": (lo[0], lo[2], hi[0], hi[2]), "SIDE": (lo[1], lo[2], hi[1], hi[2])}
    for v, (x, y) in at.items():
        w(0, "INSERT", 8, "0", 2, f"{name}_{v}", 10, x, 20, y, 30, 0.0)
        a, b, c, d = size[v]
        w(0, "TEXT", 8, "EX-DIM", 10, x+a, 20, y+b-th*1.8, 30, 0.0, 40, th, 1, f"{v}  {c-a:.0f} x {d-b:.0f} mm")
    w(0, "ENDSEC", 0, "EOF")
    return "\n".join(o)+"\n"
