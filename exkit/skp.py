"""Native .skp output through SketchUp's C API (needs SketchUp on Windows, no window opens)."""
import ctypes as C, json, os
from pathlib import Path
from .export import rgba, soft_edges

class Ref(C.Structure): _fields_ = [("ptr", C.c_void_p)]
class P3(C.Structure): _fields_ = [("x", C.c_double), ("y", C.c_double), ("z", C.c_double)]
class Color(C.Structure): _fields_ = [(k, C.c_ubyte) for k in "rgba"]
class Tr(C.Structure): _fields_ = [("v", C.c_double*16)]
class BB(C.Structure): _fields_ = [("lo", P3), ("hi", P3)]
class MatIn(C.Structure): _fields_ = [("n", C.c_size_t), ("uv", C.c_double*8), ("vi", C.c_size_t*4), ("material", Ref)]
R, PR, SZ, S, D, BL, I = Ref, C.POINTER(Ref), C.c_size_t, C.c_char_p, C.c_double, C.c_bool, C.c_int
SIG = {"SUModelCreate": [PR], "SUModelRelease": [PR], "SUModelGetEntities": [R, PR], "SUModelSaveToFileWithVersion": [R, S, I], "SUModelCreateFromFile": [PR, S],
       "SUModelAddMaterials": [R, SZ, PR], "SUMaterialCreate": [PR], "SUMaterialSetName": [R, S], "SUMaterialSetColor": [R, C.POINTER(Color)], "SUMaterialSetOpacity": [R, D], "SUMaterialSetUseOpacity": [R, BL],
       "SUComponentDefinitionCreate": [PR], "SUComponentDefinitionSetName": [R, S], "SUComponentDefinitionSetDescription": [R, S], "SUComponentDefinitionGetEntities": [R, PR], "SUModelAddComponentDefinitions": [R, SZ, PR],
       "SUComponentDefinitionCreateInstance": [R, PR], "SUComponentInstanceSetTransform": [R, C.POINTER(Tr)], "SUComponentInstanceSetName": [R, S], "SUEntitiesAddInstance": [R, R, PR],
       "SUGroupCreate": [PR], "SUGroupSetName": [R, S], "SUGroupGetEntities": [R, PR], "SUEntitiesAddGroup": [R, R],
       "SUGeometryInputCreate": [PR], "SUGeometryInputRelease": [PR], "SUGeometryInputSetVertices": [R, SZ, C.POINTER(P3)], "SULoopInputCreate": [PR], "SULoopInputAddVertexIndex": [R, SZ],
       "SULoopInputEdgeSetSoft": [R, SZ, BL], "SULoopInputEdgeSetSmooth": [R, SZ, BL], "SUGeometryInputAddFace": [R, PR, C.POINTER(SZ)], "SUGeometryInputFaceAddInnerLoop": [R, SZ, PR],
       "SUGeometryInputFaceSetFrontMaterial": [R, SZ, C.POINTER(MatIn)], "SUGeometryInputFaceSetBackMaterial": [R, SZ, C.POINTER(MatIn)], "SUEntitiesFill": [R, R, BL],
       "SUEntitiesGetBoundingBox": [R, C.POINTER(BB)], "SUModelGetNumComponentDefinitions": [R, C.POINTER(SZ)], "SUEntityGetAttributeDictionary": [R, S, PR], "SUAttributeDictionarySetValue": [R, S, R],
       "SUTypedValueCreate": [PR], "SUTypedValueRelease": [PR], "SUTypedValueSetString": [R, S], "SUTypedValueSetInt32": [R, C.c_int32], "SUModelGetOptionsManager": [R, PR], "SUOptionsManagerGetOptionsProviderByName": [R, S, PR], "SUOptionsProviderSetValue": [R, S, R]}
_api = None

def api():
    global _api
    if _api: return _api
    d = os.environ.get("EXKIT_SKETCHUP_DLL")
    f = [Path(d)] if d else sorted(Path("C:/Program Files/SketchUp").glob("SketchUp */**/SketchUpAPI.dll"))
    if not f: raise RuntimeError("SKP needs SketchUp on Windows. Export rb instead and load it inside SketchUp.")
    os.add_dll_directory(str(f[-1].parent)); _api = C.CDLL(str(f[-1])); _api.SUInitialize()
    for k, a in SIG.items(): getattr(_api, k).argtypes = a; getattr(_api, k).restype = C.c_int
    _api.SUComponentDefinitionToEntity.argtypes = [R]; _api.SUComponentDefinitionToEntity.restype = R
    return _api

def ok(name, *a):
    e = getattr(api(), name)(*a)
    if e: raise RuntimeError(f"{name} failed with SketchUp error {e}")
def new(name, *a): r = Ref(); ok(name, *a, C.byref(r)); return r
def shift(x, y, z): return Tr((C.c_double*16)(1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x/25.4, y/25.4, z/25.4, 1))

