"""Geometry kernel. Units: millimetres. Z is up, the front of a component faces -Y.

A Model is a list of named parts. Each part holds polygon faces (outer loop plus
optional hole loops) and a list of convex pieces that the 2D drawing code uses for
hidden-line removal. Standard library only.
"""
import math

MATERIALS = {  # name: (r, g, b, alpha, metallic, roughness)
    "wood": (176, 132, 88, 1, 0, .6), "wood_dark": (92, 62, 42, 1, 0, .55),
    "wood_red": (132, 66, 38, 1, 0, .5), "wood_light": (214, 184, 142, 1, 0, .6), "bamboo": (200, 170, 100, 1, 0, .6),
    "metal_black": (38, 38, 40, 1, .6, .45), "metal": (170, 173, 178, 1, .9, .3),
    "brass": (184, 146, 76, 1, .9, .3), "white": (240, 240, 238, 1, 0, .6),
    "grey": (150, 150, 150, 1, 0, .7), "dark": (60, 62, 66, 1, 0, .7),
    "fabric": (142, 146, 150, 1, 0, .95), "fabric_warm": (186, 160, 130, 1, 0, .95),
    "leather": (128, 78, 48, 1, 0, .5), "glass": (200, 225, 230, .25, 0, .05),
    "screen": (18, 24, 38, 1, 0, .15), "light": (255, 244, 214, 1, 0, .4),
    "stone": (168, 166, 160, 1, 0, .85), "concrete": (176, 175, 172, 1, 0, .9),
    "brick": (156, 92, 74, 1, 0, .9), "tile": (70, 74, 78, 1, 0, .8),
    "ceramic": (120, 84, 62, 1, 0, .4), "red": (170, 36, 30, 1, 0, .5),
    "paper": (246, 243, 234, 1, 0, .9), "leaf": (76, 118, 62, 1, 0, .8),
    "bronze": (104, 100, 76, 1, .55, .5), "hide": (214, 188, 142, 1, 0, .6), "iron": (52, 50, 49, 1, .7, .5),
    "soil": (72, 54, 42, 1, 0, 1), "rope": (120, 24, 32, 1, 0, .9),
}

def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def add(a, b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2])
def mul(a, k): return (a[0]*k, a[1]*k, a[2]*k)
def dot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def norm(a):
    l = math.sqrt(dot(a, a))
    return (a[0]/l, a[1]/l, a[2]/l) if l > 1e-12 else (0., 0., 0.)

def newell(pts):
    x = y = z = 0.
    for a, b in zip(pts, pts[1:]+pts[:1]):
        x += (a[1]-b[1])*(a[2]+b[2]); y += (a[2]-b[2])*(a[0]+b[0]); z += (a[0]-b[0])*(a[1]+b[1])
    return (x, y, z)

def area2(p): return sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(p, p[1:]+p[:1]))/2

def circle(r, n=24, cx=0, cy=0, a0=0., a1=360.):
    full = abs(a1-a0) >= 360
    return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/(n if full else n-1))),
             cy+r*math.sin(math.radians(a0+(a1-a0)*i/(n if full else n-1)))) for i in range(n)]

def sides(r, n=None):
    """Sides for a round of radius r: within 0.4 mm of a true circle, never more than asked for."""
    k = max(10, min(36, 2*math.ceil(math.pi/math.acos(max(.5, 1-.4/max(r, .8)))/2)))
    return k if n is None else n if n <= 8 else min(n, k) if r < 50 else n

def rrect(w, d, r, n=4, cx=0, cy=0):
    """Rounded rectangle outline, counter-clockwise, centred on (cx, cy)."""
    r = max(0.01, min(r, w/2-.01, d/2-.01)); out = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        out += circle(r, n+1, cx+sx*(w/2-r), cy+sy*(d/2-r), a, a+90)
    return out

