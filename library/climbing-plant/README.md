![climbing plant on trellis](../../drawings/climbing-plant.svg)

# climbing plant on trellis · 爬藤墙

lobby · courtyard · lounge · 大堂 · 庭院 · 休息区

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| trellis | [skp](trellis.skp) | [dwg](trellis.dwg) | [dxf](trellis.dxf) | [glb](trellis.glb) | 1800 × 320 × 2000 | 4,064 | 196 KB |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) | 4000 × 320 × 2000 | 8,003 | 281 KB |
| ground | [skp](ground.skp) | [dwg](ground.dwg) | [dxf](ground.dxf) | [glb](ground.glb) | 1750 × 145 × 2000 | 4,092 | 147 KB |
| timber | [skp](timber.skp) | [dwg](timber.dwg) | [dxf](timber.dxf) | [glb](timber.glb) | 1800 × 320 × 2000 | 3,874 | 284 KB |

```
python -m exkit build climbing-plant width=1800 height=2000 leaves=160 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 1800 | 400–8000 | width · 宽 |
| `height` | 2000 | 500–5000 | height · 高 |
| `leaves` | 160 | 20–600 | leaves · 叶片数 |
| `mesh` | 200 | 80–500 | trellis mesh · 网格 |
| `box` | true | true · false | planter box · 花箱 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | metal_black | #rrggbb or a name | trellis · 网架 |

Fixed: Leaves repeat in three sizes and thin out towards the edges.
