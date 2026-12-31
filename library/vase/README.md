![vase with branches](../../drawings/vase.svg)

# vase with branches · 花瓶

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| bottle | [skp](bottle.skp) | [dwg](bottle.dwg) | [dxf](bottle.dxf) | [glb](bottle.glb) |
| meiping | [skp](meiping.skp) | [dwg](meiping.dwg) | [dxf](meiping.dxf) | [glb](meiping.glb) |
| cylinder | [skp](cylinder.skp) | [dwg](cylinder.dwg) | [dxf](cylinder.dxf) | [glb](cylinder.glb) |
| bowl | [skp](bowl.skp) | [dwg](bowl.dwg) | [dxf](bowl.dxf) | [glb](bowl.glb) |
| gourd | [skp](gourd.skp) | [dwg](gourd.dwg) | [dxf](gourd.dxf) | [glb](gourd.glb) |
| floor-vase | [skp](floor-vase.skp) | [dwg](floor-vase.dwg) | [dxf](floor-vase.dxf) | [glb](floor-vase.glb) |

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
