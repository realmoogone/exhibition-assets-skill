![barrel drum](../../drawings/drum.svg)

# barrel drum · 大鼓

music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| trestle | [skp](trestle.skp) | [dwg](trestle.dwg) | [dxf](trestle.dxf) | [glb](trestle.glb) | 1055 × 930 × 1582 | 10,020 | 639 KB |
| red | [skp](red.skp) | [dwg](red.dwg) | [dxf](red.dxf) | [glb](red.glb) | 1055 × 930 × 1582 | 10,020 | 530 KB |
| war-drum | [skp](war-drum.skp) | [dwg](war-drum.dwg) | [dxf](war-drum.dxf) | [glb](war-drum.glb) | 1655 × 1310 × 2380 | 15,260 | 732 KB |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) | 1138 × 1110 × 1407 | 7,900 | 589 KB |
| on-chocks | [skp](on-chocks.skp) | [dwg](on-chocks.dwg) | [dxf](on-chocks.dxf) | [glb](on-chocks.glb) | 1165 × 710 × 1140 | 11,662 | 517 KB |

```
python -m exkit build drum diameter=710 depth=920 clearance=730 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 710 | 250–2000 | head diameter · 鼓面直径 |
| `depth` | 920 | 250–2400 | body depth · 鼓身长 |
| `clearance` | 730 | 0–1600 | clearance under the drum · 鼓腹离地高 |
| `stand` | trestle | trestle · chocks | trestle or floor chocks · 鼓架：交叉架、垫木 |
| `belly` | 120 | 100–145 | belly width in percent of the head · 鼓腹比例（%） |
| `nails` | 0 | 0–80 | nails per row, 0 for automatic · 每圈鼓钉数，0 为自动 |
| `rings` | true | true · false | ring handles · 拉环 |
| `material` | wood_red | #rrggbb or a name | body · 鼓身 |
| `stand_material` | wood_dark | #rrggbb or a name | stand · 鼓架 |

Fixed: Coopered body, hide pulled down between the nails, half-lapped trestles with wedged tenons. Nails, joints and rings keep their size.