def write_skp(m, path, version=11):      # 11 = SketchUp 2018 file, readable by every later version
    model = new("SUModelCreate"); mats = {}
    try:
        for k in sorted({p.mat for p in m.parts}):
            r, g, b, a = rgba(k)[:4]; t = new("SUMaterialCreate"); ok("SUMaterialSetName", t, ("ex_"+k.replace("#", "")).encode()); ok("SUMaterialSetColor", t, C.byref(Color(int(r), int(g), int(b), int(a*255))))
            if a < 1: ok("SUMaterialSetUseOpacity", t, True); ok("SUMaterialSetOpacity", t, a)
            ok("SUModelAddMaterials", model, 1, C.byref(t)); mats[k] = t
        def define(name):
            d = new("SUComponentDefinitionCreate"); ok("SUModelAddComponentDefinitions", model, 1, C.byref(d)); ok("SUComponentDefinitionSetName", d, name.encode()); return d
        top = define(m.id); tops = new("SUComponentDefinitionGetEntities", top); groups = {}; defs = {}
        for p in m.parts:
            path_, _, leaf = p.name.rpartition("/"); g = path_.split("/")[0] if path_ else ""
            if g and g not in groups:
                q = new("SUGroupCreate"); ok("SUEntitiesAddGroup", tops, q); ok("SUGroupSetName", q, g.encode()); groups[g] = new("SUGroupGetEntities", q)
            o = tuple(min(v[i] for v in p.verts) for i in range(3)); loc = [tuple(round(v[i]-o[i], 3) for i in range(3)) for v in p.verts]
            key = (p.mat, tuple(loc), json.dumps(p.faces))
            if key not in defs: defs[key] = define(f"{m.id}/{p.name}"); _fill(new("SUComponentDefinitionGetEntities", defs[key]), p, loc, mats[p.mat])
            inst = new("SUComponentDefinitionCreateInstance", defs[key]); ok("SUComponentInstanceSetName", inst, leaf.encode()); ok("SUEntitiesAddInstance", groups.get(g, tops), inst, None); ok("SUComponentInstanceSetTransform", inst, C.byref(shift(*o)))
        dic = new("SUEntityGetAttributeDictionary", api().SUComponentDefinitionToEntity(top), b"exkit")
        for k, v in (("id", m.id), ("params", json.dumps(m.params, ensure_ascii=False))):
            t = new("SUTypedValueCreate"); ok("SUTypedValueSetString", t, v.encode()); ok("SUAttributeDictionarySetValue", dic, k.encode(), t); ok("SUTypedValueRelease", C.byref(t))
        inst = new("SUComponentDefinitionCreateInstance", top); ok("SUEntitiesAddInstance", new("SUModelGetEntities", model), inst, None)
        om = new("SUModelGetOptionsManager", model); up = new("SUOptionsManagerGetOptionsProviderByName", om, b"UnitsOptions"); t = new("SUTypedValueCreate")
        for k, v in ((b"LengthFormat", 0), (b"LengthUnit", 2)): ok("SUTypedValueSetInt32", t, v); ok("SUOptionsProviderSetValue", up, k, t)
        ok("SUTypedValueRelease", C.byref(t)); path = Path(path).resolve(); ok("SUModelSaveToFileWithVersion", model, str(path).encode(), version)
    finally: ok("SUModelRelease", C.byref(model))

def _fill(ents, p, loc, mat):
    g = new("SUGeometryInputCreate"); soft = soft_edges(p)
    ok("SUGeometryInputSetVertices", g, len(loc), (P3*len(loc))(*[P3(*(c/25.4 for c in v)) for v in loc])); mi = MatIn(); mi.material = mat
    def loop(l):
        q = new("SULoopInputCreate")
        for i in l: ok("SULoopInputAddVertexIndex", q, i)
        for k, (a, b) in enumerate(zip(l, l[1:]+l[:1])):
            if (min(a, b), max(a, b)) in soft: ok("SULoopInputEdgeSetSoft", q, k, True); ok("SULoopInputEdgeSetSmooth", q, k, True)
        return q
    for f in p.faces:
        n = SZ(); q = loop(f[0]); ok("SUGeometryInputAddFace", g, C.byref(q), C.byref(n))
        for h in f[1:]: q = loop(h); ok("SUGeometryInputFaceAddInnerLoop", g, n.value, C.byref(q))
        ok("SUGeometryInputFaceSetFrontMaterial", g, n.value, C.byref(mi)); ok("SUGeometryInputFaceSetBackMaterial", g, n.value, C.byref(mi))
    ok("SUEntitiesFill", ents, g, True); ok("SUGeometryInputRelease", C.byref(g))

def inspect(path):
    """Reopen a file and report its bounding box in mm and its definition count."""
    m = Ref(); ok("SUModelCreateFromFile", C.byref(m), str(Path(path).resolve()).encode())
    try:
        b = BB(); ok("SUEntitiesGetBoundingBox", new("SUModelGetEntities", m), C.byref(b)); n = SZ(); ok("SUModelGetNumComponentDefinitions", m, C.byref(n))
        return [round((getattr(b.hi, k)-getattr(b.lo, k))*25.4, 1) for k in "xyz"], n.value
    finally: ok("SUModelRelease", C.byref(m))
