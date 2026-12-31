![dining chair](../../drawings/chair-dining.svg)

# dining chair · 餐椅

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| panel | [skp](panel.skp) | [dwg](panel.dwg) | [dxf](panel.dxf) | [glb](panel.glb) | 480 × 549 × 820 | 482 | 178 KB |
| arm | [skp](arm.skp) | [dwg](arm.dwg) | [dxf](arm.dxf) | [glb](arm.glb) | 560 × 561 × 820 | 586 | 190 KB |
| slat-high | [skp](slat-high.skp) | [dwg](slat-high.dwg) | [dxf](slat-high.dxf) | [glb](slat-high.glb) | 480 × 578 × 1000 | 638 | 189 KB |
| ladder | [skp](ladder.skp) | [dwg](ladder.dwg) | [dxf](ladder.dxf) | [glb](ladder.glb) | 480 × 562 × 900 | 366 | 109 KB |

```
python -m exkit build chair-dining width=480 depth=500 seat_height=450 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 480 | 380–700 | width · 宽 |
| `depth` | 500 | 400–700 | depth · 深 |
| `seat_height` | 450 | 380–520 | seat height · 座高 |
| `height` | 820 | 650–1200 | overall height · 总高 |
| `back` | panel | panel · slats · ladder · upholstered | back style · 靠背样式 |
| `arms` | false | true · false | armrests · 扶手 |
| `cushion` | true | true · false | seat pad · 坐垫 |
| `material` | wood | #rrggbb or a name | material · 材质 |
| `fabric` | fabric | #rrggbb or a name | upholstery · 布料 |

Fixed: Raked back, tapered legs, generic joinery. Not based on any named design.
