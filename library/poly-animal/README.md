![low-poly animal](../../drawings/poly-animal.svg)

# low-poly animal · 几何动物

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| deer | [skp](deer.skp) | [dwg](deer.dwg) | [dxf](deer.dxf) | [glb](deer.glb) | 1589 × 492 × 1505 | 488 | 122 KB |
| giraffe | [skp](giraffe.skp) | [dwg](giraffe.dwg) | [dxf](giraffe.dxf) | [glb](giraffe.glb) | 2569 × 515 × 3468 | 360 | 35 KB |
| whale | [skp](whale.skp) | [dwg](whale.dwg) | [dxf](whale.dxf) | [glb](whale.glb) | 2450 × 1330 × 644 | 78 | 12 KB |
| horse | [skp](horse.skp) | [dwg](horse.dwg) | [dxf](horse.dxf) | [glb](horse.glb) | 1831 × 410 × 1489 | 284 | 100 KB |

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
