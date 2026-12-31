![anchor](../../drawings/anchor.svg)

# anchor · 船锚

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| anchor | [skp](anchor.skp) | [dwg](anchor.dwg) | [dxf](anchor.dxf) | [glb](anchor.glb) | 1088 × 1058 × 1564 | 928 | 123 KB |
| chain | [skp](chain.skp) | [dwg](chain.dwg) | [dxf](chain.dxf) | [glb](chain.glb) | 1384 × 1058 × 1564 | 2,464 | 156 KB |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) | 290 × 282 × 417 | 884 | 120 KB |
| loose | [skp](loose.skp) | [dwg](loose.dwg) | [dxf](loose.dxf) | [glb](loose.glb) | 1088 × 1058 × 1471 | 876 | 65 KB |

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
