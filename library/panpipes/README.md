![panpipes](../../drawings/panpipes.svg)

# panpipes · 排箫

music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| display | [skp](display.skp) | [dwg](display.dwg) | [dxf](display.dxf) | [glb](display.glb) | 259 × 112 × 352 | 1,096 | 199 KB |
| loose | [skp](loose.skp) | [dwg](loose.dwg) | [dxf](loose.dxf) | [glb](loose.glb) | 218 × 26 × 320 | 992 | 135 KB |
| wall-size | [skp](wall-size.skp) | [dwg](wall-size.dwg) | [dxf](wall-size.dxf) | [glb](wall-size.glb) | 972 × 420 × 1320 | 1,540 | 259 KB |

```
python -m exkit build panpipes pipes=12 height=320 diameter=18 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `pipes` | 12 | 5–24 | pipes · 管数 |
| `height` | 320 | 100–1500 | longest pipe · 最长管 |
| `diameter` | 18 | 8–60 | pipe diameter · 管径 |
| `stand` | true | true · false | stand · 支架 |
| `material` | bamboo | #rrggbb or a name | material · 材质 |

Fixed: Tubes step evenly and lean on two straps.
