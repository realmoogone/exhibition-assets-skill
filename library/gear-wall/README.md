![meshing gear wall](../../drawings/gear-wall.svg)

# meshing gear wall · 齿轮墙

ready to place as a group · 整组摆放

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| wall | [skp](wall.skp) | [dwg](wall.dwg) | [dxf](wall.dxf) | [glb](wall.glb) | 3000 × 99 × 1800 | 9,256 | 647 KB |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) | 1200 × 50 × 900 | 6,759 | 475 KB |
| dark | [skp](dark.skp) | [dwg](dark.dwg) | [dxf](dark.dxf) | [glb](dark.glb) | 3000 × 99 × 1800 | 9,034 | 476 KB |
| dense | [skp](dense.skp) | [dwg](dense.dwg) | [dxf](dense.dxf) | [glb](dense.glb) | 3600 × 99 × 1800 | 15,097 | 792 KB |

```
python -m exkit build gear-wall length=3000 height=1800 module=26 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 3000 | 800–10000 | length · 长 |
| `height` | 1800 | 600–4000 | height · 高 |
| `module` | 26 | 8–60 | tooth module · 模数 |
| `depth` | 60 | 15–300 | thickness · 厚 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | metal | #rrggbb or a name | material · 材质 |
| `accent` | brass | #rrggbb or a name | accent · 点缀 |

Fixed: Pitch circles touch and teeth interlock; every gear shares one tooth size.
