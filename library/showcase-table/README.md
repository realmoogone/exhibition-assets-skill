![table showcase](../../drawings/showcase-table.svg)

# table showcase · 桌式展柜

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| legs | [skp](legs.skp) | [dwg](legs.dwg) | [dxf](legs.dxf) | [glb](legs.glb) | 1500 × 700 × 1100 | 270 | 142 KB |
| solid | [skp](solid.skp) | [dwg](solid.dwg) | [dxf](solid.dxf) | [glb](solid.glb) | 1500 × 700 × 1100 | 114 | 75 KB |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) | 3000 × 700 × 1100 | 322 | 142 KB |
| high-hood | [skp](high-hood.skp) | [dwg](high-hood.dwg) | [dxf](high-hood.dxf) | [glb](high-hood.glb) | 1500 × 900 × 1500 | 270 | 142 KB |

```
python -m exkit build showcase-table length=1500 depth=700 height=1100 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1500 | 500–4000 | length · 长 |
| `depth` | 700 | 400–1500 | depth · 深 |
| `height` | 1100 | 700–1500 | overall height · 总高 |
| `hood` | 300 | 100–900 | glass hood height · 玻璃罩高 |
| `base` | legs | legs · solid | base · 下部 |
| `light` | true | true · false | case lighting · 柜内灯条 |
| `material` | wood_dark | #rrggbb or a name | body · 柜体 |
| `lining` | fabric_warm | #rrggbb or a name | lining · 展台布 |

Fixed: 8 mm glass, edge-bonded hood, cable space in the base.
