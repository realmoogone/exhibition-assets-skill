![market stall](../../drawings/market-stall.svg)

# market stall · 小吃摊

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| food | [skp](food.skp) | [dwg](food.dwg) | [dxf](food.dxf) | [glb](food.glb) |
| double | [skp](double.skp) | [dwg](double.dwg) | [dxf](double.dxf) | [glb](double.glb) |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) |

```
python -m exkit build market-stall width=2000 depth=1200 height=2400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 2000 | 1000–6000 | width · 宽 |
| `depth` | 1200 | 700–3000 | depth · 深 |
| `height` | 2400 | 1900–3500 | height · 高 |
| `counter` | 850 | 500–1100 | counter height · 台面高 |
| `stripes` | 8 | 1–30 | stripes · 条纹数 |
| `shelf` | true | true · false | back shelf · 后货架 |
| `cloth` | red | #rrggbb or a name | cloth · 布棚 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Striped cloth roof with front awning.
