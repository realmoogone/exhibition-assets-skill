![modular sofa](../../drawings/sofa-modular.svg)

# modular sofa · 模块沙发

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| one-seat | [skp](one-seat.skp) | [dwg](one-seat.dwg) | [dxf](one-seat.dxf) | [glb](one-seat.glb) |
| two-seat | [skp](two-seat.skp) | [dwg](two-seat.dwg) | [dxf](two-seat.dxf) | [glb](two-seat.glb) |
| three-seat | [skp](three-seat.skp) | [dwg](three-seat.dwg) | [dxf](three-seat.dxf) | [glb](three-seat.glb) |
| four-seat | [skp](four-seat.skp) | [dwg](four-seat.dwg) | [dxf](four-seat.dxf) | [glb](four-seat.glb) |
| chaise | [skp](chaise.skp) | [dwg](chaise.dwg) | [dxf](chaise.dxf) | [glb](chaise.glb) |
| armless | [skp](armless.skp) | [dwg](armless.dwg) | [dxf](armless.dxf) | [glb](armless.glb) |

```
python -m exkit build sofa-modular seats=3 seat_width=650 depth=900 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `seats` | 3 | 1–8 | number of seats · 座数 |
| `seat_width` | 650 | 500–1000 | width per seat · 单座宽 |
| `depth` | 900 | 700–1200 | depth · 深 |
| `seat_height` | 420 | 340–500 | seat height · 座高 |
| `back_height` | 780 | 550–1100 | overall back height · 靠背总高 |
| `arms` | both | both · left · right · none | arms, seen from the front · 扶手 |
| `arm_width` | 160 | 60–300 | arm width · 扶手宽 |
| `chaise` | none | none · left · right | chaise side, seen from the front · 贵妃位 |
| `chaise_depth` | 1600 | 1200–2000 | chaise depth · 贵妃深 |
| `pillows` | 0 | 0–8 | loose pillows · 抱枕数 |
| `fabric` | fabric | #rrggbb or a name | upholstery · 布料 |
| `legs` | wood_dark | #rrggbb or a name | leg material · 腿材质 |

Fixed: Cushion radius, arm profile and leg shape. Width follows seats x seat_width + arms.
