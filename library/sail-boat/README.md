![sailing boat](../../drawings/sail-boat.svg)

# sailing boat · 帆船

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single-mast | [skp](single-mast.skp) | [dwg](single-mast.dwg) | [dxf](single-mast.dxf) | [glb](single-mast.glb) | 3545 × 960 × 3330 | 1,074 | 237 KB |
| two-mast | [skp](two-mast.skp) | [dwg](two-mast.dwg) | [dxf](two-mast.dxf) | [glb](two-mast.glb) | 7089 × 1920 × 6660 | 1,574 | 281 KB |
| desk-model | [skp](desk-model.skp) | [dwg](desk-model.dwg) | [dxf](desk-model.dxf) | [glb](desk-model.glb) | 709 × 192 × 666 | 948 | 176 KB |
| bare | [skp](bare.skp) | [dwg](bare.dwg) | [dxf](bare.dxf) | [glb](bare.glb) | 3545 × 779 × 3330 | 754 | 207 KB |

```
python -m exkit build sail-boat length=3000 sails=true masts=1 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 3000 | 200–12000 | hull length · 船长 |
| `sails` | true | true · false | sails · 船帆 |
| `masts` | 1 | 1–2 | masts · 桅杆数 |
| `stand` | true | true · false | stand · 支架 |
| `material` | wood_dark | #rrggbb or a name | hull · 船身 |
| `sail` | paper | #rrggbb or a name | sail · 帆 |

Fixed: Hull, mast and rigging keep their proportions.
