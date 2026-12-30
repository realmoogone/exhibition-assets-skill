![vending machine](../../drawings/vending-machine.svg)

# vending machine · 自动售货机

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| drinks | [skp](drinks.skp) | [dwg](drinks.dwg) | [dxf](drinks.dxf) | [glb](drinks.glb) |
| snacks | [skp](snacks.skp) | [dwg](snacks.dwg) | [dxf](snacks.dxf) | [glb](snacks.glb) |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) |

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
