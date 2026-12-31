![microscope](../../drawings/microscope.svg)

# microscope · 显微镜

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| lab | [skp](lab.skp) | [dwg](lab.dwg) | [dxf](lab.dxf) | [glb](lab.glb) |
| brass | [skp](brass.skp) | [dwg](brass.dwg) | [dxf](brass.dxf) | [glb](brass.glb) |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) |

```
python -m exkit build microscope height=380 objectives=3 tilt=30 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 380 | 200–2000 | height · 高 |
| `objectives` | 3 | 1–5 | objectives · 物镜数 |
| `tilt` | 30 | 0–60 | eyepiece tilt · 目镜倾角（度） |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: One optical axis; the arm follows the height.
