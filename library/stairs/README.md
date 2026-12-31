![steps](../../drawings/stairs.svg)

# steps · 台阶 / 楼梯

lobby · multi-storey hall · 大堂 · 多层展厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| stage | [skp](stage.skp) | [dwg](stage.dwg) | [dxf](stage.dxf) | [glb](stage.glb) | 1500 × 1800 × 900 | 71 | 45 KB |
| steel | [skp](steel.skp) | [dwg](steel.dwg) | [dxf](steel.dxf) | [glb](steel.glb) | 1500 × 5720 × 3919 | 1,024 | 90 KB |
| floating | [skp](floating.skp) | [dwg](floating.dwg) | [dxf](floating.dxf) | [glb](floating.glb) | 1000 × 5090 × 2591 | 442 | 79 KB |
| amphitheatre | [skp](amphitheatre.skp) | [dwg](amphitheatre.dwg) | [dxf](amphitheatre.dxf) | [glb](amphitheatre.glb) | 6000 × 3600 × 1800 | 53 | 75 KB |

```
python -m exkit build stairs rise=900 width=1500 going=300 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `rise` | 900 | 100–6000 | total rise · 总高 |
| `width` | 1500 | 600–10000 | width · 宽 |
| `going` | 300 | 220–900 | tread depth · 踏面深 |
| `max_riser` | 165 | 100–450 | maximum riser · 踏步高上限 |
| `type` | solid | solid · open · stringer | construction · 形式：实心、悬空、钢梁 |
| `handrail` | none | none · left · right · both | handrail · 扶手 |
| `material` | concrete | #rrggbb or a name | material · 材质 |

Fixed: Every riser equal; the count follows max_riser.
