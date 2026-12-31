![large-leaf houseplant](../../drawings/houseplant.svg)

# large-leaf houseplant · 大叶绿植

lobby · courtyard · lounge · 大堂 · 庭院 · 休息区

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| broadleaf | [skp](broadleaf.skp) | [dwg](broadleaf.dwg) | [dxf](broadleaf.dxf) | [glb](broadleaf.glb) | 772 × 722 × 1400 | 820 | 204 KB |
| snake | [skp](snake.skp) | [dwg](snake.dwg) | [dxf](snake.dxf) | [glb](snake.glb) | 338 × 338 × 900 | 650 | 200 KB |
| palm | [skp](palm.skp) | [dwg](palm.dwg) | [dxf](palm.dxf) | [glb](palm.glb) | 2085 × 1990 × 2000 | 2,604 | 156 KB |
| monstera | [skp](monstera.skp) | [dwg](monstera.dwg) | [dxf](monstera.dxf) | [glb](monstera.glb) | 1060 × 976 × 1100 | 948 | 221 KB |
| fern | [skp](fern.skp) | [dwg](fern.dwg) | [dxf](fern.dxf) | [glb](fern.glb) | 808 × 846 × 600 | 4,079 | 160 KB |

```
python -m exkit build houseplant type=broadleaf height=1400 pot=360 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `type` | broadleaf | broadleaf · snake · palm · monstera · fern | type · 类型 |
| `height` | 1400 | 250–3500 | overall height · 总高 |
| `pot` | 360 | 100–900 | pot diameter · 盆径 |
| `stand` | false | true · false | plant stand · 花架 |
| `leaves` | 18 | 5–40 | leaves · 叶片数 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | white | #rrggbb or a name | pot · 盆 |

Fixed: Leaves are light folded blades; three sizes repeat, so files stay small.
