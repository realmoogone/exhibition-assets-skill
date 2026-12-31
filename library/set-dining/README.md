![dining set](../../drawings/set-dining.svg)

# dining set · 餐桌椅组合

ready to place as a group · 整组摆放

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| six | [skp](six.skp) | [dwg](six.dwg) | [dxf](six.dxf) | [glb](six.glb) | 2198 × 1648 × 820 | 3,074 | 216 KB |
| round-four | [skp](round-four.skp) | [dwg](round-four.dwg) | [dxf](round-four.dxf) | [glb](round-four.glb) | 1479 × 1479 × 820 | 2,566 | 276 KB |
| meeting-twelve | [skp](meeting-twelve.skp) | [dwg](meeting-twelve.dwg) | [dxf](meeting-twelve.dxf) | [glb](meeting-twelve.glb) | 4172 × 2022 × 820 | 6,018 | 213 KB |
| cafe-two | [skp](cafe-two.skp) | [dwg](cafe-two.dwg) | [dxf](cafe-two.dxf) | [glb](cafe-two.glb) | 750 × 1498 × 820 | 1,146 | 208 KB |

```
python -m exkit build set-dining seats=6 round=false pitch=650 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `seats` | 6 | 2–20 | seats · 座位数 |
| `round` | false | true · false | round table · 圆桌 |
| `pitch` | 650 | 550–900 | width per seat · 单座占宽 |
| `depth` | 850 | 700–1500 | table depth · 桌深 |
| `tuck` | 150 | 0–350 | how far chairs tuck in · 椅子推入量 |
| `back` | panel | panel · slats · ladder · upholstered | chair back · 椅背 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Chairs come from chair-dining and stay separate groups, so single chairs can be taken out.
