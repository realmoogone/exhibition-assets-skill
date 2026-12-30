"""Writes catalog.json and library/<id>/README.md from the component files."""
import json
from .core import ROOT, load_all, manifest

def rng(s):
    t = s["type"]
    return f"{s['min']}–{s['max']}" if "min" in s else " · ".join(s["options"]) if t == "choice" else "true · false" if t == "boolean" else "#rrggbb or a name"

def pages():
    C = [manifest(m) for m in load_all()]; out = {}
    out["catalog.json"] = json.dumps({"format": "exkit-catalog/1", "unit": "mm", "axes": "Z up, front faces -Y, origin at the centre of the footprint; wall items have their back at y=0, ceiling items hang below z=0", "raw": "https://raw.githubusercontent.com/realmoogone/exhibition-design-assets/main/", "files": "library/{id}/{preset}.{skp|dwg|dxf|glb}", "drawing": "drawings/{id}.svg", "components": C}, ensure_ascii=False, indent=1)+"\n"
    for a in C:
        o = [f"![{a['en']}](../../drawings/{a['id']}.svg)", "", f"# {a['en']} · {a['zh']}", "", "| | SKP | DWG | DXF | GLB |", "|---|---|---|---|---|"]
        o += [f"| {p} | "+" | ".join(f"[skp]({p}.skp) [dwg]({p}.dwg) [dxf]({p}.dxf) [glb]({p}.glb)".split())+" |" for p in a["presets"]]
        o += ["", "```", f"python -m exkit build {a['id']} "+" ".join(f"{k}={v['default']}".replace("True", "true").replace("False", "false") for k, v in list(a["params"].items())[:3])+" -f skp,dwg,glb", "```", "", "| parameter | default | range | |", "|---|---|---|---|"]
        o += [f"| `{k}` | {str(v['default']).lower() if v['type'] == 'boolean' else v['default']} | {rng(v)} | {v['en']} · {v['zh']} |" for k, v in a["params"].items()]
        o += ["", f"Fixed: {a['locked']}", ""]; out[f"library/{a['id']}/README.md"] = "\n".join(o)
    return out

def write_index():
    P = pages()
    for f, t in P.items(): (ROOT/f).parent.mkdir(parents=True, exist_ok=True); (ROOT/f).write_text(t, encoding="utf-8", newline="\n")
    print(len(P)-1, "components indexed")
