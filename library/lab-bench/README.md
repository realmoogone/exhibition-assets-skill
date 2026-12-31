![laboratory bench](../../drawings/lab-bench.svg)

# laboratory bench · 实验台

science museum · classroom · 科技馆 · 教室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| equipped | [skp](equipped.skp) | [dwg](equipped.dwg) | [dxf](equipped.dxf) | [glb](equipped.glb) | 2400 × 764 × 1470 | 5,106 | 349 KB |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) | 2400 × 764 × 850 | 494 | 19 KB |
| island | [skp](island.skp) | [dwg](island.dwg) | [dxf](island.dxf) | [glb](island.glb) | 3600 × 1514 × 1470 | 5,314 | 350 KB |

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
