![curtain](../../drawings/curtain.svg)

# curtain · 窗帘

lounge · hotel · home · 休息区 · 酒店 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| closed | [skp](closed.skp) | [dwg](closed.dwg) | [dxf](closed.dxf) | [glb](closed.glb) | 2200 × 104 × 2736 | 438 | 105 KB |
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) | 2200 × 104 × 2736 | 438 | 106 KB |
| stage | [skp](stage.skp) | [dwg](stage.dwg) | [dxf](stage.dxf) | [glb](stage.glb) | 8200 × 164 × 5036 | 1,654 | 98 KB |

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
