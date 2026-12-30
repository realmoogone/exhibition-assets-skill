![gallery bench](../../drawings/bench-gallery.svg)

# gallery bench · 展厅长凳

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) |
| upholstered-island | [skp](upholstered-island.skp) | [dwg](upholstered-island.dwg) | [dxf](upholstered-island.dxf) | [glb](upholstered-island.glb) |

```
python -m exkit build bench-gallery length=1800 depth=450 height=430 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1800 | 500–6000 | length · 长 |
| `depth` | 450 | 300–1200 | depth · 深 |
| `height` | 430 | 350–520 | height · 高 |
| `base` | legs | legs · slab · frame | base style · 腿型 |
| `upholstered` | false | true · false | upholstered top · 软垫 |
| `material` | wood | #rrggbb or a name | material · 材质 |
| `base_material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Flat top with a thin shadow gap; legs stay 200 mm in from the ends.
