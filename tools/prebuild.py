"""Write library/<id>/<preset>.{skp,dwg,dxf,glb} for every preset and verify what was written.

Run on Windows with SketchUp and AutoCAD: python tools/prebuild.py [id ...] [--no-dwg]
"""
import json, sys, time, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R))
from exkit import core, dwg
from exkit.drawing import dxf
from exkit.export import write
from exkit.surface import dress

def one(a):
    cid, name = a; P = core.load(cid).META["presets"][name]; m = core.make(cid, **P); d = R/"library"/cid; bad = []
    from exkit.skp import inspect
    M, N = dress(m)
    for f in ("glb", "dxf", "skp"): write(m, f, d/f"{name}.{f}")
    size, _ = inspect(d/f"{name}.skp")          # reopen with SketchUp's own library
    if any(abs(x-y) > max(3, y*.005) for x, y in zip(size, m.info["size_mm"])): bad.append(f"{cid}/{name}: skp {size} model {m.info['size_mm']}")
    with zipfile.ZipFile(d/f"{name}.skp") as z: seen = b"".join(z.read(n) for n in z.namelist() if not n.endswith(".jpg")).replace(b"\0", b"").lower()
    if any(w in seen for w in (str(R).lower().encode(), Path.home().name.lower().encode())): bad.append(f"{cid}/{name}: local path inside the skp")
    return bad, f"{cid}/{name}", [" × ".join(f"{round(x)}" for x in m.info["size_mm"]), sum(len(M[k].faces) for _, k, _ in N), (d/f"{name}.skp").stat().st_size//1024]

if __name__ == "__main__":
    ids = [a for a in sys.argv[1:] if a[:2] != "--"] or [m.META["id"] for m in core.load_all()]; J = [(i, p) for i in ids for p in core.load(i).META["presets"]]; t = time.time()
    with ProcessPoolExecutor(8) as ex: R_ = list(ex.map(one, J, chunksize=2))
    bad = sum((r[0] for r in R_), []); f = R/"library/weights.json"; W = json.loads(f.read_text(encoding="utf-8")) if f.exists() and sys.argv[1:] else {}; W.update({k: v for _, k, v in R_}); f.write_text(json.dumps(W, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8", newline="\n")
    for i in ids:      # versions that no longer exist
        for q in (R/"library"/i).iterdir():
            if q.suffix in (".skp", ".dwg", ".dxf", ".glb") and q.stem not in core.load(i).META["presets"]: q.unlink()
    print(len(J), "presets, skp size mismatches:", bad or 0, f"{time.time()-t:.0f}s", flush=True)
    if "--no-dwg" in sys.argv: sys.exit(bool(bad))
    jobs = [((R/"library"/c/f"{p}.dxf").read_text(encoding="utf-8"), R/"library"/c/f"{p}.dwg") for c, p in J]; k = 6
    with ThreadPoolExecutor(k) as ex: list(ex.map(lambda i: dwg.write_dwg(jobs[i::k], 600) if jobs[i::k] else 0, range(k)))
    F = [f for f in (R/"library").rglob("*") if f.is_file()]; s = {}
    for f in F: s[f.suffix] = s.get(f.suffix, 0)+f.stat().st_size
    print(len(F), "files", {a: f"{b/1e6:.1f} MB" for a, b in s.items()}, f"{time.time()-t:.0f}s", "largest:", max(F, key=lambda f: f.stat().st_size))
