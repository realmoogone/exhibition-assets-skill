![glass shopfront](../../drawings/shopfront.svg)

# glass shopfront · 玻璃门面

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| shop | [skp](shop.skp) | [dwg](shop.dwg) | [dxf](shop.dxf) | [glb](shop.glb) |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) |
| slim | [skp](slim.skp) | [dwg](slim.dwg) | [dxf](slim.dxf) | [glb](slim.glb) |

```
python -m exkit build shopfront width=4800 height=3000 door_width=1600 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 4800 | 1800–20000 | overall width · 总宽 |
| `height` | 3000 | 2200–6000 | overall height · 总高 |
| `door_width` | 1600 | 900–2400 | door width · 门宽 |
| `door_height` | 2300 | 2000–3000 | door height · 门高 |
| `bay` | 1400 | 600–2400 | maximum pane width · 玻璃分格上限 |
| `mullion` | 50 | 20–150 | mullion width · 框料宽 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Door sits in the middle bay.
