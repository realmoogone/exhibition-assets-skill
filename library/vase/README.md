![vase with branches](../../drawings/vase.svg)

# vase with branches · 花瓶

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| bottle | [skp](bottle.skp) | [dwg](bottle.dwg) | [dxf](bottle.dxf) | [glb](bottle.glb) | 464 × 565 × 966 | 1,154 | 194 KB |
| meiping | [skp](meiping.skp) | [dwg](meiping.dwg) | [dxf](meiping.dxf) | [glb](meiping.glb) | 315 × 312 × 964 | 705 | 126 KB |
| cylinder | [skp](cylinder.skp) | [dwg](cylinder.dwg) | [dxf](cylinder.dxf) | [glb](cylinder.glb) | 533 × 673 × 975 | 1,464 | 243 KB |
| bowl | [skp](bowl.skp) | [dwg](bowl.dwg) | [dxf](bowl.dxf) | [glb](bowl.glb) | 538 × 449 × 784 | 787 | 150 KB |
| gourd | [skp](gourd.skp) | [dwg](gourd.dwg) | [dxf](gourd.dxf) | [glb](gourd.glb) | 180 × 180 × 320 | 542 | 96 KB |
| floor-vase | [skp](floor-vase.skp) | [dwg](floor-vase.dwg) | [dxf](floor-vase.dxf) | [glb](floor-vase.glb) | 930 × 1131 × 2392 | 1,181 | 197 KB |

```
python -m exkit build vase height=320 width=180 shape=bottle -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 320 | 60–2500 | vase height · 瓶高 |
| `width` | 180 | 40–1500 | widest diameter · 最大直径 |
| `shape` | bottle | bottle · meiping · cylinder · bowl · gourd | profile · 瓶形 |
| `branches` | 3 | 0–9 | branches · 枝数 |
| `branch_height` | 700 | 100–3000 | branch height · 枝高 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Profile family with one wall thickness.
