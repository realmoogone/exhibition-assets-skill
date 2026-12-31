![bar stool](../../drawings/bar-stool.svg)

# bar stool · 吧椅

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| low-back | [skp](low-back.skp) | [dwg](low-back.dwg) | [dxf](low-back.dxf) | [glb](low-back.glb) | 450 × 468 × 970 | 672 | 86 KB |
| backless | [skp](backless.skp) | [dwg](backless.dwg) | [dxf](backless.dxf) | [glb](backless.glb) | 450 × 450 × 750 | 570 | 78 KB |
| pedestal | [skp](pedestal.skp) | [dwg](pedestal.dwg) | [dxf](pedestal.dxf) | [glb](pedestal.glb) | 420 × 447 × 930 | 1,014 | 120 KB |
| counter | [skp](counter.skp) | [dwg](counter.dwg) | [dxf](counter.dxf) | [glb](counter.glb) | 450 × 468 × 870 | 672 | 86 KB |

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
