![pouf](../../drawings/pouf.svg)

# pouf · 软凳墩

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) |
| cube | [skp](cube.skp) | [dwg](cube.dwg) | [dxf](cube.dxf) | [glb](cube.glb) |
| beanbag | [skp](beanbag.skp) | [dwg](beanbag.dwg) | [dxf](beanbag.dxf) | [glb](beanbag.glb) |
| round-large | [skp](round-large.skp) | [dwg](round-large.dwg) | [dxf](round-large.dxf) | [glb](round-large.glb) |

```
python -m exkit build pouf shape=round size=500 height=400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `shape` | round | round · square · beanbag | shape · 形状 |
| `size` | 500 | 300–1200 | diameter or side · 直径或边长 |
| `height` | 400 | 250–900 | height · 高 |
| `fabric` | fabric_warm | #rrggbb or a name | upholstery · 布料 |

Fixed: Soft rounded edges.
