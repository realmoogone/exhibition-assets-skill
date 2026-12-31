![street lamp](../../drawings/street-lamp.svg)

# street lamp · 路灯

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| lantern | [skp](lantern.skp) | [dwg](lantern.dwg) | [dxf](lantern.dxf) | [glb](lantern.glb) | 1130 × 340 × 3418 | 752 | 49 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 340 × 340 × 3598 | 394 | 36 KB |
| globe | [skp](globe.skp) | [dwg](globe.dwg) | [dxf](globe.dxf) | [glb](globe.glb) | 930 × 1028 × 3348 | 1,216 | 56 KB |
| modern | [skp](modern.skp) | [dwg](modern.dwg) | [dxf](modern.dxf) | [glb](modern.glb) | 442 × 1521 × 5000 | 306 | 29 KB |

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
