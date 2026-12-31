![mouth organ](../../drawings/lusheng.svg)

# mouth organ · 芦笙

music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| display | [skp](display.skp) | [dwg](display.dwg) | [dxf](display.dxf) | [glb](display.glb) | 705 × 390 × 1701 | 938 | 176 KB |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) | 1645 × 910 × 4035 | 1,266 | 212 KB |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) | 282 × 156 × 680 | 772 | 161 KB |

```
python -m exkit build lusheng height=1500 pipes=6 stand=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1500 | 300–4000 | height · 高 |
| `pipes` | 6 | 4–10 | pipes · 管数 |
| `stand` | true | true · false | stand · 支架 |
| `material` | bamboo | #rrggbb or a name | material · 材质 |

Fixed: Pipes fan out from one wind chest.
