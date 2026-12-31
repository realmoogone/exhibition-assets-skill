![anchor](../../drawings/anchor.svg)

# anchor · 船锚

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| anchor | [skp](anchor.skp) | [dwg](anchor.dwg) | [dxf](anchor.dxf) | [glb](anchor.glb) |
| chain | [skp](chain.skp) | [dwg](chain.dwg) | [dxf](chain.dxf) | [glb](chain.glb) |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) |
| loose | [skp](loose.skp) | [dwg](loose.dwg) | [dxf](loose.dxf) | [glb](loose.glb) |

```
python -m exkit build anchor height=1500 stand=true chain=0 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1500 | 200–5000 | height · 高 |
| `stand` | true | true · false | stand · 支座 |
| `chain` | 0 | 0–12 | chain links · 锚链节数 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Stock turns across the arms as on a real anchor.
