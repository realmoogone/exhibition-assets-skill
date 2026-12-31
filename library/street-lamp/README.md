![street lamp](../../drawings/street-lamp.svg)

# street lamp · 路灯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| lantern | [skp](lantern.skp) | [dwg](lantern.dwg) | [dxf](lantern.dxf) | [glb](lantern.glb) |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| globe | [skp](globe.skp) | [dwg](globe.dwg) | [dxf](globe.dxf) | [glb](globe.glb) |
| modern | [skp](modern.skp) | [dwg](modern.dwg) | [dxf](modern.dxf) | [glb](modern.glb) |

```
python -m exkit build street-lamp height=3600 arms=2 style=lantern -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 3600 | 800–9000 | height · 高 |
| `arms` | 2 | 1–4 | arms · 灯臂数 |
| `style` | lantern | lantern · globe · modern | style · 样式 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Arm count and lantern style are independent.
