![stone mill](../../drawings/stone-mill.svg)

# stone mill · 石磨

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| hand | [skp](hand.skp) | [dwg](hand.dwg) | [dxf](hand.dxf) | [glb](hand.glb) | 915 × 900 × 1039 | 1,334 | 240 KB |
| floor | [skp](floor.skp) | [dwg](floor.dwg) | [dxf](floor.dxf) | [glb](floor.glb) | 766 × 603 × 404 | 890 | 193 KB |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) | 1830 × 1800 × 1491 | 1,388 | 243 KB |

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
