![office printer](../../drawings/printer.svg)

# office printer · 打印机

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| copier | [skp](copier.skp) | [dwg](copier.dwg) | [dxf](copier.dxf) | [glb](copier.glb) |
| desktop | [skp](desktop.skp) | [dwg](desktop.dwg) | [dxf](desktop.dxf) | [glb](desktop.glb) |
| two-tray | [skp](two-tray.skp) | [dwg](two-tray.dwg) | [dxf](two-tray.dxf) | [glb](two-tray.glb) |

```
python -m exkit build printer width=600 trays=3 material=white -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 600 | 350–1200 | width · 宽 |
| `trays` | 3 | 0–5 | paper trays · 纸盒数 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Generic office machine with no brand.
