![easel](../../drawings/easel.svg)

# easel · 画架

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| with-canvas | [skp](with-canvas.skp) | [dwg](with-canvas.dwg) | [dxf](with-canvas.dxf) | [glb](with-canvas.glb) | 666 × 693 × 1685 | 162 | 86 KB |
| empty | [skp](empty.skp) | [dwg](empty.dwg) | [dxf](empty.dxf) | [glb](empty.glb) | 666 × 693 × 1685 | 156 | 85 KB |
| sign-stand | [skp](sign-stand.skp) | [dwg](sign-stand.dwg) | [dxf](sign-stand.dxf) | [glb](sign-stand.glb) | 666 × 693 × 1486 | 162 | 86 KB |

```
python -m exkit build easel height=1700 width=620 ledge=750 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1700 | 900–2400 | height · 高 |
| `width` | 620 | 400–900 | foot width · 脚宽 |
| `ledge` | 750 | 300–1200 | ledge height · 托架高 |
| `canvas_width` | 600 | 0–1500 | canvas width, 0 for none · 画布宽，0 为无 |
| `canvas_height` | 800 | 100–1500 | canvas height · 画布高 |
| `material` | wood_light | #rrggbb or a name | material · 材质 |

Fixed: Three-leg studio form.
