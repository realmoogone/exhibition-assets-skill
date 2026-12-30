![bar stool](../../drawings/bar-stool.svg)

# bar stool · 吧椅

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| low-back | [skp](low-back.skp) | [dwg](low-back.dwg) | [dxf](low-back.dxf) | [glb](low-back.glb) |
| backless | [skp](backless.skp) | [dwg](backless.dwg) | [dxf](backless.dxf) | [glb](backless.glb) |
| pedestal | [skp](pedestal.skp) | [dwg](pedestal.dwg) | [dxf](pedestal.dxf) | [glb](pedestal.glb) |
| counter | [skp](counter.skp) | [dwg](counter.dwg) | [dxf](counter.dxf) | [glb](counter.glb) |

```
python -m exkit build bar-stool seat_height=750 width=420 back=220 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `seat_height` | 750 | 600–850 | seat height · 座高 |
| `width` | 420 | 320–560 | width · 宽 |
| `back` | 220 | 0–450 | back height, 0 for none · 靠背高，0 为无 |
| `base` | frame | frame · pedestal | base · 底座 |
| `material` | metal_black | #rrggbb or a name | frame material · 框架材质 |
| `fabric` | leather | #rrggbb or a name | seat material · 座面 |

Fixed: Foot rest 420 mm below the seat.
