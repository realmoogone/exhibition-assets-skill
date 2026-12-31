![lounge set](../../drawings/set-lounge.svg)

# lounge set · 会客沙发组合

ready to place as a group · 整组摆放

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) | 2870 × 3300 × 834 | 3,678 | 482 KB |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) | 2220 × 3300 × 834 | 2,490 | 464 KB |
| vip | [skp](vip.skp) | [dwg](vip.dwg) | [dxf](vip.dxf) | [glb](vip.glb) | 4050 × 3300 × 1309 | 5,502 | 569 KB |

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
