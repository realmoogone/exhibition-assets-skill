![garden pavilion](../../drawings/pavilion.svg)

# garden pavilion · 亭子

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| hexagonal | [skp](hexagonal.skp) | [dwg](hexagonal.dwg) | [dxf](hexagonal.dxf) | [glb](hexagonal.glb) | 5118 × 4455 × 5280 | 3,648 | 303 KB |
| square | [skp](square.skp) | [dwg](square.dwg) | [dxf](square.dxf) | [glb](square.glb) | 3660 × 3660 × 5280 | 2,836 | 271 KB |
| octagonal | [skp](octagonal.skp) | [dwg](octagonal.dwg) | [dxf](octagonal.dxf) | [glb](octagonal.glb) | 5851 × 5851 × 5280 | 4,772 | 309 KB |
| double | [skp](double.skp) | [dwg](double.dwg) | [dxf](double.dxf) | [glb](double.glb) | 6034 × 6034 × 6955 | 5,142 | 320 KB |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) | 5118 × 4455 × 5130 | 3,648 | 400 KB |

```
python -m exkit build pavilion sides=6 span=3600 height=3000 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `sides` | 6 | 4–8 | sides · 边数 |
| `span` | 3600 | 1800–9000 | column circle diameter · 柱网直径 |
| `height` | 3000 | 2200–5000 | eaves height · 檐口高 |
| `rise` | 1500 | 500–4000 | roof height · 屋顶高 |
| `seats` | true | true · false | bench seats · 美人靠 |
| `base` | 300 | 0–900 | base height · 台基高 |
| `tiers` | 1 | 1–2 | roof tiers · 重檐数 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: Regular plan; roof planes meet at the finial.
