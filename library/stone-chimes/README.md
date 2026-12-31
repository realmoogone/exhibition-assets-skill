![stone chimes](../../drawings/stone-chimes.svg)

# stone chimes · 编磬

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| double | [skp](double.skp) | [dwg](double.dwg) | [dxf](double.dxf) | [glb](double.glb) |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) |
| one | [skp](one.skp) | [dwg](one.dwg) | [dxf](one.dxf) | [glb](one.glb) |

```
python -m exkit build stone-chimes stones=8 rows=2 length=2600 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `stones` | 8 | 1–16 | stones per row · 每排磬数 |
| `rows` | 2 | 1–3 | rows · 排数 |
| `length` | 2600 | 800–6000 | frame length · 架长 |
| `height` | 1700 | 700–3000 | frame height · 架高 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Stones shrink evenly from left to right.
