![laboratory bench](../../drawings/lab-bench.svg)

# laboratory bench · 实验台

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| equipped | [skp](equipped.skp) | [dwg](equipped.dwg) | [dxf](equipped.dxf) | [glb](equipped.glb) |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) |
| island | [skp](island.skp) | [dwg](island.dwg) | [dxf](island.dxf) | [glb](island.glb) |

```
python -m exkit build lab-bench length=2400 depth=750 height=850 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 2400 | 1200–6000 | length · 长 |
| `depth` | 750 | 600–1500 | depth · 深 |
| `height` | 850 | 700–950 | worktop height · 台面高 |
| `modules` | 4 | 1–12 | cupboards · 柜数 |
| `shelf` | true | true · false | reagent shelf · 试剂架 |
| `sink` | true | true · false | sink · 水槽 |
| `glassware` | true | true · false | with glassware · 摆放器皿 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Cupboards repeat; reagent shelf is optional.
