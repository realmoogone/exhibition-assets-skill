![clad column](../../drawings/column-clad.svg)

# clad column · 包柱

lobby · multi-storey hall · 大堂 · 多层展厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| square | [skp](square.skp) | [dwg](square.dwg) | [dxf](square.dxf) | [glb](square.glb) | 700 × 700 × 3600 | 156 | 12 KB |
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) | 700 × 700 × 3600 | 876 | 152 KB |
| lit | [skp](lit.skp) | [dwg](lit.dwg) | [dxf](lit.dxf) | [glb](lit.glb) | 700 × 700 × 3600 | 780 | 33 KB |
| bench | [skp](bench.skp) | [dwg](bench.dwg) | [dxf](bench.dxf) | [glb](bench.glb) | 1560 × 1560 × 3600 | 232 | 84 KB |
| octagon | [skp](octagon.skp) | [dwg](octagon.dwg) | [dxf](octagon.dxf) | [glb](octagon.glb) | 700 × 700 × 3600 | 400 | 18 KB |

```
python -m exkit build column-clad size=700 height=3600 shape=square -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `size` | 700 | 200–2500 | column size · 柱宽 |
| `height` | 3600 | 1500–9000 | height · 高 |
| `shape` | square | square · round · octagon | section · 截面 |
| `joints` | 3 | 0–12 | horizontal joints · 横缝数 |
| `base` | 100 | 0–400 | base height · 踢脚高 |
| `light` | false | true · false | light joints · 灯带 |
| `bench` | 0 | 0–600 | ring bench height, 0 for none · 环形坐凳高，0 为无 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Cladding joints are evenly spaced.
