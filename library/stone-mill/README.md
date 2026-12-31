![stone mill](../../drawings/stone-mill.svg)

# stone mill · 石磨

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| hand | [skp](hand.skp) | [dwg](hand.dwg) | [dxf](hand.dxf) | [glb](hand.glb) |
| floor | [skp](floor.skp) | [dwg](floor.dwg) | [dxf](floor.dxf) | [glb](floor.glb) |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) |

```
python -m exkit build stone-mill diameter=600 stone=140 height=600 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 600 | 250–2000 | stone diameter · 磨盘直径 |
| `stone` | 140 | 50–500 | stone thickness · 单层厚 |
| `height` | 600 | 0–1000 | base height · 底座高 |
| `trough` | true | true · false | trough · 接料盘 |
| `handle` | true | true · false | handle · 推杆 |
| `material` | stone | #rrggbb or a name | material · 材质 |

Fixed: Grooves are evenly spaced.
