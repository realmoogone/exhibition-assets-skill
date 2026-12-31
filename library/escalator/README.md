![escalator](../../drawings/escalator.svg)

# escalator · 自动扶梯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| narrow | [skp](narrow.skp) | [dwg](narrow.dwg) | [dxf](narrow.dxf) | [glb](narrow.glb) |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) |
| solid | [skp](solid.skp) | [dwg](solid.dwg) | [dxf](solid.dxf) | [glb](solid.glb) |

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
