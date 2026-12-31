![low-poly animal](../../drawings/poly-animal.svg)

# low-poly animal · 几何动物

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| deer | [skp](deer.skp) | [dwg](deer.dwg) | [dxf](deer.dxf) | [glb](deer.glb) |
| giraffe | [skp](giraffe.skp) | [dwg](giraffe.dwg) | [dxf](giraffe.dxf) | [glb](giraffe.glb) |
| whale | [skp](whale.skp) | [dwg](whale.dwg) | [dxf](whale.dxf) | [glb](whale.glb) |
| horse | [skp](horse.skp) | [dwg](horse.dwg) | [dxf](horse.dxf) | [glb](horse.glb) |

```
python -m exkit build poly-animal animal=deer height=1500 base=false -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `animal` | deer | deer · giraffe · whale · horse | animal · 动物 |
| `height` | 1500 | 200–6000 | height · 高 |
| `base` | false | true · false | base · 底座 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Original faceted forms, built from simple blocks.
