"""Shared natural and turned forms used by several components."""
import math, random
from .geom import cross, norm, add, mul


def blade(m, base, direction, length, width, sag=0., mat="leaf", name="leaves/leaf"):
    """One thin low-poly leaf."""
    u = norm(direction); v = norm(cross(u, (0, 0, 1))) if abs(u[2]) < .99 else (1, 0, 0)
    g = lambda t, q, z=0: tuple(base[i]+u[i]*length*t+v[i]*q+(-sag*t*t-z if i == 2 else 0) for i in range(3)); e = max(2., width*.12)
    m.mesh([g(0, 0), g(.45, width/2), g(1, 0), g(.45, -width/2), g(.45, 0, e)], [(0, 1, 3), (1, 2, 3), (1, 0, 4), (2, 1, 4), (3, 2, 4), (0, 3, 4)], mat, name)


def branches(m, start, direction, length, radius, levels, r, split=3, spread=.6, mat="wood_dark", up=.25):
    """Recursive branching. Returns the tips as (point, direction)."""
    d = norm(direction); mid = add(add(start, mul(d, length*.5)), (r.uniform(-.05, .05)*length, r.uniform(-.05, .05)*length, 0)); end = add(start, mul(d, length))
    m.tube([start, mid, end], radius, mat, "branches/branch", 8 if radius > 15 else 6, r2=max(1.5, radius*.62))
    if levels <= 0: return [(end, d)]
    out = []; a0 = r.uniform(0, 6.28); s = norm(cross(d, (0, 0, 1))) if abs(d[2]) < .95 else (1, 0, 0); t = cross(d, s)
    for i in range(split):
        a = a0+2*math.pi*i/split+r.uniform(-.3, .3); q = r.uniform(.7, 1.2)*spread
        n = add(add(d, add(mul(s, q*math.cos(a)), mul(t, q*math.sin(a)))), (0, 0, up)); out += branches(m, end, n, length*r.uniform(.62, .8), max(1.6, radius*.62), levels-1, r, split, spread, mat, up)
    return out


def blob(m, x, y, z, rx, ry, rz, r, rough=.12, mat="leaf", name="crown", detail=1):
    """Faceted ellipsoid, used for tree crowns, hedges and small stones."""
    g = (1+5**.5)/2; V = [norm(v) for v in ((-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1))]
    F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for _ in range(detail):
        C = {}; Q = []
        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k not in C: V.append(norm(tuple((p+q)/2 for p, q in zip(V[a], V[b])))); C[k] = len(V)-1
            return C[k]
        for a, b, c in F: p, q, s = mid(a, b), mid(b, c), mid(c, a); Q += [(a, p, s), (b, q, p), (c, s, q), (p, q, s)]
        F = Q
    P = []
    for v in V: k = 1+r.uniform(-rough, rough); P.append((x+v[0]*rx*k, y+v[1]*ry*k, z+v[2]*rz*k))
    m.mesh(P, F, mat, name); m.parts[-1].crease = .99999


def legs4(m, w, d, h, s, mat, inset=0, splay=0, name="legs/leg"):
    """Four square legs; splay moves the feet outwards."""
    for i in (-1, 1):
        for j in (-1, 1): x, y = i*(w/2-inset-s/2), j*(d/2-inset-s/2); m.bar((x+i*splay, y+j*splay, 0), (x, y, h), s, s, mat, name, (0, 1, 0)) if splay else m.box(x, y, 0, s, s, h, mat, name)


def fluted(m, x, y, z, r, h, mat="stone", name="shaft", flutes=16, r2=None, depth=.07):
    """Column shaft with shallow flutes."""
    r2 = r if r2 is None else r2; n = flutes*4
    ring = lambda q, e: [(x+q*(1-depth*max(0, math.sin(math.pi*2*k/4+.01)) if k % 4 in (1, 3) else (1-depth if k % 4 == 2 else 1))*math.cos(2*math.pi*k/n), y+q*(1-depth*max(0, math.sin(math.pi*2*k/4+.01)) if k % 4 in (1, 3) else (1-depth if k % 4 == 2 else 1))*math.sin(2*math.pi*k/n), e) for k in range(n)]
    m.loft([ring(r, z), ring(r2, z+h)], mat, name)


def settle(m):
    """Move everything so that the lowest point stands on the floor."""
    lo = m.bbox()[0][2]
    for p in m.parts: p.verts = [(x, y, z-lo) for x, y, z in p.verts]; p.arcs = [((c[0], c[1], c[2]-lo), r, a, i) for c, r, a, i in p.arcs]


def exact(m, crease=.75):
    """Use every facet of the last part for hidden lines. Needed when its sections are not convex."""
    p = m.parts[-1]; p.pieces = [list(t) for t in p.tris()]; p.is_mesh = True; p.crease = crease


def outline(cells):
    """Boundary loops of a set of grid cells, as [(column, row)] corner lists; the first entry of each tuple is an outer loop."""
    E = {}
    for c, r in cells:
        for d, a, b in (((0, -1), (c, r), (c+1, r)), ((1, 0), (c+1, r), (c+1, r+1)), ((0, 1), (c+1, r+1), (c, r+1)), ((-1, 0), (c, r+1), (c, r))):
            if (c+d[0], r+d[1]) not in cells: E[a] = b
    out = []
    while E:
        a = s = next(iter(E)); L = [s]
        while True:
            b = E.pop(a)
            if b == s: break
            L.append(b); a = b
        L = [v for i, v in enumerate(L) if (L[i-1][0]-v[0])*(L[(i+1) % len(L)][1]-v[1]) != (L[i-1][1]-v[1])*(L[(i+1) % len(L)][0]-v[0])]; out.append(L)
    return out


