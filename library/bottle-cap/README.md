![crown cap wall piece](../../drawings/bottle-cap.svg)

# crown cap wall piece · 啤酒瓶盖

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 595 × 128 × 597 | 718 | 61 KB |
| grid | [skp](grid.skp) | [dwg](grid.dwg) | [dxf](grid.dxf) | [glb](grid.glb) | 1523 × 75 × 1132 | 7,608 | 55 KB |
| gold | [skp](gold.skp) | [dwg](gold.dwg) | [dxf](gold.dxf) | [glb](gold.glb) | 595 × 128 × 597 | 718 | 61 KB |

```
python -m exkit build bottle-cap diameter=600 depth=0 columns=1 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 600 | 26–3000 | diameter · 直径 |
| `depth` | 0 | 0–800 | depth, 0 keeps the proportion · 厚（0 为按比例） |
| `columns` | 1 | 1–8 | columns · 列 |
| `rows` | 1 | 1–6 | rows · 行 |
| `material` | metal | #rrggbb or a name | material · 材质 |
| `face` | red | #rrggbb or a name | face · 盖面 |

Fixed: Twenty-one flutes like a real crown cap; blank face, no brand.
