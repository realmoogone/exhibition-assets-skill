![bonsai](../../drawings/bonsai.svg)

# bonsai · 盆景

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| bonsai | [skp](bonsai.skp) | [dwg](bonsai.dwg) | [dxf](bonsai.dxf) | [glb](bonsai.glb) |
| upright | [skp](upright.skp) | [dwg](upright.dwg) | [dxf](upright.dxf) | [glb](upright.glb) |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) |

```
python -m exkit build bonsai height=600 pot_width=480 pads=5 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 600 | 150–3000 | overall height · 总高 |
| `pot_width` | 480 | 120–2400 | pot width · 盆宽 |
| `pads` | 5 | 1–9 | foliage pads · 叶片层数 |
| `lean` | 25 | 0–45 | lean · 斜度 |
| `pot` | ceramic | #rrggbb or a name | pot · 盆 |

Fixed: Pads sit on the branch ends.
