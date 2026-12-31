![beer keg](../../drawings/keg.svg)

# beer keg · 啤酒桶

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 400 × 400 × 530 | 796 | 50 KB |
| slim | [skp](slim.skp) | [dwg](slim.dwg) | [dxf](slim.dxf) | [glb](slim.glb) | 240 × 240 × 560 | 796 | 50 KB |
| stack | [skp](stack.skp) | [dwg](stack.dwg) | [dxf](stack.dxf) | [glb](stack.glb) | 1630 × 400 × 1590 | 9,552 | 53 KB |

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
