"""Component registry, parameter types and validation."""
import importlib.util, json
from pathlib import Path
from types import SimpleNamespace
from .geom import MATERIALS, Model

ROOT = Path(__file__).resolve().parent.parent
_cache = {}

# parameter helpers used in component files ------------------------------------
def L(default, lo, hi, zh, en): return dict(type="length", unit="mm", default=default, min=lo, max=hi, zh=zh, en=en)
def N(default, lo, hi, zh, en): return dict(type="integer", default=default, min=lo, max=hi, zh=zh, en=en)
def E(default, options, zh, en): return dict(type="choice", default=default, options=list(options), zh=zh, en=en)
def B(default, zh, en): return dict(type="boolean", default=default, zh=zh, en=en)
def M(default, zh="材质", en="material"): return dict(type="material", default=default, zh=zh, en=en)

def load(cid):
    if cid in _cache: return _cache[cid]
    f = ROOT/"components"/f"{cid}.py"
    if not cid.replace("-", "").isalnum() or not f.exists(): raise KeyError(f"unknown component '{cid}'. Try: python -m exkit search <word>")
    spec = importlib.util.spec_from_file_location("exkit_component_"+cid.replace("-", "_"), f)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    mod.META["id"] = cid; _cache[cid] = mod
    return mod

def load_all(): return [load(f.stem) for f in sorted((ROOT/"components").glob("*.py"))]

def resolve(meta, given):
    """Defaults plus given values. Out-of-range input is an error, never clamped."""
    out = {k: s["default"] for k, s in meta["params"].items()}
    for k, v in given.items():
        if k not in meta["params"]: raise ValueError(f"{meta['id']} has no parameter '{k}'. It has: {', '.join(meta['params'])}")
        s = meta["params"][k]; t = s["type"]
        if t in ("length", "integer"):
            if isinstance(v, bool): raise ValueError(f"{k} must be a number")
            try: v = float(v)
            except (TypeError, ValueError): raise ValueError(f"{k} must be a number, got {v!r}") from None
            if t == "integer":
                if v != int(v): raise ValueError(f"{k} must be a whole number")
                v = int(v)
            if not s["min"] <= v <= s["max"]: raise ValueError(f"{k}={v:g} is outside {s['min']}..{s['max']}")
        elif t == "choice":
            if v not in s["options"]: raise ValueError(f"{k} must be one of: {', '.join(s['options'])}")
        elif t == "boolean":
            if isinstance(v, str): v = {"true": True, "1": True, "yes": True, "false": False, "0": False, "no": False}.get(v.lower(), v)
            if not isinstance(v, bool): raise ValueError(f"{k} must be true or false")
        elif t == "material":
            v = str(v)
            if v.startswith("#"):
                if len(v) != 7 or any(c not in "0123456789abcdefABCDEF" for c in v[1:]): raise ValueError(f"{k} must look like #a1b2c3")
            elif v not in MATERIALS: raise ValueError(f"{k} must be #rrggbb or one of: {', '.join(MATERIALS)}")
        out[k] = v
    return out

def make(cid, _depth=0, **given):
    """Build a component. Returns a Model with .params and .info filled in."""
    if _depth > 4: raise RecursionError("components nested too deeply")
    mod = load(cid); p = resolve(mod.META, given); m = Model()
    m.sub = lambda c, **k: make(c, _depth+1, **k)
    mod.build(m, SimpleNamespace(**p))
    m.id, m.params = cid, p
    lo, hi = m.bbox()
    m.info = {"size_mm": [round(hi[i]-lo[i], 1) for i in range(3)], "min": [round(c, 1) for c in lo], "max": [round(c, 1) for c in hi], "parts": len(m.parts), "faces": sum(len(p.faces) for p in m.parts), **m.info}
    return m

def manifest(mod):
    a = mod.META
    return {k: a[k] for k in ("id", "zh", "en", "category", "tags", "mount", "locked", "params", "presets")}

def search(words, items=None):
    """Rank components by how many query words they match, Chinese or English."""
    res = []
    for mod in items or load_all():
        a = mod.META; name = f"{a['id']} {a['zh']} {a['en']}".lower(); tags = " ".join(a["tags"]).lower(); rest = (a["category"]+" "+" ".join(a["presets"])).lower()
        s = hit = 0; whole = set((name+" "+tags).replace("-", " ").split())
        for w in words:
            w = w.lower(); hit += w in name+tags+rest
            s += 4*(w in whole)+ 5*(w in name)+3*(w in tags)+(w in rest)
            if not w.isascii() and len(w) > 2:      # Chinese queries: also compare two-character pieces
                s += sum(2*(w[i:i+2] in name)+.5*(w[i:i+2] in tags) for i in range(len(w)-1))
        if s: res.append((s*(1+hit), a["id"]))
    return [c for s, c in sorted(res, key=lambda r: (-r[0], r[1]))]
