![slat partition](../../drawings/slat-partition.svg)

# slat partition · 格栅隔断

exhibition hall · tea room · office · 展厅 · 茶室 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) | 2400 × 90 × 2700 | 702 | 85 KB |
| fins | [skp](fins.skp) | [dwg](fins.dwg) | [dxf](fins.dxf) | [glb](fins.glb) | 2400 × 166 × 2700 | 494 | 85 KB |
| dense | [skp](dense.skp) | [dwg](dense.dwg) | [dxf](dense.dxf) | [glb](dense.glb) | 2400 × 90 × 2700 | 1,456 | 86 KB |

```
python -m exkit build slat-partition length=2400 height=2700 slat_width=40 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 2400 | 300–12000 | length · 长 |
| `height` | 2700 | 600–6000 | height · 高 |
| `slat_width` | 40 | 10–200 | slat width · 条宽 |
| `slat_depth` | 80 | 10–400 | slat depth · 条深 |
| `gap` | 60 | 5–400 | target gap · 目标间隙 |
| `rotate` | 0 | 0–80 | slat rotation in degrees · 旋转角（度） |
| `rails` | true | true · false | top and bottom rails · 上下槛 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Even spacing worked out from the target gap.
