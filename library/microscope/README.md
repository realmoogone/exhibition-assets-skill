![microscope](../../drawings/microscope.svg)

# microscope · 显微镜

science museum · classroom · 科技馆 · 教室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| lab | [skp](lab.skp) | [dwg](lab.dwg) | [dxf](lab.dxf) | [glb](lab.glb) | 150 × 204 × 389 | 872 | 75 KB |
| brass | [skp](brass.skp) | [dwg](brass.dwg) | [dxf](brass.dxf) | [glb](brass.glb) | 150 × 204 × 380 | 795 | 65 KB |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) | 632 × 861 × 1638 | 1,077 | 91 KB |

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
