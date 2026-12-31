"""Writes catalog.json and library/<id>/README.md from the component files."""
import json
from .core import ROOT, load_all, manifest

SPACES = {      # where designers usually put each kind of component
    "display": "exhibition hall · museum shop · 展厅 · 文创店", "media": "exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室", "signage": "lobby · corridor · outdoor · 序厅 · 走廊 · 室外", "barrier": "exhibition hall · entrance · 展厅 · 入口",
    "lighting": "exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅", "ceiling": "exhibition hall · office · shop · 展厅 · 办公 · 商店", "partition": "exhibition hall · tea room · office · 展厅 · 茶室 · 办公", "opening": "shop · home · scene set · 商店 · 住宅 · 场景复原",
    "heritage": "scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅", "seating": "lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅", "table": "lounge · restaurant · office · 休息区 · 餐厅 · 办公", "storage": "museum shop · office · home · 文创店 · 办公 · 住宅",
    "soft": "lounge · hotel · home · 休息区 · 酒店 · 住宅", "structure": "lobby · multi-storey hall · 大堂 · 多层展厅", "outdoor": "courtyard · square · park · 庭院 · 广场 · 公园", "plant": "lobby · courtyard · lounge · 大堂 · 庭院 · 休息区",
    "instrument": "music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台", "lab": "science museum · classroom · 科技馆 · 教室", "vehicle": "industry museum · square · 工业博物馆 · 广场", "props": "scene set · shop window · 场景复原 · 橱窗", "set": "ready to place as a group · 整组摆放"}

def rng(s):
    t = s["type"]
    return f"{s['min']}–{s['max']}" if "min" in s else " · ".join(s["options"]) if t == "choice" else "true · false" if t == "boolean" else "#rrggbb or a name"

def pages():
    C = [manifest(m) for m in load_all()]; out = {}; f = ROOT/"library/weights.json"; W = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}      # written by tools/prebuild.py
    for a in C: a["spaces"] = SPACES[a["category"]].split(" · ")
    out["catalog.json"] = json.dumps({"format": "exkit-catalog/1", "unit": "mm", "axes": "Z up, front faces -Y, origin at the centre of the footprint; wall items have their back at y=0, ceiling items hang below z=0", "raw": "https://raw.githubusercontent.com/realmoogone/exhibition-assets-skill/main/", "files": "library/{id}/{preset}.{skp|dwg|dxf|glb}", "drawing": "drawings/{id}.svg", "components": C}, ensure_ascii=False, indent=1)+"\n"
    for a in C:
        o = [f"![{a['en']}](../../drawings/{a['id']}.svg)", "", f"# {a['en']} · {a['zh']}", "", " · ".join(a["spaces"]), ""]+([f"![every version, rendered](preview.jpg)", ""] if (ROOT/f"library/{a['id']}/preview.jpg").exists() else [])+["| | SKP | DWG | DXF | GLB | mm | faces | SKP size |", "|---|---|---|---|---|---|---|---|"]
        o += [f"| {p} | "+" | ".join(f"[skp]({p}.skp) [dwg]({p}.dwg) [dxf]({p}.dxf) [glb]({p}.glb)".split())+(lambda w: f" | {w[0]} | {w[1]:,} | {w[2]} KB |" if w else " | | | |")(W.get(f"{a['id']}/{p}")) for p in a["presets"]]
        o += ["", "```", f"python -m exkit build {a['id']} "+" ".join(f"{k}={v['default']}".replace("True", "true").replace("False", "false") for k, v in list(a["params"].items())[:3])+" -f skp,dwg,glb", "```", "", "| parameter | default | range | |", "|---|---|---|---|"]
        o += [f"| `{k}` | {str(v['default']).lower() if v['type'] == 'boolean' else v['default']} | {rng(v)} | {v['en']} · {v['zh']} |" for k, v in a["params"].items()]
        o += ["", f"Fixed: {a['locked']}", ""]; out[f"library/{a['id']}/README.md"] = "\n".join(o)
    return out

def write_index():
    P = pages()
    for f, t in P.items(): (ROOT/f).parent.mkdir(parents=True, exist_ok=True); (ROOT/f).write_bytes(t.encode("utf-8"))
    print(len(P)-1, "components indexed")
