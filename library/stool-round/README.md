![round stool](../../drawings/stool-round.svg)

# round stool · 圆凳

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| four-leg | [skp](four-leg.skp) | [dwg](four-leg.dwg) | [dxf](four-leg.dxf) | [glb](four-leg.glb) | 360 × 360 × 450 | 765 | 157 KB |
| three-leg | [skp](three-leg.skp) | [dwg](three-leg.dwg) | [dxf](three-leg.dxf) | [glb](three-leg.glb) | 360 × 360 × 450 | 682 | 147 KB |
| soft | [skp](soft.skp) | [dwg](soft.dwg) | [dxf](soft.dxf) | [glb](soft.glb) | 400 × 400 × 450 | 765 | 211 KB |
| counter | [skp](counter.skp) | [dwg](counter.dwg) | [dxf](counter.dxf) | [glb](counter.glb) | 360 × 360 × 650 | 1,346 | 196 KB |

```
python -m exkit build stool-round diameter=360 height=450 legs=4 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 360 | 220–600 | diameter · 直径 |
| `height` | 450 | 250–800 | height · 高 |
| `legs` | 4 | 3–6 | number of legs · 腿数 |
| `splay` | 40 | 0–120 | leg splay · 腿外撇 |
| `ring` | false | true · false | foot ring · 脚踏圈 |
| `upholstered` | false | true · false | upholstered · 软包 |
| `material` | wood_light | #rrggbb or a name | material · 材质 |

Fixed: Splayed round legs.
