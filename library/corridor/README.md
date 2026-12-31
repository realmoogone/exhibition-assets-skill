![covered walkway](../../drawings/corridor.svg)

# covered walkway · 连廊

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) | 10474 × 2762 × 4098 | 8,192 | 338 KB |
| wall-side | [skp](wall-side.skp) | [dwg](wall-side.dwg) | [dxf](wall-side.dxf) | [glb](wall-side.glb) | 10474 × 2762 × 4098 | 8,010 | 341 KB |
| short | [skp](short.skp) | [dwg](short.dwg) | [dxf](short.dxf) | [glb](short.glb) | 5674 × 2762 × 4098 | 4,492 | 332 KB |
| red | [skp](red.skp) | [dwg](red.dwg) | [dxf](red.dxf) | [glb](red.glb) | 11674 × 2762 × 4098 | 8,896 | 274 KB |

```
python -m exkit build corridor bays=4 bay=2400 depth=1800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `bays` | 4 | 1–10 | bays · 间数 |
| `bay` | 2400 | 1500–3600 | bay width · 每间宽 |
| `depth` | 1800 | 1200–4000 | depth · 廊宽 |
| `height` | 2700 | 2200–4500 | eaves height · 檐口高 |
| `bench` | true | true · false | bench rail · 坐凳栏杆 |
| `back` | false | true · false | back wall · 后墙 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Bays repeat; roof runs the full length.
