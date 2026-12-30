![steps](../../drawings/stairs.svg)

# steps · 台阶 / 楼梯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| stage | [skp](stage.skp) | [dwg](stage.dwg) | [dxf](stage.dxf) | [glb](stage.glb) |
| steel | [skp](steel.skp) | [dwg](steel.dwg) | [dxf](steel.dxf) | [glb](steel.glb) |
| floating | [skp](floating.skp) | [dwg](floating.dwg) | [dxf](floating.dxf) | [glb](floating.glb) |
| amphitheatre | [skp](amphitheatre.skp) | [dwg](amphitheatre.dwg) | [dxf](amphitheatre.dxf) | [glb](amphitheatre.glb) |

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
