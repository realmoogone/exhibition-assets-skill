![kitchen unit](../../drawings/kitchen.svg)

# kitchen unit · 厨房橱柜

museum shop · office · home · 文创店 · 办公 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| wall | [skp](wall.skp) | [dwg](wall.dwg) | [dxf](wall.dxf) | [glb](wall.glb) | 3000 × 612 × 2200 | 1,120 | 96 KB |
| pantry | [skp](pantry.skp) | [dwg](pantry.dwg) | [dxf](pantry.dxf) | [glb](pantry.glb) | 1800 × 612 × 2200 | 610 | 88 KB |
| island | [skp](island.skp) | [dwg](island.dwg) | [dxf](island.dxf) | [glb](island.glb) | 3000 × 2450 × 2200 | 1,172 | 101 KB |
| base-only | [skp](base-only.skp) | [dwg](base-only.dwg) | [dxf](base-only.dxf) | [glb](base-only.glb) | 3000 × 612 × 1242 | 860 | 93 KB |

```
python -m exkit build kitchen length=3000 depth=600 modules=5 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 3000 | 1200–6000 | length · 长 |
| `depth` | 600 | 500–900 | depth · 深 |
| `modules` | 5 | 2–10 | units · 柜数 |
| `uppers` | true | true · false | wall cupboards · 吊柜 |
| `hob` | true | true · false | hob · 灶台 |
| `island` | false | true · false | island · 岛台 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Units repeat at one width; wall cupboards are optional.
