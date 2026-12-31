![water wheel](../../drawings/water-wheel.svg)

# water wheel · 水车

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| mill | [skp](mill.skp) | [dwg](mill.dwg) | [dxf](mill.dxf) | [glb](mill.glb) | 3000 × 1650 × 3180 | 2,198 | 265 KB |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) | 1000 × 600 × 1060 | 2,198 | 265 KB |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) | 3000 × 2250 × 3180 | 2,406 | 261 KB |
| wheel-only | [skp](wheel-only.skp) | [dwg](wheel-only.dwg) | [dxf](wheel-only.dxf) | [glb](wheel-only.glb) | 3000 × 720 × 3000 | 2,042 | 246 KB |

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
