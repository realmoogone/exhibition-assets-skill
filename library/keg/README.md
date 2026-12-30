![beer keg](../../drawings/keg.svg)

# beer keg · 啤酒桶

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| slim | [skp](slim.skp) | [dwg](slim.dwg) | [dxf](slim.dxf) | [glb](slim.glb) |
| stack | [skp](stack.skp) | [dwg](stack.dwg) | [dxf](stack.dxf) | [glb](stack.glb) |

```
python -m exkit build keg diameter=400 height=530 columns=1 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 400 | 200–600 | diameter · 直径 |
| `height` | 530 | 250–800 | height · 高 |
| `columns` | 1 | 1–20 | columns · 列数 |
| `layers` | 1 | 1–6 | layers · 层数 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Two chimes, two ribs, top valve.
