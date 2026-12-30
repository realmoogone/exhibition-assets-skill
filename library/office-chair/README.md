![task chair](../../drawings/office-chair.svg)

# task chair · 办公椅

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| task | [skp](task.skp) | [dwg](task.dwg) | [dxf](task.dxf) | [glb](task.glb) |
| meeting | [skp](meeting.skp) | [dwg](meeting.dwg) | [dxf](meeting.dxf) | [glb](meeting.glb) |
| executive | [skp](executive.skp) | [dwg](executive.dwg) | [dxf](executive.dxf) | [glb](executive.glb) |

```
python -m exkit build office-chair width=500 seat_height=470 back=560 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 500 | 440–600 | seat width · 座宽 |
| `seat_height` | 470 | 400–560 | seat height · 座高 |
| `back` | 560 | 300–800 | back height · 靠背高 |
| `arms` | true | true · false | armrests · 扶手 |
| `fabric` | dark | #rrggbb or a name | upholstery · 面料 |
| `frame` | metal_black | #rrggbb or a name | frame · 框架 |

Fixed: Five-star base with castors.
