![vintage suitcase](../../drawings/suitcase.svg)

# vintage suitcase · 皮箱

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| upright | [skp](upright.skp) | [dwg](upright.dwg) | [dxf](upright.dxf) | [glb](upright.glb) |
| stack | [skp](stack.skp) | [dwg](stack.dwg) | [dxf](stack.dxf) | [glb](stack.glb) |
| trunk | [skp](trunk.skp) | [dwg](trunk.dwg) | [dxf](trunk.dxf) | [glb](trunk.glb) |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) |

```
python -m exkit build suitcase width=650 height=450 depth=200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 650 | 200–1500 | width · 宽 |
| `height` | 450 | 150–1000 | height · 高 |
| `depth` | 200 | 80–600 | depth · 厚 |
| `stack` | 1 | 1–5 | stacked cases · 叠放数 |
| `straps` | true | true · false | straps · 皮带 |
| `material` | leather | #rrggbb or a name | material · 材质 |

Fixed: Corners, straps and lock follow the case.
