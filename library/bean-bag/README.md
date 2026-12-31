![bean bag](../../drawings/bean-bag.svg)

# bean bag · 懒人沙发

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| seat | [skp](seat.skp) | [dwg](seat.dwg) | [dxf](seat.dxf) | [glb](seat.glb) | 850 × 861 × 745 | 2,219 | 369 KB |
| pouf | [skp](pouf.skp) | [dwg](pouf.dwg) | [dxf](pouf.dxf) | [glb](pouf.glb) | 850 × 861 × 408 | 1,868 | 207 KB |
| kids | [skp](kids.skp) | [dwg](kids.dwg) | [dxf](kids.dxf) | [glb](kids.glb) | 600 × 608 × 511 | 2,191 | 176 KB |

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
