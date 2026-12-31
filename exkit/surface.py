"""What turns plain geometry into a finished surface at export time: small chamfers and textures at true scale.

Drawings are made from the plain geometry, so they stay clean. Chamfer sizes and texture scale
are in millimetres and do not stretch when a component is resized. Standard library only.
"""
import gzip, json, math
from collections import deque
from pathlib import Path
from .geom import MATERIALS, Part, add, cross, dot, instances, mul, newell, norm, sub

HERE = Path(__file__).resolve().parent
TEXTURES = {"wood": (1200, 600), "wood_dark": (1200, 600), "wood_light": (1200, 600), "wood_red": (1200, 600), "bamboo": (1000, 250), "stone": (900, 900), "concrete": (1600, 1600), "brick": (600, 600), "tile": (600, 600),
            "leather": (300, 300), "fabric": (160, 160), "fabric_warm": (160, 160), "hide": (900, 900), "bronze": (400, 400), "soil": (600, 600), "leaf": (400, 200), "ceramic": (700, 700), "rope": (60, 60)}   # tile size in mm along and across the grain
CHAMFER = {"wood": 2.5, "wood_dark": 2.5, "wood_light": 2.5, "wood_red": 2.5, "bamboo": 1, "stone": 5, "concrete": 4, "brick": 3, "white": 1.5, "grey": 1.5, "dark": 1.5, "red": 2, "metal": 1, "metal_black": 1, "iron": 1.2, "brass": 1, "bronze": 1.5, "leather": 4, "fabric": 6, "fabric_warm": 6, "ceramic": 2}
GRAINED = {"wood", "wood_red", "wood_dark", "wood_light", "stone", "concrete"}      # repeated parts take turns between three cuts of the same board
MAX_FACES = 14000

def asset(name, _c={}):
    """A baked organic form: vertices in a unit box, faces, texture coordinates, and a light version for drawings."""
    if name not in _c: _c[name] = json.loads(gzip.decompress((HERE/"assets"/f"{name}.json.gz").read_bytes()))
    return _c[name]

def texture(mat):
    """(file, tile width mm, tile height mm) or None."""
    if mat.startswith("@"): return HERE/"assets"/f"{mat[1:]}.jpg", 1., 1.
    return (HERE/"textures"/f"{mat}.jpg", *TEXTURES[mat]) if mat in TEXTURES else None

def chamfer(V, F, c):
    """Cut every hard convex edge back by c on both faces. Returns (vertices, faces, hidden edges) or None if it does not fit."""
    N = [norm(newell([V[i] for i in f[0]])) for f in F]; E = {}
    for k, f in enumerate(F):
        for l in f:
            for a, b in zip(l, l[1:]+l[:1]):
                if (a, b) in E or a == b: return None
                E[a, b] = k
    off = {}
    for (a, b), k in E.items():
        g = E.get((b, a))
        if g is None: return None
        hard = dot(N[k], N[g]) < .8
        off[a, b] = c if hard and dot(cross(N[k], N[g]), sub(V[b], V[a])) > 0 else 0.
        if off[a, b] and math.dist(V[a], V[b]) < 2.2*c and dot(N[k], N[g]) < .8 and len(F) < 30: return None
    if not any(off.values()): return None
    W = []; key = {}; at = {}; out = []
    def put(p):
        q = tuple(round(x, 4) for x in p)
        if q not in key: key[q] = len(W); W.append(p)
        return key[q]
    for k, f in enumerate(F):
        g = []
        for l in f:
            m = len(l); R = []
            for i, v in enumerate(l):
                a, b = l[i-1], l[(i+1) % m]; d1, d2 = norm(sub(V[v], V[a])), norm(sub(V[b], V[v])); o1, o2 = off[a, v], off[v, b]; n1, n2 = cross(N[k], d1), cross(N[k], d2); s = dot(n1, d2)
                if abs(s) < .05:
                    if abs(o1-o2) > 1e-9: return None
                    x = mul(n1, o1)
                else: x = add(mul(d2, (o1-o2*dot(n1, n2))/s), mul(n2, o2))
                if math.sqrt(dot(x, x)) > 4*c: return None
                at[k, v, l[i-1]] = at[k, v] = j = put(add(V[v], x)); R.append(j)
            for i in range(m):
                p, q = R[i], R[(i+1) % m]
                if p == q or dot(sub(W[q], W[p]), sub(V[l[(i+1) % m]], V[l[i]])) <= 0: return None
            g.append(R)
        out.append(g)
    hide = set(); link = {}; flat = lambda P: [p for i, p in enumerate(P) if p != P[i-1]]
    def emit(P):
        P = flat(P)
        if len(P) < 3 or len(set(P)) < len(P): return len(set(P)) < 3
        n = norm(newell([W[i] for i in P])); T = [P] if len(P) == 3 or max(abs(dot(n, sub(W[i], W[P[0]]))) for i in P) < .02 else [[P[0], P[i], P[i+1]] for i in range(1, len(P)-1)]
        for t in T:
            out.append([t]); hide.update((min(a, b), max(a, b)) for a, b in zip(t, t[1:]+t[:1]))
        return True
    for (a, b), k in E.items():
        g = E[b, a]
        if a < b and not emit([at[k, b], at[k, a], at[g, a], at[g, b]]): return None
        link[b, k] = g
    seen = set()
    for (v, k) in link:
        if (v, k) in seen: continue
        P = []; j = k
        while (v, j) not in seen:
            seen.add((v, j)); P.append(at[j, v]); j = link.get((v, j))
            if j is None: return None
        if not emit(P): return None
    D = {}
    for f in out:
        for l in f:
            for a, b in zip(l, l[1:]+l[:1]): D[a, b] = D.get((a, b), 0)+1
    return (W, out, hide) if all(n == 1 and D.get((b, a)) == 1 for (a, b), n in D.items()) else None

