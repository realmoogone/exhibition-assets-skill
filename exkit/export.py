"""Writers: GLB, OBJ, scene JSON, SketchUp Ruby and native SKP."""
import json, struct
from pathlib import Path
from .core import ROOT
from .drawing import dxf
from .geom import MATERIALS, cross, norm, sub, dot, newell

def rgba(mat):
    if mat.startswith("#"): return tuple(int(mat[i:i+2], 16) for i in (1, 3, 5))+(1, 0, .6)
    return MATERIALS[mat]

def scene(m):
    return {"format": "exkit-scene/1", "id": m.id, "params": m.params, "info": m.info, "unit": "mm", "up": "z",
            "materials": {k: list(rgba(k)[:4]) for k in sorted({p.mat for p in m.parts})},
            "parts": [{"name": p.name, "material": p.mat, "vertices": [[round(c, 4) for c in v] for v in p.verts], "faces": p.faces} for p in m.parts]}

def corner_normals(p):
    """Triangles with per-corner normals, smooth across edges under 35 degrees."""
    T = p.tris(); N = [cross(sub(p.verts[b], p.verts[a]), sub(p.verts[c], p.verts[a])) for a, b, c in T]; key = [tuple(round(c, 3) for c in v) for v in p.verts]; at = {}
    for k, t in enumerate(T):
        for i in t: at.setdefault(key[i], []).append(k)
    for k, t in enumerate(T):
        u = norm(N[k])
        if u == (0., 0., 0.): continue
        out = []
        for i in t:
            s = (0., 0., 0.)
            for j in at[key[i]]:
                if dot(norm(N[j]), u) > .819: s = (s[0]+N[j][0], s[1]+N[j][1], s[2]+N[j][2])
            out.append((p.verts[i], norm(s)))
        yield out

def glb(m):
    by = {}
    for p in m.parts: by.setdefault(p.name.split("/")[0], []).append(p)
    mats = sorted({p.mat for p in m.parts}); buf = bytearray(); views = []; acc = []; meshes = []; nodes = []
    def put(data, count, kind, ctype, target, mm=None):
        while len(buf) % 4: buf.append(0)
        views.append({"buffer": 0, "byteOffset": len(buf), "byteLength": len(data), "target": target}); buf.extend(data)
        acc.append({"bufferView": len(views)-1, "componentType": ctype, "count": count, "type": kind, **(mm or {})}); return len(acc)-1
    for name, parts in by.items():
        prims = []
        for mat in sorted({p.mat for p in parts}):
            V = {}; idx = []
            for p in parts:
                if p.mat != mat: continue
                for tri in corner_normals(p):
                    for v, n in tri:      # glTF is metres, Y up
                        k = (round(v[0]/1000, 6), round(v[2]/1000, 6), round(-v[1]/1000, 6), round(n[0], 4), round(n[2], 4), round(-n[1], 4)); idx.append(V.setdefault(k, len(V)))
            K = list(V)
            if not K: continue
            pos = put(b"".join(struct.pack("<3f", *k[:3]) for k in K), len(K), "VEC3", 5126, 34962, {"min": [min(k[i] for k in K) for i in range(3)], "max": [max(k[i] for k in K) for i in range(3)]})
            nor = put(b"".join(struct.pack("<3f", *k[3:]) for k in K), len(K), "VEC3", 5126, 34962)
            ind = put(struct.pack(f"<{len(idx)}I", *idx), len(idx), "SCALAR", 5125, 34963)
            prims.append({"attributes": {"POSITION": pos, "NORMAL": nor}, "indices": ind, "material": mats.index(mat)})
        meshes.append({"name": name, "primitives": prims}); nodes.append({"name": name, "mesh": len(meshes)-1})
    lin = lambda c: round((c/255)**2.2, 4); G = []
    for k in mats:
        r, g, b, a, met, rough = rgba(k); e = {"name": k, "pbrMetallicRoughness": {"baseColorFactor": [lin(r), lin(g), lin(b), a], "metallicFactor": met, "roughnessFactor": rough}}
        if a < 1: e["alphaMode"] = "BLEND"
        if k == "light": e["emissiveFactor"] = [1, .9, .7]
        G.append(e)
    nodes.append({"name": m.id, "children": list(range(len(nodes))), "extras": {"exkit_id": m.id, "exkit_params": m.params}})
    while len(buf) % 4: buf.append(0)
    js = json.dumps({"asset": {"version": "2.0", "generator": "exkit"}, "scene": 0, "scenes": [{"nodes": [len(nodes)-1]}], "nodes": nodes, "meshes": meshes, "materials": G, "accessors": acc, "bufferViews": views, "buffers": [{"byteLength": len(buf)}]}, separators=(",", ":")).encode()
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
    else: path.write_text({"dxf": lambda: dxf(m, m.id), "obj": lambda: obj(m), "rb": lambda: ruby(m), "json": lambda: json.dumps(scene(m), ensure_ascii=False)}[fmt](), encoding="utf-8", newline="\n")
    return path
