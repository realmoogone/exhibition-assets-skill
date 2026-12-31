![gong](../../drawings/gong.svg)

# gong · 锣

music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) | 1192 × 500 × 1339 | 3,236 | 368 KB |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) | 1692 × 500 × 1739 | 3,268 | 370 KB |

```
python -m exkit build gong diameter=600 clearance=450 frame=60 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 600 | 200–1500 | diameter · 直径 |
| `clearance` | 450 | 100–1200 | clearance · 离地 |
| `frame` | 60 | 30–120 | frame size · 架料 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |
| `metal` | brass | #rrggbb or a name | gong · 锣面 |

Fixed: Dished bronze face with a raised boss, hung on two cords; beater on the post.
