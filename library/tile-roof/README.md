![tiled roof](../../drawings/tile-roof.svg)

# tiled roof · 瓦屋顶

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| gable | [skp](gable.skp) | [dwg](gable.dwg) | [dxf](gable.dxf) | [glb](gable.glb) | 3204 × 1662 × 851 | 952 | 55 KB |
| eave | [skp](eave.skp) | [dwg](eave.dwg) | [dxf](eave.dxf) | [glb](eave.glb) | 3204 × 947 × 1002 | 848 | 116 KB |
| wall-coping | [skp](wall-coping.skp) | [dwg](wall-coping.dwg) | [dxf](wall-coping.dxf) | [glb](wall-coping.glb) | 3204 × 662 × 563 | 1,144 | 55 KB |

```
python -m exkit build tile-roof length=3000 span=1600 pitch=30 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 3000 | 400–12000 | length · 长 |
| `span` | 1600 | 400–8000 | span · 进深 |
| `pitch` | 30 | 10–50 | pitch in degrees · 坡度（度） |
| `style` | gable | gable · shed | form: gable or shed · 形式：双坡、单坡 |
| `tile` | 200 | 100–400 | tile row spacing · 瓦垄间距 |
| `overhang` | 0 | 0–800 | rafter overhang · 椽头挑出 |
| `ridge_ends` | true | true · false | upturned ridge ends · 脊端起翘 |
| `material` | tile | #rrggbb or a name | material · 材质 |

Fixed: Round tile ridges at an even pitch.
