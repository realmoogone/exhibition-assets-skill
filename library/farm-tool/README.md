![farm tools](../../drawings/farm-tool.svg)

# farm tools · 农具

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| rack | [skp](rack.skp) | [dwg](rack.dwg) | [dxf](rack.dxf) | [glb](rack.glb) |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| six | [skp](six.skp) | [dwg](six.dwg) | [dxf](six.dxf) | [glb](six.glb) |
| floor | [skp](floor.skp) | [dwg](floor.dwg) | [dxf](floor.dxf) | [glb](floor.glb) |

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
