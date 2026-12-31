![globe](../../drawings/globe.svg)

# globe · 地球仪

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| desk | [skp](desk.skp) | [dwg](desk.dwg) | [dxf](desk.dxf) | [glb](desk.glb) | 319 × 302 × 367 | 3,167 | 220 KB |
| floor | [skp](floor.skp) | [dwg](floor.dwg) | [dxf](floor.dxf) | [glb](floor.glb) | 478 × 453 × 1104 | 3,390 | 338 KB |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) | 1914 × 1811 × 2203 | 3,172 | 221 KB |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) | 319 × 300 × 367 | 1,270 | 101 KB |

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
