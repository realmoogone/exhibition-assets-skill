![pipa lute](../../drawings/pipa.svg)

# pipa lute · 琵琶

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| display | [skp](display.skp) | [dwg](display.dwg) | [dxf](display.dxf) | [glb](display.glb) |
| loose | [skp](loose.skp) | [dwg](loose.dwg) | [dxf](loose.dxf) | [glb](loose.glb) |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) |

```
python -m exkit build pipa height=1000 frets=12 stand=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1000 | 400–2500 | instrument length · 琴长 |
| `frets` | 12 | 0–24 | frets · 品数 |
| `stand` | true | true · false | stand · 琴架 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Pear outline; four strings; stands upright on its stand.
