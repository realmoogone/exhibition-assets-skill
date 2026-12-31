![folding screen](../../drawings/folding-screen.svg)

# folding screen · 折屏

exhibition hall · tea room · office · 展厅 · 茶室 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| four-fold | [skp](four-fold.skp) | [dwg](four-fold.dwg) | [dxf](four-fold.dxf) | [glb](four-fold.glb) | 1817 × 230 × 1800 | 176 | 79 KB |
| six-fold | [skp](six-fold.skp) | [dwg](six-fold.dwg) | [dxf](six-fold.dxf) | [glb](six-fold.glb) | 2289 × 197 × 1800 | 264 | 88 KB |
| fabric | [skp](fabric.skp) | [dwg](fabric.dwg) | [dxf](fabric.dxf) | [glb](fabric.glb) | 1817 × 230 × 1800 | 256 | 143 KB |

```
python -m exkit build folding-screen panels=4 panel_width=500 height=1800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `panels` | 4 | 2–12 | panels · 扇数 |
| `panel_width` | 500 | 250–1200 | panel width · 单扇宽 |
| `height` | 1800 | 900–3000 | height · 高 |
| `fold` | 25 | 0–60 | fold angle in degrees · 折角（度） |
| `frame` | 35 | 15–100 | frame width · 框宽 |
| `infill` | paper | #rrggbb or a name | infill · 屏心 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Zigzag plan.
