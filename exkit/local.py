"""Index of your own model files. It stays in ~/.exkit/local.json on this computer.

Understands plain folders and Eagle libraries (names, tags and thumbnails are read, nothing is changed).
"""
import json, os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

EXT = {".skp", ".dwg", ".dxf", ".ies", ".3dm", ".fbx", ".obj", ".glb", ".blend", ".max", ".rfa"}
INDEX = Path(os.environ.get("EXKIT_LOCAL_INDEX") or Path.home()/".exkit"/"local.json")


def _eagle(d):
    """One '<id>.info' folder of an Eagle library."""
    try: a = json.loads((d/"metadata.json").read_text(encoding="utf-8"))
    except (OSError, ValueError): return None
    f = d/f"{a.get('name')}.{a.get('ext')}"
    if a.get("isDeleted") or f.suffix.lower() not in EXT: return None
    t = d/f"{a.get('name')}_thumbnail.png"
    return dict(name=a["name"], tags=a.get("tags", []), path=f.as_posix(), size=a.get("size", 0), folders=a.get("folders", []), thumb=t.as_posix() if not a.get("noThumbnail") else "")


def scan(folder):
    r = Path(folder)
    if not r.is_dir(): raise ValueError(f"folder not found: {folder}")
    if (r/"images").is_dir() and (r/"metadata.json").exists():
        names = {}
        def walk(fs, up):
            for f in fs: names[f["id"]] = up+[f["name"]]; walk(f.get("children", []), names[f["id"]])
        walk(json.loads((r/"metadata.json").read_text(encoding="utf-8")).get("folders", []), [])
        with ThreadPoolExecutor(32) as ex: out = [x for x in ex.map(_eagle, (r/"images").glob("*.info")) if x]
        for x in out: x["folders"] = sorted({n for i in x["folders"] for n in names.get(i, [])})
        return out
    out = []
    for d, _, fs in os.walk(r):
        for f in fs:
            p = Path(d)/f
            if p.suffix.lower() in EXT: out.append(dict(name=p.stem, tags=[], path=p.as_posix(), size=p.stat().st_size, folders=list(p.parent.relative_to(r).parts), thumb=""))
    return out


def load():
    if not INDEX.exists(): raise ValueError("no local index yet. Run: python -m exkit local scan FOLDER")
    return json.loads(INDEX.read_text(encoding="utf-8"))


def search(words, ext=None, limit=20):
    res = []
    for x in load()["items"]:
        if ext and not x["path"].lower().endswith("."+ext.lower().lstrip(".")): continue
        name = x["name"].lower(); tags = " ".join(x["tags"]).lower(); rest = " ".join(x["folders"]).lower(); s = hit = 0
        for w in map(str.lower, words):
            v = 5*(w in name)+3*(w in tags)+(w in rest)
            if not v and not w.isascii() and len(w) > 2: v = sum((w[i:i+2] in name)+.5*(w[i:i+2] in tags) for i in range(len(w)-1))
            s += v; hit += v > 0
        if s: res.append((-s*hit, len(x["name"]), x["path"], x))
    return [r[3] for r in sorted(res, key=lambda r: r[:3])[:limit]]


def run(action, words, ext, limit):
    if action == "scan":
        if not words: raise ValueError("name at least one folder to scan")
        old = json.loads(INDEX.read_text(encoding="utf-8")) if INDEX.exists() else {"roots": [], "items": []}
        roots = [Path(w).resolve().as_posix() for w in words]; items = [x for x in old["items"] if not any(x["path"].startswith(r+"/") for r in roots)]
        for r in roots: new = scan(r); print(len(new), "files in", r); items += new
        INDEX.parent.mkdir(parents=True, exist_ok=True); INDEX.write_bytes(json.dumps({"roots": sorted({*old["roots"], *roots}), "items": items}, ensure_ascii=False).encode("utf-8")); print(len(items), "files in the index:", INDEX); return 0
    if action == "show":
        d = load(); n = {}
        for x in d["items"]: e = Path(x["path"]).suffix.lower(); n[e] = n.get(e, 0)+1
        print(json.dumps({"index": str(INDEX), "roots": d["roots"], "files": n}, ensure_ascii=False, indent=2)); return 0
    r = search(words, ext, limit); print(json.dumps(r, ensure_ascii=False, indent=1) if r else "no match"); return 0 if r else 1
