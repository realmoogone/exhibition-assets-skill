![curtain](../../drawings/curtain.svg)

# curtain · 窗帘

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| closed | [skp](closed.skp) | [dwg](closed.dwg) | [dxf](closed.dxf) | [glb](closed.glb) |
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) |
| stage | [skp](stage.skp) | [dwg](stage.dwg) | [dxf](stage.dxf) | [glb](stage.glb) |

```
python -m exkit build curtain width=2000 height=2700 folds=12 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 2000 | 300–12000 | width · 宽 |
| `height` | 2700 | 600–8000 | height · 高 |
| `folds` | 12 | 2–80 | folds · 褶数 |
| `fold_depth` | 100 | 20–300 | fold depth · 褶深 |
| `opening` | 0 | 0–80 | percent open · 拉开百分比 |
| `rod` | true | true · false | rod · 帘杆 |
| `fabric` | fabric_warm | #rrggbb or a name | fabric · 布料 |

Fixed: Folds are an even sine wave.
