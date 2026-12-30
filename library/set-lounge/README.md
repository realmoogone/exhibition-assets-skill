![lounge set](../../drawings/set-lounge.svg)

# lounge set · 会客沙发组合

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) |
| vip | [skp](vip.skp) | [dwg](vip.dwg) | [dxf](vip.dxf) | [glb](vip.glb) |

```
python -m exkit build set-lounge seats=3 armchairs=2 gap=400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `seats` | 3 | 1–6 | sofa seats · 沙发座数 |
| `armchairs` | 2 | 0–3 | armchairs · 单椅数 |
| `gap` | 400 | 300–900 | gap to the table · 茶几间距 |
| `rug` | true | true · false | rug · 地毯 |
| `plant` | false | true · false | plant · 盆栽 |
| `fabric` | fabric | #rrggbb or a name | upholstery · 布料 |

Fixed: Built from sofa-modular, armchair-lounge and coffee-table; each stays a separate group.
