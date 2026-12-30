"""Write library/<id>/<preset>.{skp,dwg,dxf,glb} for every preset and verify what was written.

Run on Windows with SketchUp and AutoCAD: python tools/prebuild.py [id ...]
"""
import json, sys, time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R))
from exkit import core, dwg
from exkit.drawing import dxf
from exkit.export import write

def one(a):
    cid, name = a; P = core.load(cid).META["presets"][name]; m = core.make(cid, **P); d = R/"library"/cid; bad = []
    from exkit.skp import inspect
    for f in ("glb", "dxf", "skp"): write(m, f, d/f"{name}.{f}")
    size, _ = inspect(d/f"{name}.skp")          # reopen with SketchUp's own library
    if any(abs(x-y) > 1 for x, y in zip(size, m.info["size_mm"])): bad.append(f"{cid}/{name}: skp {size} model {m.info['size_mm']}")
    return bad

if __name__ == "__main__":
    ids = sys.argv[1:] or [m.META["id"] for m in core.load_all()]; J = [(i, p) for i in ids for p in core.load(i).META["presets"]]; t = time.time()
    with ProcessPoolExecutor(8) as ex: bad = sum(ex.map(one, J, chunksize=2), [])
    print(len(J), "presets, skp size mismatches:", bad or 0, f"{time.time()-t:.0f}s", flush=True)
    jobs = [((R/"library"/c/f"{p}.dxf").read_text(encoding="utf-8"), R/"library"/c/f"{p}.dwg") for c, p in J]; k = 6
    with ThreadPoolExecutor(k) as ex: list(ex.map(lambda i: dwg.write_dwg(jobs[i::k], 600) if jobs[i::k] else 0, range(k)))
    F = [f for f in (R/"library").rglob("*") if f.is_file()]; s = {}
    for f in F: s[f.suffix] = s.get(f.suffix, 0)+f.stat().st_size
    print(len(F), "files", {a: f"{b/1e6:.1f} MB" for a, b in s.items()}, f"{time.time()-t:.0f}s", "largest:", max(F, key=lambda f: f.stat().st_size))
