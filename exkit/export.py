"""Writers: GLB, OBJ, scene JSON, SketchUp Ruby and native SKP."""
import json, struct
from pathlib import Path
from .core import ROOT
from .drawing import dxf
from .geom import MATERIALS, Part, cross, norm, sub, dot, newell
from .surface import asset, dress, texture

def rgba(mat):
    if mat.startswith("#"): return tuple(int(mat[i:i+2], 16) for i in (1, 3, 5))+(1, 0, .6)
    if mat.startswith("@"): return tuple(asset(mat[1:])["rgb"])+(1, 0, .9)
    return MATERIALS[mat]

def flat(q):
    """Faces, texture coordinates and hidden edges with every bent polygon cut into triangles and needle faces left out: SketchUp refuses both."""
    def needle(l): P = [q.verts[i] for i in l]; a = newell(P); return dot(a, a)**.5 < .03*max(dot(d, d)**.5 for i, u in enumerate(P) for v in P[:i] for d in (sub(u, v),))
    F = []; W = []; H = {tuple(sorted(e)) for e in q.hide}
    for k, f in enumerate(q.faces):
        if len(f[0]) < 9 and needle(f[0]): H |= {tuple(sorted(e)) for e in zip(f[0], f[0][1:]+f[0][:1])}; continue
        P = [q.verts[i] for l in f for i in l]; n = norm(newell([q.verts[i] for i in f[0]])); h = [dot(n, v) for v in P]
        if len(P) < 4 or max(h)-min(h) < .01: F.append(f); W.append(q.uv[k] if q.uv else None); continue
        p = Part("", q.mat, q.verts, [f]); at = {i: t for l, w in zip(f, q.uv[k]) for i, t in zip(l, w)} if q.uv else {}; rim = {tuple(sorted(e)) for l in f for e in zip(l, l[1:]+l[:1])}
        for t in p.tris():
            if needle(t): continue
            F.append([list(t)]); W.append([[at[i] for i in t]] if q.uv else None); H |= {tuple(sorted(e)) for e in zip(t, [*t[1:], t[0]])}-rim
    return {"faces": F, "uv": W if q.uv else None, "hide": sorted(H)}

def scene(m):
    """Each mesh once, then every part as (mesh, 3x4 matrix). vertex in the model = matrix * vertex of the mesh."""
    M, P = dress(m); clean = lambda x: 0. if abs(x) < 5e-10 else round(x, 9)
    return {"format": "exkit-scene/3", "id": m.id, "params": m.params, "info": m.info, "unit": "mm", "up": "z",
            "materials": {k: list(rgba(k)[:4]) for k in sorted({p.mat for p in m.parts})},
            "textures": {k: {"file": str(t[0]), "mm": t[1:]} for k in sorted({p.mat for p in m.parts}) if (t := texture(k))},
            "meshes": [{"material": q.mat, "vertices": [[round(c, 4) for c in v] for v in q.verts], **flat(q)} for q in M],
            "parts": [{"name": n, "mesh": k, "matrix": [[clean(x) for x in r] for r in A]} for n, k, A in P]}

def corner_normals(q):
    """Triangles with per-corner position, normal and texture coordinate, smooth across edges under 35 degrees."""
    C = q.corners(); T = [t for t, _ in C]; N = [cross(sub(q.verts[b], q.verts[a]), sub(q.verts[c], q.verts[a])) for a, b, c in T]; key = [tuple(round(c, 3) for c in v) for v in q.verts]; at = {}
    for k, t in enumerate(T):
        for i in t: at.setdefault(key[i], []).append(k)
    for k, (t, W) in enumerate(C):
        u = norm(N[k])
        if u == (0., 0., 0.): continue
        out = []
        for i, w in zip(t, W):
            s = (0., 0., 0.)
            for j in at[key[i]]:
                if dot(norm(N[j]), u) > (.5 if q.mat[0] == "@" else .819): s = (s[0]+N[j][0], s[1]+N[j][1], s[2]+N[j][2])
            out.append((q.verts[i], norm(s), w))
        yield out

