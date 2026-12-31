![holographic display case](../../drawings/hologram-case.svg)

# holographic display case · 全息展柜

exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| three-sided | [skp](three-sided.skp) | [dwg](three-sided.dwg) | [dxf](three-sided.dxf) | [glb](three-sided.glb) | 1200 × 1200 × 2100 | 230 | 18 KB |
| pyramid | [skp](pyramid.skp) | [dwg](pyramid.dwg) | [dxf](pyramid.dxf) | [glb](pyramid.glb) | 900 × 900 × 2100 | 204 | 16 KB |
| front | [skp](front.skp) | [dwg](front.dwg) | [dxf](front.dxf) | [glb](front.glb) | 1600 × 1600 × 2100 | 272 | 19 KB |

```
python -m exkit build hologram-case width=1200 height=2100 base=850 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 1200 | 400–3000 | width · 宽 |
| `height` | 2100 | 900–3500 | overall height · 总高 |
| `base` | 850 | 200–1300 | base height · 台高 |
| `sides` | three | three · four · one | viewing sides · 观看面 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Reflecting planes stand at 45 degrees.
