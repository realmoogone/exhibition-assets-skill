![globe](../../drawings/globe.svg)

# globe · 地球仪

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| desk | [skp](desk.skp) | [dwg](desk.dwg) | [dxf](desk.dxf) | [glb](desk.glb) |
| floor | [skp](floor.skp) | [dwg](floor.dwg) | [dxf](floor.dxf) | [glb](floor.glb) |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) |

```
python -m exkit build globe diameter=300 stand=desk meridians=8 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 300 | 100–3000 | sphere diameter · 球径 |
| `stand` | desk | desk · floor | stand · 支架 |
| `meridians` | 8 | 0–24 | meridians · 经线数 |
| `parallels` | 5 | 0–11 | parallels · 纬线数 |
| `material` | #4a7fa8 | #rrggbb or a name | sphere · 球面 |
| `frame` | brass | #rrggbb or a name | frame · 支架 |

Fixed: Axis tilts 23.5 degrees; plain sphere with parallels and meridians.
