![flowers in a vase](../../drawings/bouquet.svg)

# flowers in a vase · 花束瓶花

lobby · courtyard · lounge · 大堂 · 庭院 · 休息区

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| lilies | [skp](lilies.skp) | [dwg](lilies.dwg) | [dxf](lilies.dxf) | [glb](lilies.glb) | 288 × 309 × 520 | 1,738 | 187 KB |
| white-round | [skp](white-round.skp) | [dwg](white-round.dwg) | [dxf](white-round.dxf) | [glb](white-round.glb) | 254 × 284 × 520 | 2,050 | 157 KB |
| tulips | [skp](tulips.skp) | [dwg](tulips.dwg) | [dxf](tulips.dxf) | [glb](tulips.glb) | 256 × 262 × 520 | 1,630 | 131 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 104 × 110 × 520 | 520 | 93 KB |

```
python -m exkit build bouquet height=520 stems=9 flower=lily -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 520 | 150–1500 | overall height · 总高 |
| `stems` | 9 | 1–25 | stems · 枝数 |
| `flower` | lily | lily · round · tulip | flower · 花形 |
| `vase` | cylinder | cylinder · bowl · bottle | vase · 花器 |
| `bloom` | #e8b33a | #rrggbb or a name | flower colour · 花色 |
| `material` | glass | #rrggbb or a name | vase · 花器 |

Fixed: Stems fan evenly from the neck; petals repeat.
