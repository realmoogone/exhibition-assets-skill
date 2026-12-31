![grid shelf](../../drawings/shelf-grid.svg)

# grid shelf · 格子架

museum shop · office · home · 文创店 · 办公 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| bookcase | [skp](bookcase.skp) | [dwg](bookcase.dwg) | [dxf](bookcase.dxf) | [glb](bookcase.glb) | 1620 × 320 × 1930 | 806 | 92 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 2420 × 320 × 820 | 702 | 92 KB |
| open-tower | [skp](open-tower.skp) | [dwg](open-tower.dwg) | [dxf](open-tower.dxf) | [glb](open-tower.glb) | 420 × 320 × 2300 | 260 | 86 KB |
| wall | [skp](wall.skp) | [dwg](wall.dwg) | [dxf](wall.dxf) | [glb](wall.glb) | 4420 × 320 × 2670 | 2,838 | 99 KB |
| square | [skp](square.skp) | [dwg](square.dwg) | [dxf](square.dxf) | [glb](square.glb) | 1870 × 320 × 1930 | 962 | 90 KB |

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
