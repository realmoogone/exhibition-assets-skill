![grid shelf](../../drawings/shelf-grid.svg)

# grid shelf · 格子架

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| bookcase | [skp](bookcase.skp) | [dwg](bookcase.dwg) | [dxf](bookcase.dxf) | [glb](bookcase.glb) |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) |
| open-tower | [skp](open-tower.skp) | [dwg](open-tower.dwg) | [dxf](open-tower.dxf) | [glb](open-tower.glb) |
| wall | [skp](wall.skp) | [dwg](wall.dwg) | [dxf](wall.dxf) | [glb](wall.glb) |
| square | [skp](square.skp) | [dwg](square.dwg) | [dxf](square.dxf) | [glb](square.glb) |

```
python -m exkit build shelf-grid columns=4 rows=5 cell_width=380 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `columns` | 4 | 1–20 | columns · 列数 |
| `rows` | 5 | 1–12 | rows · 行数 |
| `cell_width` | 380 | 150–1200 | clear cell width · 单格净宽 |
| `cell_height` | 350 | 120–900 | clear cell height · 单格净高 |
| `depth` | 320 | 150–800 | depth · 深 |
| `board` | 20 | 8–60 | board thickness · 板厚 |
| `back` | true | true · false | back panel · 背板 |
| `plinth` | 60 | 0–300 | plinth height · 底座高 |
| `light` | false | true · false | shelf lights · 层板灯 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Equal cells; board thickness is shared by all boards.