def triangulate(outer, holes=()):
    """Ear clipping on [(x, y, key)]; holes are bridged into the outer loop."""
    P = list(outer) if area2(outer) > 0 else list(outer)[::-1]
    for h in sorted(holes, key=lambda h: -max(q[0] for q in h)):
        H = list(h) if area2(h) < 0 else list(h)[::-1]
        k = max(range(len(H)), key=lambda i: H[i][0]); hp = H[k]; best = None
        for i in sorted(range(len(P)), key=lambda i: (P[i][0]-hp[0])**2+(P[i][1]-hp[1])**2):
            if not _inside(P[i-1], P[i], P[(i+1) % len(P)], hp): continue   # wrong copy of a doubled bridge corner
            if any(_on(q, hp, P[i]) for L in [P]+[list(q) for q in holes] for q in L): continue
            if all(not _cross2(hp, P[i], a, b) for L in [P]+[list(q) for q in holes] for a, b in zip(L, L[1:]+L[:1])):
                best = i; break
        if best is None: raise ValueError("cannot bridge hole")
        P = P[:best+1]+H[k:]+H[:k+1]+P[best:]
    tris = []; guard = 0
    while len(P) > 3 and guard < 20000:
        guard += 1; n = len(P); done = False; choice = None
        for i in range(n):
            a, b, c = P[i-1], P[i], P[(i+1) % n]
            cr = (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
            if cr <= 1e-9: continue
            if any(_intri(q, a, b, c) for q in P if q[:2] not in (a[:2], b[:2], c[:2])): continue
            s = min(math.dist(a[:2], b[:2]), math.dist(b[:2], c[:2]))/max(1e-9, math.dist(a[:2], c[:2]))
            if choice is None or s > choice[0]: choice = (s, i)
            if len(P) > 60: break
        if choice is None:   # only collinear or degenerate corners left
            i = min(range(n), key=lambda i: abs((P[i][0]-P[i-1][0])*(P[(i+1) % n][1]-P[i-1][1])-(P[i][1]-P[i-1][1])*(P[(i+1) % n][0]-P[i-1][0])))
            P.pop(i); continue
        i = choice[1]; tris.append((P[i-1][2], P[i][2], P[(i+1) % n][2])); P.pop(i)
    if len(P) == 3: tris.append(tuple(q[2] for q in P))
    return tris

def _o(a, b, c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def _cross2(a, b, c, d):
    if a[:2] in (c[:2], d[:2]) or b[:2] in (c[:2], d[:2]): return False
    return _o(a, b, c)*_o(a, b, d) < -1e-9 and _o(c, d, a)*_o(c, d, b) < -1e-9
def _inside(a, b, c, q):
    """q is seen from corner b inside the polygon angle a-b-c (counter-clockwise loop)."""
    l, r = _o(a, b, q) > 1e-9, _o(b, c, q) > 1e-9
    return (l and r) if _o(a, b, c) >= 0 else (l or r)
def _on(q, a, b):
    """q lies strictly between a and b."""
    if q[:2] in (a[:2], b[:2]): return False
    l = math.dist(a[:2], b[:2])
    return l > 0 and abs(_o(a, b, q))/l < 1e-6 and 0 < (q[0]-a[0])*(b[0]-a[0])+(q[1]-a[1])*(b[1]-a[1]) < l*l
def _intri(p, a, b, c): return _o(a, b, p) >= -1e-9 and _o(b, c, p) >= -1e-9 and _o(c, a, p) >= -1e-9

class Part:
    def __init__(s, name, mat, verts, faces, pieces=None, arcs=None):
        s.name, s.mat = name, mat
        s.verts = [tuple(float(c) for c in v) for v in verts]
        s.faces = faces                       # [[outer, hole, ...]] of vertex indices
        s.pieces = pieces or [list(range(len(verts)))]  # convex pieces as index lists
        s.is_mesh = False; s.crease = None       # crease: draw edges whose face normals have a smaller dot product
        s.grain = s.uv = s.edge = s.draw = None    # grain direction, own texture coordinates, own chamfer size, lighter stand-in for drawings, False: left out of drawings
        s.arcs = arcs or []                   # [(centre, radius, axis 0/1/2, [indices])]
    def tris(s):
        out = []
        for f in s.faces:
            o = f[0]
            if len(f) == 1 and len(o) == 3: out.append(tuple(o)); continue
            n = newell([s.verts[i] for i in o]); k = max(range(3), key=lambda i: abs(n[i]))
            u, v = [(1, 2), (2, 0), (0, 1)][k]
            if n[k] < 0: u, v = v, u
            if len(f) == 1 and len(o) == 4:
                q = [(s.verts[i][u], s.verts[i][v]) for i in o]
                if all(_o(q[i], q[(i+1) % 4], q[(i+2) % 4]) > 0 for i in range(4)):
                    out += [(o[0], o[1], o[2]), (o[0], o[2], o[3])]; continue
            loops = [[(s.verts[i][u], s.verts[i][v], i) for i in l] for l in f]
            out += triangulate(loops[0], loops[1:])
        return out
    def volume(s):
        t = 0.
        for a, b, c in s.tris(): t += dot(s.verts[a], cross(s.verts[b], s.verts[c]))
        return t/6
    def orient(s):
        if s.volume() < 0: s.faces = [[l[::-1] for l in f] for f in s.faces]
        return s
    def moved(s, fn):
        q = Part(s.name, s.mat, [fn(v) for v in s.verts], s.faces, s.pieces, []); q.is_mesh, q.crease, q.uv, q.edge = s.is_mesh, s.crease, s.uv, s.edge; q.draw = s.draw.moved(fn) if s.draw else s.draw
        if s.grain: q.grain = sub(fn(s.grain), fn((0, 0, 0)))
        for c, r, ax, idx in s.arcs:
            c2 = fn(c); p = [q.verts[i] for i in idx]
            if ax == 2 and all(abs(v[2]-c2[2]) < 1e-6 for v in p): q.arcs.append((c2, r, 2, idx))
        return q.orient()

class Model:
    """Everything a component builds. Methods take mm and return nothing."""
    def __init__(s): s.parts = []; s.stack = []; s.info = {}
    # naming -----------------------------------------------------------------
    def group(s, name): return _G(s, name)
    def _add(s, name, mat, verts, faces, pieces=None, arcs=None):
        if mat not in MATERIALS and mat[0] not in "#@": raise KeyError("unknown material "+mat)
        q = Part("/".join(s.stack+[name]), mat, verts, faces, pieces, arcs); F = []
        for f in q.faces:      # a polygon that is not flat would be broken up by SketchUp at random, so split it here
            P = [q.verts[i] for i in f[0]]
            if len(P) > 3 and max(abs(dot(k, sub(v, P[0]))) for k in (norm(newell(P)),) for v in P) > .04: F += [[list(t)] for t in Part("", mat, q.verts, [f]).tris()]
            else: F.append(f)
        q.faces = F; s.parts.append(q.orient())
    # primitives -------------------------------------------------------------
    def box(s, x, y, z, w, d, h, mat="wood", name="box"):
        """Centred on x and y, sitting on z."""
        if min(w, d, h) <= 0: raise ValueError(f"{name}: size must be positive, got {w:.1f} x {d:.1f} x {h:.1f}")
        s.loft([[(x-w/2, y-d/2, k), (x+w/2, y-d/2, k), (x+w/2, y+d/2, k), (x-w/2, y+d/2, k)] for k in (z, z+h)], mat, name)
    def loft(s, rings, mat="wood", name="loft", caps=True, closed=False):
        """Skin between rings with equal point counts. Quads that are not flat are split."""
        n = len(rings[0]); V = [p for r in rings for p in r]; F = []; m = len(rings)
        for k in range(m if closed else m-1):
            for i in range(n):
                a, b = k*n+i, k*n+(i+1) % n; k2 = (k+1) % m; c, d = k2*n+(i+1) % n, k2*n+i
                q = []
                for j in (a, b, c, d):
                    if not q or math.dist(V[q[-1]], V[j]) > 1e-6: q.append(j)
                if len(q) > 1 and math.dist(V[q[0]], V[q[-1]]) < 1e-6: q.pop()
                if len(q) < 3: continue
                if len(q) == 4:
                    nn = norm(cross(sub(V[b], V[a]), sub(V[d], V[a])))
                    if abs(dot(nn, sub(V[c], V[a]))) > 1e-3: F += [[[a, b, c]], [[a, c, d]]]; continue
                F.append([q])
        if caps and not closed:
            for k, rev in ((0, True), (m-1, False)):
                idx = list(range(k*n, k*n+n))
                if max(math.dist(V[i], V[idx[0]]) for i in idx) > 1e-6: F.append([idx[::-1] if rev else idx])
        s._add(name, mat, V, F, [[i for i in range(k*n, k*n+n)]+[((k+1) % m)*n+i for i in range(n)] for k in range(m if closed else m-1)])
    def cyl(s, x, y, z, r, h, mat="metal", name="cyl", r2=None, n=None):
        s.lathe([(r, z), (r if r2 is None else r2, z+h)], x, y, mat, name, n)
    def lathe(s, prof, x=0, y=0, mat="ceramic", name="turned", n=None):
        """Turn a profile [(radius, z)] round a vertical axis. Closed at both ends."""
        n = sides(max(r for r, _ in prof), n)
        s.loft([[(x+max(r, 0)*math.cos(2*math.pi*i/n), y+max(r, 0)*math.sin(2*math.pi*i/n), z) for i in range(n)] for r, z in prof], mat, name)
        s.parts[-1].grain = (0, 0, 1) if prof[-1][1]-prof[0][1] > .6*max(r for r, _ in prof) else (1, 0, 0)
        s.parts[-1].arcs = [((x, y, z), r, 2, list(range(k*n, k*n+n))) for k, (r, z) in enumerate(prof) if r > 1]
    def prism(s, poly, a, b, mat="wood", name="panel", plane="xy", holes=()):
        """Extrude a 2D outline from a to b. plane xy extrudes along z, xz along y, yz along x."""
        f = {"xy": lambda u, v, w: (u, v, w), "xz": lambda u, v, w: (u, w, v), "yz": lambda u, v, w: (w, u, v)}[plane]
        loops = [list(poly) if area2(poly) > 0 else list(poly)[::-1]]+[list(h) if area2(h) < 0 else list(h)[::-1] for h in holes]
        V = []; idx = []
        for L in loops:
            idx.append(list(range(len(V), len(V)+len(L)))); V += L
        n = len(V); F = [[[i+n for i in l] for l in idx], [l[::-1] for l in idx]]
        for l in idx:
            for i, j in zip(l, l[1:]+l[:1]): F.append([[i, j, j+n, i+n]])
        L0 = loops[0]
        convex = not holes and all(_o(L0[i-2], L0[i-1], L0[i]) >= -1e-6 for i in range(len(L0)))
        pcs = None if convex else [list(t)+[i+n for i in t] for t in triangulate(*(lambda q: (q[0], q[1:]))([[(V[i][0], V[i][1], i) for i in l] for l in idx]))]
        s._add(name, mat, [f(u, v, a) for u, v in V]+[f(u, v, b) for u, v in V], F, pcs)
    def ribbon(s, P, Q, a, b, mat="fabric", name="ribbon", plane="xy"):
        """Thin folded sheet between two parallel 2D lines, extruded from a to b."""
        f = {"xy": lambda u, v, w: (u, v, w), "xz": lambda u, v, w: (u, w, v), "yz": lambda u, v, w: (w, u, v)}[plane]
        s.loft([[f(*p, a), f(*q, a), f(*q, b), f(*p, b)] for p, q in zip(P, Q)], mat, name)
    def rod(s, p, q, r, mat="metal", name="rod", n=12, r2=None): s.tube([p, q], r, mat, name, n, r2=r2)
    def tube(s, path, r, mat="metal", name="tube", n=12, r2=None, closed=False):
        """Round bar along a path of 3D points."""
        n = sides(max(r, r2 or 0), n)
        pts = [tuple(map(float, p)) for p in path]; m = len(pts); rings = []; ref = None
        for k in range(m):
            a = pts[k-1] if (k or closed) else pts[k]; b = pts[(k+1) % m] if (k < m-1 or closed) else pts[k]
            t0, t1 = norm(sub(pts[k], a)), norm(sub(b, pts[k])); t = norm(add(t0, t1)) or t1
            if t == (0., 0., 0.): t = t1
            if ref is None: ref = (0, 0, 1) if abs(t[2]) < .9 else (1, 0, 0)
            u = norm(sub(ref, mul(t, dot(ref, t)))); v = cross(t, u); ref = u
            c = max(.5, dot(t, t1 if t1 != (0., 0., 0.) else t0)); rr = (r if r2 is None else r+(r2-r)*k/(m-1))/math.sqrt(c)
            rings.append([add(pts[k], add(mul(u, rr*math.cos(2*math.pi*i/n)), mul(v, rr*math.sin(2*math.pi*i/n)))) for i in range(n)])
        if not closed: rings[0] = _level(rings[0], pts[0], sub(pts[1], pts[0])); rings[-1] = _level(rings[-1], pts[-1], sub(pts[-1], pts[-2]))
        s.loft(rings, mat, name, closed=closed); s.parts[-1].grain = sub(pts[1], pts[0])
    def bar(s, p, q, w, h, mat="wood", name="bar", up=(0, 0, 1), ends=(None, None)):
        """Rectangular bar from p to q. h is measured towards 'up', w across it. ends: normals of the planes that cut it off, square when None."""
        t = norm(sub(q, p)); up = up if abs(dot(t, up)) < .98 else (0, 1, 0)
        v = norm(sub(up, mul(t, dot(up, t)))); u = cross(t, v)
        s.loft([_level([add(c, add(mul(u, i*w/2), mul(v, j*h/2))) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], c, t, e) for c, e in ((p, ends[0]), (q, ends[1]))], mat, name); s.parts[-1].grain = t
    def cushion(s, x, y, z, w, d, h, mat="fabric", name="cushion", r=40):
        """Soft block with rounded plan corners and rounded top and bottom edges."""
        e = min(h/2.2, r, w/3, d/3); rings = []; q = 3 if e > 45 else 2
        for k in range(q+1): a = math.pi/2*k/q; rings.append((e*(1-math.sin(a)), z+e*(1-math.cos(a))))
        rings += [(o, 2*z+h-zz) for o, zz in rings[::-1]]
        s.loft([[(px, py, zz) for px, py in rrect(w-2*o, d-2*o, max(8, r-o), q+1, x, y)] for o, zz in rings], mat, name)
    def mesh(s, verts, faces, mat, name="mesh"): s._add(name, mat, verts, [[list(f)] for f in faces], [list(f) for f in faces]); s.parts[-1].is_mesh = True
    def asset(s, name, x, y, z, w, d, h, part="body"):
        """A baked organic form fitted to a box of w x d x h, centred on x and y, sitting on z."""
        from .surface import asset
        a = asset(name); fit = lambda V: [(x+v[0]*w, y+v[1]*d, z+v[2]*h) for v in V]; q = s.parts
        s.mesh(fit(a["v"]), a["f"], "@"+name, part); q[-1].uv = [[[tuple(t) for t in f]] for f in a["uv"]]
        if q[-1].volume() <= 0: raise ValueError("asset is inside out")
        s.mesh(fit(a["draw_v"]), a["draw_f"], "stone", part); low = q.pop(); low.crease = a["crease"]; q[-1].draw = low
    # composition ------------------------------------------------------------
    def place(s, other, x=0, y=0, z=0, rot=0, name=None, tilt=0):
        """Copy another Model in, tilted about X, turned about Z, then moved."""
        c, k = math.cos(math.radians(rot)), math.sin(math.radians(rot)); ct, kt = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
        def fn(v):
            a, b, e = v; b, e = b*ct-e*kt, b*kt+e*ct
            return (a*c-b*k+x, a*k+b*c+y, e+z)
        for p in other.parts:
            q = p.moved(fn); q.name = "/".join(s.stack+([name] if name else [])+[p.name]); s.parts.append(q)
    def bbox(s):
        V = [v for p in s.parts for v in p.verts]
        return tuple(min(v[i] for v in V) for i in range(3)), tuple(max(v[i] for v in V) for i in range(3))

def instances(m, turns=(), tol=.02):
    """Parts that are the same solid moved or turned share one mesh.

    Returns (meshes, placements): meshes are (material, vertices, faces), placements are
    (part name, mesh index, 3x4 matrix as three rows).
    """
    meshes = []; out = []; near = {}; src = []; seq = {}; lo, hi = m.bbox()
    def fits(V, A):
        """SketchUp measures a turned component by its turned box. That box must not stick out of the model."""
        w = [max(v[i] for v in V) for i in range(3)]
        for i in range(3):
            q = [A[i][j]*w[j] for j in range(3)]
            if A[i][3]+sum(min(0, x) for x in q) < lo[i]-.3 or A[i][3]+sum(max(0, x) for x in q) > hi[i]+.3: return False
        return True
    def frame(V, ix):
        a, b, c = (V[i] for i in ix); e1 = norm(sub(b, a)); e3 = norm(cross(e1, sub(c, a))); return a, (e1, cross(e3, e1), e3)
    for p in m.parts:
        n = len(p.verts); c = tuple(sum(v[i] for v in p.verts)/n for i in range(3)); key = (p.mat, n, repr(p.faces), round(sum(math.dist(v, c) for v in p.verts)/n, 1), id(p.uv) if p.uv else 0, p.edge); hit = None
        if p.mat in turns: seq[key] = j = seq.get(key, -1)+1; key += (j % 3,)
        for k, ix in near.get(key, ()):
            V = meshes[k][1]; o, A = frame(V, ix); q, B = frame(p.verts, ix)
            R = [[sum(B[e][i]*A[e][j] for e in range(3)) for j in range(3)] for i in range(3)]; T = [q[i]-sum(R[i][j]*o[j] for j in range(3)) for i in range(3)]
            if all(abs(sum(R[i][j]*v[j] for j in range(3))+T[i]-w[i]) < tol for v, w in zip(V, p.verts) for i in range(3)) and fits(V, A2 := [[*R[i], T[i]] for i in range(3)]): hit = (k, A2); break
        if hit is None:
            o = [min(v[i] for v in p.verts) for i in range(3)]; V = [tuple(v[i]-o[i] for i in range(3)) for v in p.verts]; b = max(range(n), key=lambda i: math.dist(V[i], V[0])); d = sub(V[b], V[0])
            c = max(range(n), key=lambda i: dot(*[cross(d, sub(V[i], V[0]))]*2)); near.setdefault(key, []).append((len(meshes), (0, b, c))); hit = (len(meshes), [[float(i == j) for j in range(3)]+[o[i]] for i in range(3)]); meshes.append((p.mat, V, p.faces)); src.append(p)
        out.append((p.name, *hit))
    return (meshes, out, src) if turns else (meshes, out)

def _level(ring, c, t, n=None):
    """Cut a leg that ends on the floor (z = 0) flat, the way a joiner would, or any bar along the plane with normal n."""
    t = norm(t)
    if n: return [add(v, mul(t, dot(n, sub(c, v))/dot(n, t))) for v in ring]
    if abs(c[2]) > 1e-9 or abs(t[2]) < .25: return ring
    return [add(v, mul(t, -v[2]/t[2])) for v in ring]

class _G:
    def __init__(s, m, n): s.m, s.n = m, n
    def __enter__(s): s.m.stack.append(s.n)
    def __exit__(s, *a): s.m.stack.pop()

def spread(n, a, b):
    """n positions from a to b inclusive; the middle when n is 1."""
    return [(a+b)/2] if n == 1 else [a+(b-a)*i/(n-1) for i in range(n)]
