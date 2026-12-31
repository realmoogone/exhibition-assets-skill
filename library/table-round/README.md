![round table](../../drawings/table-round.svg)

# round table · 圆桌

lounge · restaurant · office · 休息区 · 餐厅 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| bistro | [skp](bistro.skp) | [dwg](bistro.dwg) | [dxf](bistro.dxf) | [glb](bistro.glb) | 800 × 800 × 750 | 628 | 134 KB |
| dining | [skp](dining.skp) | [dwg](dining.dwg) | [dxf](dining.dxf) | [glb](dining.glb) | 1400 × 1400 × 750 | 1,032 | 194 KB |
| coffee | [skp](coffee.skp) | [dwg](coffee.dwg) | [dxf](coffee.dxf) | [glb](coffee.glb) | 900 × 900 × 400 | 488 | 127 KB |
| side | [skp](side.skp) | [dwg](side.dwg) | [dxf](side.dxf) | [glb](side.glb) | 450 × 450 × 550 | 628 | 135 KB |
| bar | [skp](bar.skp) | [dwg](bar.dwg) | [dxf](bar.dxf) | [glb](bar.glb) | 600 × 600 × 1050 | 628 | 134 KB |
| glass-top | [skp](glass-top.skp) | [dwg](glass-top.dwg) | [dxf](glass-top.dxf) | [glb](glass-top.glb) | 1100 × 1100 × 750 | 776 | 57 KB |

```
python -m exkit build table-round diameter=800 height=750 top=28 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 800 | 350–2400 | diameter · 直径 |
| `height` | 750 | 350–1100 | height · 高 |
| `top` | 28 | 10–60 | top thickness · 台面厚 |
| `base` | pedestal | pedestal · splayed · hairpin | base · 底座 |
| `legs` | 4 | 3–8 | number of legs · 腿数 |
| `top_material` | wood | #rrggbb or a name | top · 台面 |
| `base_material` | metal_black | #rrggbb or a name | base material · 底座材质 |

Fixed: Concentric base.
