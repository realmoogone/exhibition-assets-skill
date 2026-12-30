![round table](../../drawings/table-round.svg)

# round table · 圆桌

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| bistro | [skp](bistro.skp) | [dwg](bistro.dwg) | [dxf](bistro.dxf) | [glb](bistro.glb) |
| dining | [skp](dining.skp) | [dwg](dining.dwg) | [dxf](dining.dxf) | [glb](dining.glb) |
| coffee | [skp](coffee.skp) | [dwg](coffee.dwg) | [dxf](coffee.dxf) | [glb](coffee.glb) |
| side | [skp](side.skp) | [dwg](side.dwg) | [dxf](side.dxf) | [glb](side.glb) |
| bar | [skp](bar.skp) | [dwg](bar.dwg) | [dxf](bar.dxf) | [glb](bar.glb) |
| glass-top | [skp](glass-top.skp) | [dwg](glass-top.dwg) | [dxf](glass-top.dxf) | [glb](glass-top.glb) |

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
