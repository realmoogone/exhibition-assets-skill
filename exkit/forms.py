"""Shared natural and turned forms used by several components."""
import math, random
from .geom import cross, norm, add, mul


def blade(m, base, direction, length, width, sag=0., mat="leaf", name="leaves/leaf"):
    """One thin low-poly leaf."""
    u = norm(direction); v = norm(cross(u, (0, 0, 1))) if abs(u[2]) < .99 else (1, 0, 0)
    g = lambda t, q: tuple(base[i]+u[i]*length*t+v[i]*q+(-sag*t*t if i == 2 else 0) for i in range(3))
    V = [g(0, -width*.12), g(0, width*.12), g(.45, width/2), g(1, width*.06), g(1, -width*.06), g(.45, -width/2)]; V += [(a, b, c-3) for a, b, c in V]
    F = [(0, 1, 2), (0, 2, 5), (5, 2, 3), (5, 3, 4)]; F += [tuple(i+6 for i in f[::-1]) for f in F]
    F += [q for i in range(6) for j in [(i+1) % 6] for q in ((j, i, i+6), (j, i+6, j+6))]
    m.mesh(V, F, mat, name)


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
