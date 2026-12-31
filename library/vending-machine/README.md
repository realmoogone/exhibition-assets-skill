![vending machine](../../drawings/vending-machine.svg)

# vending machine · 自动售货机

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| drinks | [skp](drinks.skp) | [dwg](drinks.dwg) | [dxf](drinks.dxf) | [glb](drinks.glb) | 1000 × 808 × 1850 | 1,534 | 41 KB |
| snacks | [skp](snacks.skp) | [dwg](snacks.dwg) | [dxf](snacks.dxf) | [glb](snacks.glb) | 1000 × 808 × 1850 | 898 | 34 KB |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) | 1600 × 808 × 1850 | 2,374 | 42 KB |

```
python -m exkit build vending-machine width=1000 depth=800 height=1850 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 1000 | 600–2000 | width · 宽 |
| `depth` | 800 | 500–1100 | depth · 深 |
| `height` | 1850 | 1400–2100 | height · 高 |
| `rows` | 5 | 2–8 | product rows · 货道层数 |
| `columns` | 6 | 2–14 | products per row · 货道列数 |
| `product` | can | can · box | product · 商品 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: Blank front; no brand graphics.
