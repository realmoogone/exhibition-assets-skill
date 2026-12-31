![string lights](../../drawings/string-lights.svg)

# string lights · 串灯

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 5028 × 93 × 554 | 1,482 | 43 KB |
| canopy | [skp](canopy.skp) | [dwg](canopy.dwg) | [dxf](canopy.dxf) | [glb](canopy.glb) | 5028 × 3093 × 554 | 5,928 | 46 KB |
| tight | [skp](tight.skp) | [dwg](tight.dwg) | [dxf](tight.dxf) | [glb](tight.glb) | 5028 × 93 × 237 | 2,634 | 44 KB |

```
python -m exkit build string-lights length=5000 bulbs=12 sag=400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 5000 | 800–12000 | span · 跨度 |
| `bulbs` | 12 | 2–60 | bulbs · 灯泡数 |
| `sag` | 400 | 0–2500 | sag · 下垂 |
| `bulb` | 95 | 25–250 | bulb diameter · 灯泡直径 |
| `rows` | 1 | 1–8 | rows · 排数 |
| `spacing` | 1000 | 200–3000 | row spacing · 排距 |

Fixed: Cable sags as a parabola; bulbs are evenly spaced.
