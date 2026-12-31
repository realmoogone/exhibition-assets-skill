![abstract sculpture](../../drawings/sculpture-abstract.svg)

# abstract sculpture · 抽象雕塑

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| ring | [skp](ring.skp) | [dwg](ring.dwg) | [dxf](ring.dxf) | [glb](ring.glb) |
| twist | [skp](twist.skp) | [dwg](twist.dwg) | [dxf](twist.dxf) | [glb](twist.glb) |
| stones | [skp](stones.skp) | [dwg](stones.dwg) | [dxf](stones.dxf) | [glb](stones.glb) |
| knot | [skp](knot.skp) | [dwg](knot.dwg) | [dxf](knot.dxf) | [glb](knot.glb) |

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
