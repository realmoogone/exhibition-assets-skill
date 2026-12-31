![hipped roof](../../drawings/hip-roof.svg)

# hipped roof · 歇山 / 庑殿屋顶

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| hall | [skp](hall.skp) | [dwg](hall.dwg) | [dxf](hall.dxf) | [glb](hall.glb) | 5244 × 3840 × 2172 | 2,237 | 165 KB |
| square | [skp](square.skp) | [dwg](square.dwg) | [dxf](square.dxf) | [glb](square.glb) | 3809 × 3833 × 2184 | 1,953 | 173 KB |
| flat-eaves | [skp](flat-eaves.skp) | [dwg](flat-eaves.dwg) | [dxf](flat-eaves.dxf) | [glb](flat-eaves.glb) | 5212 × 3809 × 2172 | 2,032 | 132 KB |
| golden | [skp](golden.skp) | [dwg](golden.dwg) | [dxf](golden.dxf) | [glb](golden.glb) | 5244 × 3840 × 2172 | 2,257 | 80 KB |

```
python -m exkit build hip-roof length=5000 depth=3600 rise=1500 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 5000 | 1200–20000 | length · 长 |
| `depth` | 3600 | 1200–12000 | depth · 进深 |
| `rise` | 1500 | 300–6000 | rise · 举高 |
| `lift` | 420 | 0–1500 | corner lift · 翼角起翘 |
| `tile` | 260 | 140–800 | tile row spacing · 瓦垄间距 |
| `ridge` | true | true · false | ridge ends · 正脊吻兽 |
| `material` | tile | #rrggbb or a name | material · 材质 |

Fixed: Slopes sag and corners lift; tile rows run straight down each slope.
