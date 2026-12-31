![tea table set](../../drawings/tea-room.svg)

# tea table set · 茶席

ready to place as a group · 整组摆放

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| set | [skp](set.skp) | [dwg](set.dwg) | [dxf](set.dxf) | [glb](set.glb) | 1800 × 1620 × 1432 | 9,145 | 939 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 1800 × 1780 × 1062 | 6,854 | 682 KB |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) | 3200 × 1620 × 1432 | 10,678 | 939 KB |
| bare | [skp](bare.skp) | [dwg](bare.dwg) | [dxf](bare.dxf) | [glb](bare.glb) | 1800 × 1620 × 730 | 3,393 | 428 KB |

```
python -m exkit build tea-room length=1800 seats=4 low=false -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1800 | 1200–3600 | table length · 桌长 |
| `seats` | 4 | 1–8 | seats · 座位数 |
| `low` | false | true · false | low seating · 榻榻米低席 |
| `ware` | true | true · false | tea ware · 茶具 |
| `branch` | true | true · false | vase · 插花 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Table, seats and tea ware scale together.
