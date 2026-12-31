![water wheel](../../drawings/water-wheel.svg)

# water wheel · 水车

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| mill | [skp](mill.skp) | [dwg](mill.dwg) | [dxf](mill.dxf) | [glb](mill.glb) |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) |
| wheel-only | [skp](wheel-only.skp) | [dwg](wheel-only.dwg) | [dxf](wheel-only.dxf) | [glb](wheel-only.glb) |

```
python -m exkit build water-wheel diameter=3000 width=600 paddles=16 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 3000 | 600–9000 | diameter · 直径 |
| `width` | 600 | 150–2000 | wheel width · 轮宽 |
| `paddles` | 16 | 6–40 | paddles · 叶板数 |
| `spokes` | 8 | 4–16 | spokes · 辐条数 |
| `frame` | true | true · false | frame · 支架 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Paddles and spokes share the same axle.
