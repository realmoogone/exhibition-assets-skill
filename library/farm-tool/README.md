![farm tools](../../drawings/farm-tool.svg)

# farm tools · 农具

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| rack | [skp](rack.skp) | [dwg](rack.dwg) | [dxf](rack.dxf) | [glb](rack.glb) | 1202 × 341 × 1770 | 604 | 163 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 360 × 341 × 1540 | 168 | 141 KB |
| six | [skp](six.skp) | [dwg](six.dwg) | [dxf](six.dxf) | [glb](six.glb) | 1660 × 341 × 1770 | 802 | 180 KB |
| floor | [skp](floor.skp) | [dwg](floor.dwg) | [dxf](floor.dxf) | [glb](floor.glb) | 1087 × 252 × 1730 | 500 | 99 KB |

```
python -m exkit build farm-tool tools=4 length=1500 rack=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `tools` | 4 | 1–6 | tools · 数量 |
| `length` | 1500 | 600–2500 | handle length · 柄长 |
| `rack` | true | true · false | rack · 陈列架 |
| `spacing` | 260 | 150–600 | spacing · 间距 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Tools lean on a simple rack.
