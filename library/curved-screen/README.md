![curved projection screen](../../drawings/curved-screen.svg)

# curved projection screen · 弧幕

exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| arc | [skp](arc.skp) | [dwg](arc.dwg) | [dxf](arc.dxf) | [glb](arc.glb) | 7101 × 2130 × 3400 | 518 | 44 KB |
| panorama | [skp](panorama.skp) | [dwg](panorama.dwg) | [dxf](panorama.dxf) | [glb](panorama.glb) | 7200 × 6718 × 3400 | 1,238 | 90 KB |
| shallow | [skp](shallow.skp) | [dwg](shallow.dwg) | [dxf](shallow.dxf) | [glb](shallow.glb) | 6846 × 904 × 3400 | 278 | 27 KB |
| projected | [skp](projected.skp) | [dwg](projected.dwg) | [dxf](projected.dxf) | [glb](projected.glb) | 7101 × 5280 × 4070 | 746 | 51 KB |

```
python -m exkit build curved-screen radius=4000 angle=120 height=3000 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `radius` | 4000 | 1200–15000 | radius · 半径 |
| `angle` | 120 | 30–330 | arc in degrees · 弧度（度） |
| `height` | 3000 | 800–8000 | screen height · 幕高 |
| `raise_` | 300 | 0–2000 | height off floor · 离地高 |
| `projectors` | 0 | 0–8 | projectors · 投影机数 |
| `material` | screen | #rrggbb or a name | screen · 幕面 |

Fixed: Constant radius; seen from inside the curve.
