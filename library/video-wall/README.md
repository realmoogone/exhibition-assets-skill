![video wall](../../drawings/video-wall.svg)

# video wall · 拼接屏 / LED 屏

exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| led | [skp](led.skp) | [dwg](led.dwg) | [dxf](led.dxf) | [glb](led.glb) | 3839 × 462 × 2320 | 1,392 | 20 KB |
| lcd-3x3 | [skp](lcd-3x3.skp) | [dwg](lcd-3x3.dwg) | [dxf](lcd-3x3.dxf) | [glb](lcd-3x3.glb) | 3629 × 462 × 2643 | 600 | 18 KB |
| curved | [skp](curved.skp) | [dwg](curved.dwg) | [dxf](curved.dxf) | [glb](curved.glb) | 7082 × 1873 × 2320 | 2,784 | 42 KB |

```
python -m exkit build video-wall columns=6 rows=4 cabinet_width=640 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `columns` | 6 | 1–40 | columns · 列数 |
| `rows` | 4 | 1–16 | rows · 行数 |
| `cabinet_width` | 640 | 250–1920 | cabinet width · 单屏宽 |
| `cabinet_height` | 480 | 250–1200 | cabinet height · 单屏高 |
| `sill` | 400 | 0–1500 | height above floor · 离地高 |
| `arc` | 0 | -180–180 | arc in degrees, positive is concave · 弧度（度，正为内凹） |
| `frame` | true | true · false | support frame · 背架 |

Fixed: Same cabinet size throughout; a curve is made of flat cabinets.
