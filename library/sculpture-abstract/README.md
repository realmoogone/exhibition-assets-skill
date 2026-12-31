![abstract sculpture](../../drawings/sculpture-abstract.svg)

# abstract sculpture · 抽象雕塑

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| ring | [skp](ring.skp) | [dwg](ring.dwg) | [dxf](ring.dxf) | [glb](ring.glb) | 1728 × 840 × 2033 | 410 | 35 KB |
| twist | [skp](twist.skp) | [dwg](twist.dwg) | [dxf](twist.dxf) | [glb](twist.glb) | 840 × 840 × 2000 | 338 | 23 KB |
| stones | [skp](stones.skp) | [dwg](stones.dwg) | [dxf](stones.dxf) | [glb](stones.glb) | 954 × 954 × 2000 | 638 | 136 KB |
| knot | [skp](knot.skp) | [dwg](knot.dwg) | [dxf](knot.dxf) | [glb](knot.glb) | 1651 × 840 × 1780 | 2,042 | 160 KB |

```
python -m exkit build sculpture-abstract form=ring height=2000 steps=12 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `form` | ring | ring · twist · stack · knot | form · 造型 |
| `height` | 2000 | 200–8000 | height · 高 |
| `steps` | 12 | 3–40 | steps · 段数 |
| `base` | true | true · false | base · 底座 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Original generated forms.
