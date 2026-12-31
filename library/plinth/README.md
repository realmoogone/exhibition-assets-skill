![display plinth](../../drawings/plinth.svg)

# display plinth · 展台

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) | 500 × 500 × 900 | 52 | 9 KB |
| island | [skp](island.skp) | [dwg](island.dwg) | [dxf](island.dxf) | [glb](island.glb) | 2400 × 1200 × 450 | 52 | 9 KB |
| with-cover | [skp](with-cover.skp) | [dwg](with-cover.dwg) | [dxf](with-cover.dxf) | [glb](with-cover.glb) | 500 × 500 × 1450 | 82 | 12 KB |

```
python -m exkit build plinth width=500 depth=500 height=900 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 500 | 150–4000 | width · 宽 |
| `depth` | 500 | 150–4000 | depth · 深 |
| `height` | 900 | 50–2400 | height · 高 |
| `toe` | 50 | 0–200 | toe-kick height, 0 for none · 踢脚高，0 为无 |
| `toe_recess` | 30 | 5–100 | toe-kick recess · 踢脚内退 |
| `cover` | 0 | 0–1500 | glass cover height, 0 for none · 玻璃罩高，0 为无 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Square edges, recessed toe-kick, flat top.
