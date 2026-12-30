![parasol](../../drawings/parasol.svg)

# parasol · 遮阳伞

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) |
| square | [skp](square.skp) | [dwg](square.dwg) | [dxf](square.dxf) | [glb](square.glb) |
| market | [skp](market.skp) | [dwg](market.dwg) | [dxf](market.dxf) | [glb](market.glb) |

```
python -m exkit build parasol span=2700 height=2500 sides=8 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `span` | 2700 | 1200–6000 | span · 伞面跨度 |
| `height` | 2500 | 1800–4000 | overall height · 总高 |
| `sides` | 8 | 4–12 | sides · 边数 |
| `rise` | 450 | 100–1200 | canopy rise · 伞面高差 |
| `valance` | 0 | 0–400 | valance · 垂边 |
| `base` | 500 | 300–1000 | base size · 底座宽 |
| `fabric` | paper | #rrggbb or a name | canopy · 伞布 |
| `pole` | wood | #rrggbb or a name | pole · 伞杆 |

Fixed: Centre pole; ribs match the canopy sides.
