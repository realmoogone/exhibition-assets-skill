![fire hose cabinet](../../drawings/fire-cabinet.svg)

# fire hose cabinet · 消防箱

lobby · multi-storey hall · 大堂 · 多层展厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| hose | [skp](hose.skp) | [dwg](hose.dwg) | [dxf](hose.dxf) | [glb](hose.glb) | 700 × 236 × 1000 | 632 | 38 KB |
| tall | [skp](tall.skp) | [dwg](tall.dwg) | [dxf](tall.dxf) | [glb](tall.glb) | 700 × 236 × 1800 | 632 | 39 KB |
| solid | [skp](solid.skp) | [dwg](solid.dwg) | [dxf](solid.dxf) | [glb](solid.glb) | 700 × 236 × 1000 | 652 | 39 KB |

```
python -m exkit build fire-cabinet width=700 height=1000 depth=200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 700 | 400–1200 | width · 宽 |
| `height` | 1000 | 500–1900 | height · 高 |
| `depth` | 200 | 120–400 | depth · 厚 |
| `bottom` | 700 | 0–1500 | height of underside · 底边离地 |
| `glass` | true | true · false | glass door · 玻璃门 |
| `extinguishers` | 2 | 0–3 | extinguishers · 灭火器 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: Blank door; add your local signs.
