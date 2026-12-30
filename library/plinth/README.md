![display plinth](../../drawings/plinth.svg)

# display plinth · 展台

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) |
| island | [skp](island.skp) | [dwg](island.dwg) | [dxf](island.dxf) | [glb](island.glb) |
| with-cover | [skp](with-cover.skp) | [dwg](with-cover.dwg) | [dxf](with-cover.dxf) | [glb](with-cover.glb) |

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
