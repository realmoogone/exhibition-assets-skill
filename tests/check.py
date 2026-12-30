"""Build every component at defaults, presets and parameter extremes, and check the geometry."""
import sys, time, zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from exkit import core
from exkit.drawing import dxf
from exkit.export import glb

def cases(a):
    yield "default", {}
    for k, v in a["presets"].items(): yield "preset "+k, v
    for k, s in a["params"].items():
        for v in {"length": lambda: (s["min"], s["max"]), "integer": lambda: (s["min"], s["max"]), "choice": lambda: s["options"], "boolean": lambda: (True, False), "material": lambda: ("#336699",)}[s["type"]](): yield f"{k}={v}", {k: v}

def closed(p):
    """Every edge of a solid must be used once in each direction."""
    key = [tuple(round(c, 3) for c in v) for v in p.verts]; E = {}
    for t in p.tris():
        q = [key[i] for i in t]
        if len(set(q)) < 3: continue
        for a, b in zip(q, q[1:]+q[:1]): E[a, b] = E.get((a, b), 0)+1
    return all(E.get((b, a), 0) == n for (a, b), n in E.items())

def run(cid):
    mod = core.load(cid); a = mod.META; bad = []; refused = 0; n = 0; t = time.time()
    if set(a) != {"id", "zh", "en", "category", "tags", "mount", "locked", "params", "presets"}: bad.append(("meta", f"keys {sorted(a)}"))
    base = None
    for name, g in cases(a):
        n += 1
        try: m = core.make(cid, **g)
        except ValueError as e:
            if name == "default" or name.startswith("preset"): bad.append((name, f"refused: {e}"))
            else: refused += 1
            continue
        except Exception as e: bad.append((name, f"{type(e).__name__}: {e}")); continue
        lo, hi = m.bbox()
        if not m.parts: bad.append((name, "empty")); continue
        if any(c != c or abs(c) > 1e5 for c in lo+hi): bad.append((name, "bad coordinates"))
        if a["mount"] in ("floor", "surface") and abs(lo[2]) > 1 and "floating" not in m.info: bad.append((name, f"floor item starts at z={lo[2]:.1f}"))
        if a["mount"] == "ceiling" and abs(hi[2]) > 1: bad.append((name, f"ceiling item ends at z={hi[2]:.1f}"))
        if a["mount"] == "wall" and abs(hi[1]) > 1: bad.append((name, f"wall item back at y={hi[1]:.1f}"))
        for p in m.parts:
            v = p.volume()
            if v <= 0: bad.append((name, f"{p.name}: volume {v:.1f}")); break
            if not closed(p): bad.append((name, f"{p.name}: open mesh")); break
        if name == "default" or name.startswith("preset"):
            if name == "default": base = m
            glb(m)
            if name == "default" and "ENTITIES" not in dxf(m, cid): bad.append((name, "dxf"))
        elif "=" in name and base:          # a parameter that changes nothing is a bug
            k = name.split("=")[0]; v = g[k]
            if v != base.params[k]: moved.setdefault(k, set()).add(sig(m) != sig(base)) if (moved := globals().setdefault("_moved", {})) is not None else None
    dead = [k for k, s in globals().pop("_moved", {}).items() if s == {False}]
    for k in dead: bad.append((k, "no effect at default settings"))
    return cid, n, refused, bad, time.time()-t

def sig(m): return zlib.crc32(repr([(p.mat, p.verts) for p in m.parts]).encode())

if __name__ == "__main__":
    a = sys.argv[1:]; part = a.pop(0) if a and "/" in a[0] else "1/1"; k, n = map(int, part.split("/"))    # "2/4" checks the second quarter
    ids = (a or [m.META["id"] for m in core.load_all()])[k-1::n]; t = time.time(); fail = 0; tot = ref = 0
    with ProcessPoolExecutor(8) as ex:
        for cid, n, r, bad, s in ex.map(run, ids):
            tot += n; ref += r; hard = [b for b in bad if "no effect" not in b[1]]; fail += len(hard)
            if bad or s > 20: print(f"{cid} ({s:.1f}s)", *[f"\n   {a}: {b}" for a, b in bad[:8]])
    print(f"{len(ids)} components, {tot} builds, {ref} refused with a message, {fail} failures, {time.time()-t:.0f}s"); sys.exit(bool(fail))
