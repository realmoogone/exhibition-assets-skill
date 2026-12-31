"""python -m exkit list | search WORD.. | show ID | build ID key=value .. -f skp,dxf -o DIR | ies .. | local .. | index"""
import argparse, json, sys
from pathlib import Path
from . import core
from .export import write

def pairs(v):
    d = {}
    for s in v:
        k, e, x = s.partition("=")
        if not e: raise ValueError(f"write parameters as key=value, got '{s}'")
        d[k] = x
    return d

def main():
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(prog="exkit", description="Parametric exhibition-design components"); q = a.add_subparsers(dest="cmd", required=True)
    s = q.add_parser("list"); s.add_argument("--category")
    s = q.add_parser("search"); s.add_argument("words", nargs="+")
    s = q.add_parser("show"); s.add_argument("id")
    s = q.add_parser("build"); s.add_argument("id"); s.add_argument("params", nargs="*", help="key=value"); s.add_argument("-p", "--preset"); s.add_argument("--params-json"); s.add_argument("-f", "--formats", default="glb", help="skp,dwg,dxf,glb,obj,rb,json"); s.add_argument("-o", "--out", default="out"); s.add_argument("-n", "--name")
    s = q.add_parser("ies"); s.add_argument("--kind", choices=["spot", "wallwash"], default="spot"); s.add_argument("--lumens", type=float, default=1000); s.add_argument("--beam", type=float, default=24); s.add_argument("--field", type=float); s.add_argument("--peak", type=float, default=35); s.add_argument("--watts", type=float, default=12); s.add_argument("-o", "--out", required=True)
    s = q.add_parser("local", help="index and search model files on this computer; nothing is uploaded"); s.add_argument("action", choices=["scan", "search", "show"]); s.add_argument("words", nargs="*", help="scan: folders. search: words"); s.add_argument("--ext"); s.add_argument("-n", "--limit", type=int, default=20)
    q.add_parser("index", help="rewrite catalog.json and CATALOG.md")
    n = a.parse_args()
    if n.cmd in ("list", "search"):
        ids = core.search(n.words) if n.cmd == "search" else [m.META["id"] for m in core.load_all() if n.category in (None, m.META["category"])]
        for i in ids: t = core.load(i).META; print(f"{i:24}{t['category']:12}{t['zh']} / {t['en']}  [{', '.join(t['params'])}]")
        if not ids: print("no match"); return 1
    elif n.cmd == "show": print(json.dumps(core.manifest(core.load(n.id)), ensure_ascii=False, indent=2))
    elif n.cmd == "build":
        g = {}
        if n.preset:
            P = core.load(n.id).META["presets"]
            if n.preset not in P: raise ValueError(f"no preset '{n.preset}'. It has: {', '.join(P)}")
            g.update(P[n.preset])
        if n.params_json: g.update(json.loads(n.params_json))
        g.update(pairs(n.params)); m = core.make(n.id, **g); fs = []
        for f in n.formats.split(","):
            if f not in ("skp", "dwg", "dxf", "glb", "obj", "rb", "json"): raise ValueError(f"unknown format '{f}'")
            fs.append(str(write(m, f, Path(n.out)/f"{n.name or n.id}.{f}")))
        print(json.dumps({"id": n.id, "params": m.params, "info": m.info, "files": fs}, ensure_ascii=False, indent=2))
    elif n.cmd == "local":
        from . import local
        return local.run(n.action, n.words, n.ext, n.limit)
    elif n.cmd == "ies":
        from . import ies
        t = ies.symmetric(n.lumens, n.beam, n.field, n.watts) if n.kind == "spot" else ies.wallwash(n.lumens, n.peak, watts=n.watts)
        Path(n.out).parent.mkdir(parents=True, exist_ok=True); Path(n.out).write_bytes(t.replace("\n", "\r\n").encode("ascii")); print(n.out)
    else:
        from .index import write_index
        write_index()

if __name__ == "__main__":
    try: sys.exit(main())
    except (KeyError, ValueError, RuntimeError) as e: print("error:", e.args[0] if e.args else e, file=sys.stderr); sys.exit(2)
