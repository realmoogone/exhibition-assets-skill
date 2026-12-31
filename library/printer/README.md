![office printer](../../drawings/printer.svg)

# office printer · 打印机

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| copier | [skp](copier.skp) | [dwg](copier.dwg) | [dxf](copier.dxf) | [glb](copier.glb) | 600 × 727 × 901 | 402 | 24 KB |
| desktop | [skp](desktop.skp) | [dwg](desktop.dwg) | [dxf](desktop.dxf) | [glb](desktop.glb) | 420 × 509 × 343 | 168 | 19 KB |
| two-tray | [skp](two-tray.skp) | [dwg](two-tray.dwg) | [dxf](two-tray.dxf) | [glb](two-tray.glb) | 600 × 727 × 764 | 324 | 24 KB |

```
python -m exkit build printer width=600 trays=3 material=white -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 600 | 350–1200 | width · 宽 |
| `trays` | 3 | 0–5 | paper trays · 纸盒数 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Generic office machine with no brand.
