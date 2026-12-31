![sack](../../drawings/grain-sack.svg)

# sack · 麻袋

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 808 × 473 × 212 | 888 | 249 KB |
| pile | [skp](pile.skp) | [dwg](pile.dwg) | [dxf](pile.dxf) | [glb](pile.glb) | 867 × 1787 × 584 | 7,986 | 503 KB |
| row | [skp](row.skp) | [dwg](row.dwg) | [dxf](row.dxf) | [glb](row.glb) | 867 × 2228 × 216 | 4,437 | 492 KB |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) | 434 × 777 × 244 | 4,437 | 421 KB |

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

Fixed: Filled, slumped and tied at both ends; stacks in a pyramid.
