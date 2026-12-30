![door](../../drawings/door.svg)

# door · 门

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| double | [skp](double.skp) | [dwg](double.dwg) | [dxf](double.dxf) | [glb](double.glb) |
| glass-double | [skp](glass-double.skp) | [dwg](glass-double.dwg) | [dxf](glass-double.dxf) | [glb](glass-double.glb) |
| panel-open | [skp](panel-open.skp) | [dwg](panel-open.dwg) | [dxf](panel-open.dxf) | [glb](panel-open.glb) |
| barn | [skp](barn.skp) | [dwg](barn.dwg) | [dxf](barn.dxf) | [glb](barn.glb) |
| tall | [skp](tall.skp) | [dwg](tall.dwg) | [dxf](tall.dxf) | [glb](tall.glb) |

```
python -m exkit build door leaves=1 width=900 height=2100 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `leaves` | 1 | 1–2 | leaves · 门扇数 |
| `width` | 900 | 600–3000 | opening width · 洞口宽 |
| `height` | 2100 | 1800–4000 | opening height · 洞口高 |
| `wall` | 200 | 80–600 | wall thickness · 墙厚 |
| `style` | flush | flush · panel · glass · half-glass · plank | leaf style · 门扇样式 |
| `open` | 0 | 0–110 | open angle in degrees · 开启角（度） |
| `transom` | 0 | 0–1200 | transom height, 0 for none · 亮子高，0 为无 |
| `casing` | 60 | 20–200 | casing width · 门套线宽 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Leaf thickness 45 mm; swing is drawn on plan only when open.
