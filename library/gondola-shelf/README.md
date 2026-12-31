![gondola shelf](../../drawings/gondola-shelf.svg)

# gondola shelf · 超市货架

museum shop · office · home · 文创店 · 办公 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| double | [skp](double.skp) | [dwg](double.dwg) | [dxf](double.dxf) | [glb](double.glb) | 1830 × 850 × 1500 | 858 | 17 KB |
| wall | [skp](wall.skp) | [dwg](wall.dwg) | [dxf](wall.dxf) | [glb](wall.glb) | 1830 × 450 × 2350 | 604 | 18 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 1830 × 850 × 1200 | 650 | 17 KB |

```
python -m exkit build gondola-shelf bays=2 bay_width=900 height=1500 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `bays` | 2 | 1–12 | bays · 跨数 |
| `bay_width` | 900 | 600–1200 | bay width · 单跨宽 |
| `height` | 1500 | 900–2400 | height · 高 |
| `depth` | 400 | 250–600 | depth per side · 单面深 |
| `shelves` | 4 | 2–8 | shelves · 层数 |
| `double` | true | true · false | double sided · 双面 |
| `header` | false | true · false | header sign · 顶部灯箱 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Sloped brackets, price rail on each shelf.