def glb(m):
    M, P = dress(m); mats = sorted({q.mat for q in M}); buf = bytearray(); views = []; acc = []; meshes = []; nodes = []; tops = []; use = {}; geo = {}
    def view(data, **k):
        while len(buf) % 4: buf.append(0)
        views.append({"buffer": 0, "byteOffset": len(buf), "byteLength": len(data), **k}); buf.extend(data); return len(views)-1
    def put(data, count, kind, ctype, target, mm=None): acc.append({"bufferView": view(data, target=target), "componentType": ctype, "count": count, "type": kind, **(mm or {})}); return len(acc)-1
    def corners(k):
        if k not in geo: geo[k] = list(corner_normals(M[k]))
        return geo[k]
    def primitives(items):
        prims = []
        for mat in sorted({M[k].mat for k, _ in items}):
            V = {}; idx = []; tx = texture(mat)
            for k, A in items:
                if M[k].mat != mat: continue
                for tri in corners(k):
                    for v, n, t in tri:      # glTF is metres, Y up
                        if A: v = [dot(A[i], v)+A[i][3] for i in range(3)]; n = [dot(A[i], n) for i in range(3)]
                        q = (round(v[0]/1000, 6), round(v[2]/1000, 6), round(-v[1]/1000, 6), round(n[0], 3), round(n[2], 3), round(-n[1], 3), *((round(t[0], 4), round(1-t[1], 4)) if tx else ())); idx.append(V.setdefault(q, len(V)))
            K = list(V)
            if not K: continue
            at = {"POSITION": put(b"".join(struct.pack("<3f", *k[:3]) for k in K), len(K), "VEC3", 5126, 34962, {"min": [min(k[i] for k in K) for i in range(3)], "max": [max(k[i] for k in K) for i in range(3)]}),
                  "NORMAL": put(b"".join(struct.pack("<3f", *k[3:6]) for k in K), len(K), "VEC3", 5126, 34962)}
            if tx: at["TEXCOORD_0"] = put(b"".join(struct.pack("<2f", *k[6:]) for k in K), len(K), "VEC2", 5126, 34962)
            s = len(K) < 65535; prims.append({"attributes": at, "indices": put(struct.pack(f"<{len(idx)}{'H' if s else 'I'}", *idx), len(idx), "SCALAR", 5123 if s else 5125, 34963), "material": mats.index(mat)})
        return prims
    for n, k, A in P: use.setdefault(n.split("/")[0], {}).setdefault(k, []).append((n, A))
    for name, G in use.items():
        loose = []; kids = []
        for k, U in G.items():
            w = len(M[k].verts)*24
            if len(U) < 4 or (len(U)-1)*w < 3000 or len(U)*180 > (len(U)-1)*w: loose += [(k, A) for _, A in U]; continue     # repeat a mesh only when that is clearly smaller
            meshes.append({"name": U[0][0], "primitives": primitives([(k, None)])})
            for n, A in U:
                R = [[A[i][j]*(-1)**((i == 1)+(j == 1)) for j in (0, 2, 1)] for i in (0, 2, 1)]; T = [A[0][3]/1000, A[2][3]/1000, -A[1][3]/1000]      # Z up, mm to Y up, m
                nodes.append({"name": n.rpartition("/")[2], "mesh": len(meshes)-1, "matrix": [round(x, 7)+0. for j in range(3) for x in (R[0][j], R[1][j], R[2][j], 0)]+[round(x, 6)+0. for x in T]+[1]}); kids.append(len(nodes)-1)
        node = {"name": name}
        if loose: meshes.append({"name": name, "primitives": primitives(loose)}); node["mesh"] = len(meshes)-1
        if kids: node["children"] = kids
        nodes.append(node); tops.append(len(nodes)-1)
    lin = lambda c: round((c/255)**2.2, 4); G = []; images = []
    for k in mats:
        r, g, b, a, met, rough = rgba(k); tx = texture(k); e = {"name": k, "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1] if tx else [lin(r), lin(g), lin(b), a], "metallicFactor": met, "roughnessFactor": rough}}
        if tx: images.append({"bufferView": view(tx[0].read_bytes()), "mimeType": "image/jpeg", "name": k}); e["pbrMetallicRoughness"]["baseColorTexture"] = {"index": len(images)-1}
        if a < 1: e["alphaMode"] = "BLEND"
        if k == "light": e["emissiveFactor"] = [1, .9, .7]
        G.append(e)
    nodes.append({"name": m.id, "children": tops, "extras": {"exkit_id": m.id, "exkit_params": m.params}})
    while len(buf) % 4: buf.append(0)
    tex = {"images": images, "samplers": [{"magFilter": 9729, "minFilter": 9987, "wrapS": 10497, "wrapT": 10497}], "textures": [{"source": i, "sampler": 0} for i in range(len(images))]} if images else {}
    js = json.dumps({"asset": {"version": "2.0", "generator": "exkit"}, "scene": 0, "scenes": [{"nodes": [len(nodes)-1]}], "nodes": nodes, "meshes": meshes, "materials": G, **tex, "accessors": acc, "bufferViews": views, "buffers": [{"byteLength": len(buf)}]}, separators=(",", ":")).encode()
    js += b" "*(-len(js) % 4)
    return struct.pack("<4sII", b"glTF", 2, 28+len(js)+len(buf))+struct.pack("<I4s", len(js), b"JSON")+js+struct.pack("<I4s", len(buf), b"BIN\0")+bytes(buf)

def obj(m):
    o = ["# exkit "+m.id+", millimetres, Z up"]; n = 1
    for p in m.parts:
        o += ["o "+p.name.replace(" ", "_"), "usemtl "+p.mat.replace("#", "c")]+["v %.4f %.4f %.4f" % v for v in p.verts]+["f %d %d %d" % (a+n, b+n, c+n) for a, b, c in p.tris()]; n += len(p.verts)
    return "\n".join(o)+"\n"

def ruby(m):
    """A single file to run in SketchUp: Window > Ruby Console > load 'path.rb'."""
    return (ROOT/"sketchup"/"exkit.rb").read_text(encoding="utf-8")+"\nExKit.insert_scene(JSON.parse(<<'EXKIT_JSON'))\n"+json.dumps(scene(m), separators=(",", ":"))+"\nEXKIT_JSON\n"

def soft_edges(p):
    """Vertex-index pairs whose neighbouring faces differ by less than 41 degrees."""
    E = {}
    for f in p.faces:
        n = norm(newell([p.verts[i] for i in f[0]]))
        for l in f:
            for a, b in zip(l, l[1:]+l[:1]): E.setdefault((min(a, b), max(a, b)), []).append(n)
    return {k for k, n in E.items() if len(n) == 2 and dot(*n) > .75}

def write(m, fmt, path):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "glb": path.write_bytes(glb(m))
    elif fmt == "skp":
        from .skp import write_skp
        write_skp(m, path)
    elif fmt == "dwg":
        from .dwg import write_dwg
        write_dwg([(dxf(m, m.id), path)])
    else: path.write_bytes({"dxf": lambda: dxf(m, m.id), "obj": lambda: obj(m), "rb": lambda: ruby(m), "json": lambda: json.dumps(scene(m), ensure_ascii=False)}[fmt]().encode("utf-8"))
    return path
