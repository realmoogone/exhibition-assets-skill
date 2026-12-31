![erhu fiddle](../../drawings/erhu.svg)

# erhu fiddle · 二胡

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| hexagon | [skp](hexagon.skp) | [dwg](hexagon.dwg) | [dxf](hexagon.dxf) | [glb](hexagon.glb) |
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) |
| loose | [skp](loose.skp) | [dwg](loose.dwg) | [dxf](loose.dxf) | [glb](loose.glb) |

```
python -m exkit build erhu height=820 bow=true base=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 820 | 400–2000 | height · 高 |
| `bow` | true | true · false | bow · 琴弓 |
| `base` | true | true · false | display base · 展示座 |
| `box` | hexagon | hexagon · round | sound box · 琴筒 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Two strings; bow rests on the sound box.
