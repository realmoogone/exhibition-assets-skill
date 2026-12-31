![tree stump stool](../../drawings/stump-stool.svg)

# tree stump stool · 树桩凳

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| log | [skp](log.skp) | [dwg](log.dwg) | [dxf](log.dxf) | [glb](log.glb) | 362 × 366 × 424 | 2,349 | 420 KB |
| roots | [skp](roots.skp) | [dwg](roots.dwg) | [dxf](roots.dxf) | [glb](roots.glb) | 480 × 485 × 454 | 2,349 | 422 KB |
| low-table | [skp](low-table.skp) | [dwg](low-table.dwg) | [dxf](low-table.dxf) | [glb](low-table.glb) | 708 × 699 × 324 | 2,349 | 436 KB |

```
python -m exkit build stump-stool diameter=340 height=420 roots=false -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 340 | 150–900 | diameter · 直径 |
| `height` | 420 | 150–900 | height · 高 |
| `roots` | false | true · false | root flare · 根脚 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Ridged bark comes from the seed; top stays flat, with growth rings and drying cracks.
