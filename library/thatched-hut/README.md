![thatched hut](../../drawings/thatched-hut.svg)

# thatched hut · 茅草屋

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) |
| cutaway | [skp](cutaway.skp) | [dwg](cutaway.dwg) | [dxf](cutaway.dxf) | [glb](cutaway.glb) |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) |
| layered | [skp](layered.skp) | [dwg](layered.dwg) | [dxf](layered.dxf) | [glb](layered.glb) |

```
python -m exkit build thatched-hut diameter=4000 wall=1300 roof=2400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 4000 | 1800–9000 | diameter · 直径 |
| `wall` | 1300 | 300–2500 | wall height · 墙高 |
| `roof` | 2400 | 800–5000 | roof height · 屋顶高 |
| `layers` | 4 | 1–9 | thatch layers · 草层数 |
| `door` | 900 | 500–1600 | door width · 门宽 |
| `cutaway` | false | true · false | cutaway · 剖开展示 |
| `material` | bamboo | #rrggbb or a name | material · 材质 |

Fixed: Round plan; a schematic reconstruction, not a dated find.
