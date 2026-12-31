![recessed downlight](../../drawings/downlight.svg)

# recessed downlight · 筒灯

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 100 × 100 × 6 | 220 | 23 KB |
| grid-3x3 | [skp](grid-3x3.skp) | [dwg](grid-3x3.dwg) | [dxf](grid-3x3.dxf) | [glb](grid-3x3.glb) | 2500 × 2500 × 6 | 1,980 | 24 KB |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) | 200 × 200 × 6 | 228 | 24 KB |

```
python -m exkit build downlight columns=1 rows=1 spacing=1200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `columns` | 1 | 1–20 | columns · 列数 |
| `rows` | 1 | 1–20 | rows · 行数 |
| `spacing` | 1200 | 200–4000 | spacing · 间距 |
| `diameter` | 100 | 40–300 | diameter · 直径 |
| `trim` | 10 | 3–40 | trim width · 边宽 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Trim sits just below the ceiling at z = 0; the can above it is not modelled.
