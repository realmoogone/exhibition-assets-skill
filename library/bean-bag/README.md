![bean bag](../../drawings/bean-bag.svg)

# bean bag · 懒人沙发

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| seat | [skp](seat.skp) | [dwg](seat.dwg) | [dxf](seat.dxf) | [glb](seat.glb) |
| pouf | [skp](pouf.skp) | [dwg](pouf.dwg) | [dxf](pouf.dxf) | [glb](pouf.glb) |
| kids | [skp](kids.skp) | [dwg](kids.dwg) | [dxf](kids.dxf) | [glb](kids.glb) |

```
python -m exkit build bean-bag diameter=850 height=700 type=seat -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 850 | 400–1600 | diameter · 直径 |
| `height` | 700 | 250–1300 | height · 高 |
| `type` | seat | seat · pouf | form · 形式 |
| `material` | fabric | #rrggbb or a name | material · 材质 |

Fixed: Soft form; the dent follows the size.
