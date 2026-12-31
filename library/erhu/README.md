![erhu fiddle](../../drawings/erhu.svg)

# erhu fiddle · 二胡

music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| hexagon | [skp](hexagon.skp) | [dwg](hexagon.dwg) | [dxf](hexagon.dxf) | [glb](hexagon.glb) | 755 × 218 × 862 | 2,097 | 346 KB |
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) | 755 × 218 × 862 | 2,424 | 381 KB |
| loose | [skp](loose.skp) | [dwg](loose.dwg) | [dxf](loose.dxf) | [glb](loose.glb) | 90 × 187 × 831 | 1,665 | 286 KB |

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

Fixed: Snakeskin front, lattice back, curved head, two ribbed pegs and two strings; the bow is strung between them.
