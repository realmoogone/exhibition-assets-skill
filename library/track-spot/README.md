![track spotlights](../../drawings/track-spot.svg)

# track spotlights · 轨道射灯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| four-head | [skp](four-head.skp) | [dwg](four-head.dwg) | [dxf](four-head.dxf) | [glb](four-head.glb) |
| wall-wash | [skp](wall-wash.skp) | [dwg](wall-wash.dwg) | [dxf](wall-wash.dxf) | [glb](wall-wash.glb) |
| suspended | [skp](suspended.skp) | [dwg](suspended.dwg) | [dxf](suspended.dxf) | [glb](suspended.glb) |
| white | [skp](white.skp) | [dwg](white.dwg) | [dxf](white.dxf) | [glb](white.glb) |

```
python -m exkit build track-spot length=2000 heads=4 diameter=75 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 2000 | 500–12000 | track length · 轨道长 |
| `heads` | 4 | 0–40 | heads · 灯头数 |
| `diameter` | 75 | 40–160 | head diameter · 灯头直径 |
| `head_length` | 150 | 80–300 | head length · 灯头长 |
| `tilt` | 30 | 0–90 | aim in degrees from straight down · 俯仰角（度，0 垂直向下） |
| `drop` | 0 | 0–3000 | suspension drop · 吊装高度 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: One head shape. Pair with an IES file from the ies command.