def unfold(V, F, grain, tile, seed):
    """Texture coordinates per face corner. Faces that meet smoothly are laid out flat next to each other, so nothing stretches."""
    N = [norm(newell([V[i] for i in f[0]])) for f in F]; E = {}; S = [math.sqrt(dot(n, n)) for n in (newell([V[i] for i in f[0]]) for f in F)]
    for k, f in enumerate(F):
        for l in f:
            for a, b in zip(l, l[1:]+l[:1]): E[a, b] = k
    M = [None]*len(F); r = (seed*.6180339+.137) % 1, (seed*.7548776+.311) % 1
    for s in sorted(range(len(F)), key=lambda i: -S[i]):
        if M[s]: continue
        u = sub(grain, mul(N[s], dot(grain, N[s])))
        if dot(u, u) < .02: g = (0, 0, 1) if abs(N[s][2]) < .7 else (1, 0, 0); u = sub(g, mul(N[s], dot(g, N[s])))
        u = norm(u); o = V[F[s][0][0]]; v = cross(N[s], u); M[s] = (o, u, v, dot(sub(o, V[0]), u), dot(sub(o, V[0]), v)); Q = deque([s])     # each patch takes the texture at its own position
        while Q:
            k = Q.popleft(); o, eu, ev, x, y = M[k]
            for l in F[k]:
                for a, b in zip(l, l[1:]+l[:1]):
                    g = E.get((b, a))
                    if g is None or M[g] or dot(N[k], N[g]) < .69: continue
                    d = norm(sub(V[b], V[a])); c, h = dot(d, eu), dot(d, ev); w = cross(N[g], d); p = sub(V[a], o)     # turn the neighbour about the shared edge
                    u = norm(sub(mul(d, c), mul(w, h))); q = sub(grain, mul(N[g], dot(grain, N[g]))); q = mul(norm(q), 1 if dot(q, u) > 0 else -1)
                    if dot(q, u) > .9: u = q                 # follow the grain on surfaces that curve both ways, such as barrels
                    M[g] = (V[a], u, cross(N[g], u), x+dot(p, eu), y+dot(p, ev)); Q.append(g)
    return [[[(round((x+dot(sub(V[i], o), eu))/tile[0]+r[0], 5), round((y+dot(sub(V[i], o), ev))/tile[1]+r[1], 5)) for i in l] for l in f] for f, (o, eu, ev, x, y) in zip(F, M)]

class Mesh:
    """mat, verts, faces [[outer, hole, ...]], uv in the same nesting or None, hide: edges to hide without smoothing."""
    def __init__(s, mat, verts, faces, uv, hide): s.mat, s.verts, s.faces, s.uv, s.hide = mat, verts, faces, uv, hide
    def corners(s):
        """Triangles as vertex indices with their texture coordinates."""
        p = Part("", s.mat, s.verts, []); out = []
        for k, f in enumerate(s.faces):
            p.faces = [f]; at = {i: t for l, q in zip(f, s.uv[k]) for i, t in zip(l, q)} if s.uv else {}
            out += [(t, [at.get(i, (0, 0)) for i in t]) for t in p.tris()]
        return out

def dress(m):
    """Finished meshes and placements of a model: [Mesh], [(part name, mesh index, 3x4 matrix)]."""
    M, P, src = instances(m, GRAINED); out = [None]*len(M); size = [max(max(v[i] for v in V)-min(v[i] for v in V) for i in range(3)) for _, V, _ in M]; total = sum(len(F) for _, _, F in M)
    for k in sorted(range(len(M)), key=lambda k: -size[k]):
        mat, V, F = M[k]; s = src[k]; hide = set()
        if s.uv: out[k] = Mesh(mat, V, F, s.uv, hide); continue
        c = CHAMFER.get(mat, 1.5 if mat.startswith("#") else 0) if s.edge is None else s.edge; thin = min(max(v[i] for v in V)-min(v[i] for v in V) for i in range(3)); c = min(c, thin*.16, size[k]*.02)
        if c >= .25 and not s.is_mesh and len(F) < 400:
            for q in (c, c/2):
                r = chamfer(V, F, q)
                if r:
                    if total+len(r[1])-len(F) <= MAX_FACES: total += len(r[1])-len(F); V, F, hide = r
                    break
        t = texture(mat); g = s.grain
        if t and g is None: g = max((sub(M[k][1][b], M[k][1][a]) for f in M[k][2] for l in f for a, b in zip(l, l[1:]+l[:1])), key=lambda d: round(dot(d, d), 1))
        out[k] = Mesh(mat, V, F, unfold(V, F, norm(g), t[1:], k+1) if t else None, hide)
    return out, P
