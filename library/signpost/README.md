![fingerpost](../../drawings/signpost.svg)

# fingerpost · 指路牌

lobby · corridor · outdoor · 序厅 · 走廊 · 室外

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| rustic | [skp](rustic.skp) | [dwg](rustic.dwg) | [dxf](rustic.dxf) | [glb](rustic.glb) | 1600 × 1145 × 2640 | 294 | 162 KB |
| modern | [skp](modern.skp) | [dwg](modern.dwg) | [dxf](modern.dxf) | [glb](modern.glb) | 1600 × 152 × 2640 | 294 | 23 KB |

```
python -m exkit build signpost height=2600 arms=4 arm_length=800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 2600 | 1500–4000 | height · 高 |
| `arms` | 4 | 1–10 | arms · 牌数 |
| `arm_length` | 800 | 300–1500 | arm length · 牌长 |
| `arm_height` | 150 | 80–300 | arm height · 牌高 |
| `spread` | 40 | 0–90 | fan angle in degrees · 展开角（度） |
| `post` | wood_dark | #rrggbb or a name | post · 立柱 |
| `arm` | wood | #rrggbb or a name | arms · 牌 |

Fixed: Arrow-shaped arms.
