![free-standing showcase](../../drawings/showcase-tall.svg)

# free-standing showcase · 独立立柜

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| column | [skp](column.skp) | [dwg](column.dwg) | [dxf](column.dxf) | [glb](column.glb) |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) |
| shelved | [skp](shelved.skp) | [dwg](shelved.dwg) | [dxf](shelved.dxf) | [glb](shelved.glb) |
| garment | [skp](garment.skp) | [dwg](garment.dwg) | [dxf](garment.dxf) | [glb](garment.glb) |

```
python -m exkit build showcase-tall width=800 depth=800 height=2200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 800 | 400–3000 | width · 宽 |
| `depth` | 800 | 400–2000 | depth · 深 |
| `height` | 2200 | 1400–3500 | overall height · 总高 |
| `base` | 700 | 100–1200 | base height · 底座高 |
| `head` | 200 | 60–500 | light head height · 灯箱高 |
| `shelves` | 0 | 0–5 | glass shelves · 玻璃层板数 |
| `material` | metal_black | #rrggbb or a name | body · 柜体 |
| `lining` | fabric_warm | #rrggbb or a name | lining · 展台布 |

Fixed: Glass on four sides, light box in the head.
