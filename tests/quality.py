"""Mesh quality of every preset: flickering faces, slivers, bent polygons, repeated geometry, weight.

python tests/quality.py [id ...]      add -v to name the parts
"""
import sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from exkit import core
from exkit.geom import cross, dot, newell, norm, sub

MAX_FACES = 18000        # one component may not be heavier than this at any preset


def clip(P, Q):
    """Overlap area of two counter-clockwise triangles."""
    for a, b in zip(Q, Q[1:]+Q[:1]):
        out = []; s = [(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]) for p in P]
        for i in range(len(P)):
            p, q, u, v = P[i-1], P[i], s[i-1], s[i]
            if (u > 0) != (v > 0): t = u/(u-v); out.append((p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t))
            if v > 0: out.append(q)
        P = out
        if len(P) < 3: return 0.
    return abs(sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(P, P[1:]+P[:1])))/2


def flicker(m):
    """Pairs of parts with different materials whose faces lie in one plane, look the same way and overlap."""
    G = {}; out = {}; low = [min(v[2] for v in p.verts) for p in m.parts]
    for k, p in enumerate(m.parts):
        for t in p.tris():
            a, b, c = (p.verts[i] for i in t); n = cross(sub(b, a), sub(c, a)); l = dot(n, n)**.5
            if l < 2: continue
            n = tuple(x/l for x in n)
            if n[2] < -.99 and abs(a[2]-low[k]) < .3: continue        # underside of something that stands on a surface
            G.setdefault((tuple(round(x, 2)+0. for x in n), round(dot(n, a)*5)), []).append((k, n, a, b, c))
    for (_, d), T in G.items():
        if len({m.parts[t[0]].mat for t in T}) < 2: continue
        ax = max(range(3), key=lambda i: abs(T[0][1][i])); u, v = [(1, 2), (2, 0), (0, 1)][ax]; w = abs(T[0][1][ax]); Q = []
        for k, n, *t in T:
            q = [(p[u], p[v]) for p in t]
            if n[ax] < 0: q = q[::-1]
            Q.append((min(p[0] for p in q), max(p[0] for p in q), min(p[1] for p in q), max(p[1] for p in q), k, q))
        Q.sort(key=lambda q: q[0])
        for i, a in enumerate(Q):
            for b in Q[i+1:]:
                if b[0] >= a[1]: break
                if b[2] >= a[3] or b[3] <= a[2] or m.parts[a[4]].mat == m.parts[b[4]].mat: continue
                s = clip(a[5], b[5])/w
                if s > 25: j = tuple(sorted((a[4], b[4]))); out[j] = out.get(j, 0)+s
    return out


def run(a):
    c, n = a; m = core.make(c, **core.load(c).META["presets"][n]); bent = sliver = 0
    for p in m.parts:
        if p.mat[:1] == "@": continue        # baked meshes are checked when they are baked
        for f in p.faces:
            P = [p.verts[i] for i in f[0]]; k = norm(newell(P))
            if k == (0., 0., 0.): sliver += 1; continue
            if len(P) > 3 and max(abs(dot(k, sub(q, P[0]))) for q in P) > .05: bent += 1
    z = flicker(m); names = sorted({(m.parts[i].name+" x "+m.parts[j].name) for i, j in z})
    return f"{c}/{n}", sum(len(p.faces) for p in m.parts), bent, sliver, len(z), names


if __name__ == "__main__":
    v = "-v" in sys.argv; ids = [a for a in sys.argv[1:] if a != "-v"] or [m.META["id"] for m in core.load_all()]; J = [(i, p) for i in ids for p in core.load(i).META["presets"]]; t = time.time(); bad = 0
    with ProcessPoolExecutor(8) as ex: R = list(ex.map(run, J, chunksize=3))
    for i, f, b, s, z, names in R:
        if b or s or z or f > MAX_FACES: bad += 1; print(i, f"faces {f}"*(f > MAX_FACES), f"bent {b}"*(b > 0), f"slivers {s}"*(s > 0), f"flicker {z}"*(z > 0), "; ".join(names[:9 if v else 2]))
    F = sorted(r[1] for r in R); print(f"{len(R)} presets, {bad} with problems, median {F[len(F)//2]} faces, heaviest {F[-1]}, {time.time()-t:.0f}s"); sys.exit(bool(bad))
