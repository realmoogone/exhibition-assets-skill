![pipa lute](../../drawings/pipa.svg)

# pipa lute · 琵琶

music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| display | [skp](display.skp) | [dwg](display.dwg) | [dxf](display.dxf) | [glb](display.glb) | 340 × 260 × 1071 | 2,334 | 517 KB |
| loose | [skp](loose.skp) | [dwg](loose.dwg) | [dxf](loose.dxf) | [glb](loose.glb) | 308 × 115 × 996 | 2,116 | 432 KB |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) | 748 × 572 × 2356 | 2,346 | 518 KB |

```
python -m exkit build pipa height=1000 frets=12 stand=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1000 | 400–2500 | instrument length · 琴长 |
| `frets` | 12 | 0–24 | frets · 品数 |
| `stand` | true | true · false | stand · 琴架 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Bowl back, flat soundboard, wedge frets on the neck; four strings and pegs; stands in a forked stand.
