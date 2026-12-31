![spiral stair](../../drawings/spiral-stair.svg)

# spiral stair · 旋转楼梯

lobby · multi-storey hall · 大堂 · 多层展厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| full | [skp](full.skp) | [dwg](full.dwg) | [dxf](full.dxf) | [glb](full.glb) | 1799 × 1800 × 4000 | 2,019 | 177 KB |
| quarter | [skp](quarter.skp) | [dwg](quarter.dwg) | [dxf](quarter.dxf) | [glb](quarter.glb) | 960 × 1799 × 3000 | 1,456 | 166 KB |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) | 2799 × 2800 × 4000 | 2,111 | 171 KB |
| no-rail | [skp](no-rail.skp) | [dwg](no-rail.dwg) | [dxf](no-rail.dxf) | [glb](no-rail.glb) | 1799 × 1800 × 3000 | 989 | 131 KB |

```
python -m exkit build spiral-stair height=3000 diameter=1800 turn=360 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 3000 | 600–6000 | total rise · 总高 |
| `diameter` | 1800 | 1200–4000 | diameter · 直径 |
| `turn` | 360 | 90–720 | turn in degrees · 旋转角度 |
| `max_riser` | 200 | 140–240 | maximum riser · 踏步高上限 |
| `rail` | true | true · false | rail · 栏杆 |
| `clockwise` | true | true · false | clockwise going up · 顺时针上行 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |
| `tread` | wood | #rrggbb or a name | treads · 踏板 |

Fixed: Equal risers; rail follows the treads.
