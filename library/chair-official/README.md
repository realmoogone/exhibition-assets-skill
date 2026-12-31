![chinese official chair](../../drawings/chair-official.svg)

# chinese official chair · 官帽椅

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| yoke | [skp](yoke.skp) | [dwg](yoke.dwg) | [dxf](yoke.dxf) | [glb](yoke.glb) | 668 × 540 × 1094 | 1,392 | 236 KB |
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) | 652 × 497 × 915 | 1,155 | 218 KB |
| side | [skp](side.skp) | [dwg](side.dwg) | [dxf](side.dxf) | [glb](side.glb) | 518 × 540 × 1094 | 984 | 179 KB |
| cushion | [skp](cushion.skp) | [dwg](cushion.dwg) | [dxf](cushion.dxf) | [glb](cushion.glb) | 668 × 540 × 1094 | 1,586 | 328 KB |

```
python -m exkit build chair-official width=600 depth=480 seat=480 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 600 | 450–800 | width · 宽 |
| `depth` | 480 | 380–650 | depth · 深 |
| `seat` | 480 | 380–560 | seat height · 座高 |
| `back` | 600 | 250–850 | back height · 靠背高 |
| `type` | yoke | yoke · round · side | form · 形制：官帽、圈椅、靠背椅 |
| `cushion` | false | true · false | cushion · 坐垫 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Joinery is simplified; seat frame 40 mm.