def leaf(m, base, direction, length, width, sag=0., mat="leaf", name="leaves/leaf", shape=(0, .75, 1, .72, 0), fold=.12):
    """Broad leaf with a lowered midrib. shape gives the half width along the leaf, 0 to 1."""
    u = norm(direction); v = norm(cross(u, (0, 0, 1))) if abs(u[2]) < .99 else (1, 0, 0); w = cross(v, u); n = len(shape)-1; R = []
    for i, k in enumerate(shape):
        t = i/n; c = add(add(base, mul(u, length*t)), (0, 0, -sag*t*t)); q = width/2*k; R.append([add(c, mul(v, -q)), add(c, mul(w, -max(1.5, width*fold)*(k > 0))), add(c, mul(v, q))])
    m.loft(R, mat, name, caps=shape[0] > 0 or shape[-1] > 0)


def nets(m, f, lo, hi, n, mat="stone", name="rock", fit=None):
    """Closed mesh of the surface f(x, y, z) = 0 (negative inside), by naive surface nets on an n[0] x n[1] x n[2] grid."""
    s = [(hi[i]-lo[i])/n[i] for i in range(3)]; G = {}; P = lambda i, j, k: (lo[0]+i*s[0], lo[1]+j*s[1], lo[2]+k*s[2])
    for i in range(n[0]+1):
        for j in range(n[1]+1):
            for k in range(n[2]+1): G[i, j, k] = 1. if 0 in (i, j, k) or (i, j, k) == () or i == n[0] or j == n[1] or k == n[2] else f(*P(i, j, k))
    V = []; at = {}; C = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]; E = [(a, b) for a in C for b in C if a < b and sum(x != y for x, y in zip(a, b)) == 1]
    for i in range(n[0]):
        for j in range(n[1]):
            for k in range(n[2]):
                g = {c: G[i+c[0], j+c[1], k+c[2]] for c in C}
                if min(g.values()) >= 0 or max(g.values()) < 0: continue
                q = [tuple(a[e]+(b[e]-a[e])*g[a]/(g[a]-g[b]) for e in range(3)) for a, b in E if (g[a] < 0) != (g[b] < 0)]; at[i, j, k] = len(V); V.append([lo[e]+((i, j, k)[e]+sum(x[e] for x in q)/len(q))*s[e] for e in range(3)])
    F = []
    for (i, j, k), g in G.items():
        for e, (a, b) in enumerate((((0, 1, 0), (0, 0, 1)), ((0, 0, 1), (1, 0, 0)), ((1, 0, 0), (0, 1, 0)))):
            o = (i+(e == 0), j+(e == 1), k+(e == 2))
            if o not in G or (g < 0) == (G[o] < 0): continue
            q = [at[i-a[0]*x-b[0]*y, j-a[1]*x-b[1]*y, k-a[2]*x-b[2]*y] for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]; F.append(q if g < 0 else q[::-1])
    if fit:
        a = [min(v[e] for v in V) for e in range(3)]; b = [max(v[e] for v in V) for e in range(3)]
        for v in V:
            for e in range(3): v[e] = fit[0][e]+(v[e]-a[e])/(b[e]-a[e])*(fit[1][e]-fit[0][e])
            if v[2] < fit[0][2]+(fit[1][2]-fit[0][2])*.012: v[2] = fit[0][2]
    m.mesh(V, F, mat, name); m.parts[-1].crease = .8


def curve(P, n=4):
    """Smooth line through the given points, n steps between each pair. Works for 2D and 3D points."""
    Q = [P[0], *P, P[-1]]; out = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]):
        for i in range(n): t = i/n; out.append(tuple(.5*(2*q+(r-o)*t+(2*o-5*q+4*r-s)*t*t+(3*q-o-3*r+s)*t**3) for o, q, r, s in zip(a, b, c, d)))
    return out+[tuple(P[-1])]


def leafy(g, r, n, size, mat="leaf", flat=0):
    """One mesh of n folded leaves: a ball of radius r, or a square patch of side 2r and thickness flat facing up. Repeat it with place()."""
    V = []; F = []
    for _ in range(n):
        if flat: b = (g.uniform(-r, r), g.uniform(-r, r), g.uniform(-flat, 0)); d = norm((g.gauss(0, 1), g.gauss(0, 1), g.uniform(.15, 1.1)))
        else: d = norm((g.gauss(0, 1), g.gauss(0, 1), g.gauss(.15, 1))); q = r*g.uniform(.35, .86); b = mul(d, q); d = norm(add(d, (g.uniform(-.7, .7), g.uniform(-.7, .7), g.uniform(-.8, .3))))
        s = size*g.uniform(.75, 1.2); v = norm(cross(d, (g.uniform(-.5, .5), g.uniform(-.5, .5), 1))); w = cross(v, d); k = len(V); at = lambda t, q, e: tuple(b[i]+d[i]*s*t+v[i]*s*q+w[i]*s*e for i in range(3))
        V += [at(0, 0, 0), at(.45, .27, .06), at(1, 0, -.1), at(.45, -.27, .06), at(.45, 0, -.03)]; F += [tuple(k+i for i in f) for f in ((0, 3, 1), (1, 3, 2), (1, 4, 0), (2, 4, 1), (3, 4, 2), (0, 4, 3))]
    from .geom import Model
    m = Model(); m.mesh(V, F, mat, "leaves"); return m
