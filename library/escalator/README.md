![escalator](../../drawings/escalator.svg)

# escalator · 自动扶梯

lobby · multi-storey hall · 大堂 · 多层展厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 8506 × 1180 × 4452 | 997 | 33 KB |
| narrow | [skp](narrow.skp) | [dwg](narrow.dwg) | [dxf](narrow.dxf) | [glb](narrow.glb) | 8506 × 780 × 4452 | 997 | 33 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 5042 × 1180 × 2452 | 737 | 32 KB |
| solid | [skp](solid.skp) | [dwg](solid.dwg) | [dxf](solid.dxf) | [glb](solid.glb) | 8506 × 1180 × 4452 | 1,061 | 35 KB |

```
python -m exkit build escalator rise=3500 width=1000 glass=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `rise` | 3500 | 1000–7000 | rise · 提升高度 |
| `width` | 1000 | 600–1200 | step width · 梯级宽 |
| `glass` | true | true · false | glass balustrade · 玻璃护板 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Fixed 30 degree incline.
