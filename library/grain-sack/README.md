![sack](../../drawings/grain-sack.svg)

# sack · 麻袋

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| pile | [skp](pile.skp) | [dwg](pile.dwg) | [dxf](pile.dxf) | [glb](pile.glb) |
| row | [skp](row.skp) | [dwg](row.dwg) | [dxf](row.dxf) | [glb](row.glb) |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) |

```
python -m exkit build grain-sack width=800 depth=450 height=230 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 800 | 200–1500 | sack length · 袋长 |
| `depth` | 450 | 120–900 | sack width · 袋宽 |
| `height` | 230 | 60–500 | sack thickness · 袋厚 |
| `base` | 1 | 1–6 | sacks in bottom row · 底层数量 |
| `layers` | 1 | 1–6 | layers · 层数 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | fabric_warm | #rrggbb or a name | material · 材质 |

Fixed: Stacks in a pyramid; each sack is slightly different by seed.
