![chime bell rack](../../drawings/bell-rack.svg)

# chime bell rack · 编钟架

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| two-tier | [skp](two-tier.skp) | [dwg](two-tier.dwg) | [dxf](two-tier.dxf) | [glb](two-tier.glb) |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| grand | [skp](grand.skp) | [dwg](grand.dwg) | [dxf](grand.dxf) | [glb](grand.glb) |

```
python -m exkit build bell-rack tiers=2 bells=7 length=3200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `tiers` | 2 | 1–4 | tiers · 层数 |
| `bells` | 7 | 2–20 | bells per tier · 每层钟数 |
| `length` | 3200 | 800–10000 | length · 长 |
| `tier_height` | 800 | 350–1500 | tier height · 层高 |
| `bell` | 420 | 100–1000 | largest bell height · 最大钟高 |
| `taper` | 50 | 30–100 | smallest bell percent · 最小钟百分比 |
| `material` | wood_dark | #rrggbb or a name | rack · 架 |
| `bronze` | brass | #rrggbb or a name | bells · 钟 |

Fixed: Bells shrink evenly along each tier. A generic prop, not a copy of an excavated set.
