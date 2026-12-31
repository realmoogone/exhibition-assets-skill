![carved brick doorway](../../drawings/brick-gate.svg)

# carved brick doorway · 砖雕门头

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| suzhou | [skp](suzhou.skp) | [dwg](suzhou.dwg) | [dxf](suzhou.dxf) | [glb](suzhou.glb) | 3731 × 2332 × 4836 | 6,811 | 402 KB |
| stepped | [skp](stepped.skp) | [dwg](stepped.dwg) | [dxf](stepped.dxf) | [glb](stepped.glb) | 3040 × 1371 × 4722 | 6,272 | 291 KB |
| with-walls | [skp](with-walls.skp) | [dwg](with-walls.dwg) | [dxf](with-walls.dxf) | [glb](with-walls.glb) | 7656 × 2332 × 4836 | 8,453 | 420 KB |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) | 3060 × 1120 × 3530 | 1,004 | 163 KB |
| red | [skp](red.skp) | [dwg](red.dwg) | [dxf](red.dxf) | [glb](red.glb) | 4344 × 2332 × 5236 | 7,019 | 348 KB |

```
python -m exkit build brick-gate opening=1600 height=2500 pier=520 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `opening` | 1600 | 900–4000 | opening width · 门洞宽 |
| `height` | 2500 | 1900–4500 | opening height · 门洞高 |
| `pier` | 520 | 240–1200 | pier width · 砖垛宽 |
| `depth` | 700 | 300–1600 | depth · 墙厚 |
| `cap` | roof | roof · stepped · flat | top · 顶：瓦檐、马头、平 |
| `steps` | 3 | 0–7 | steps · 踏步数 |
| `lanterns` | true | true · false | lanterns · 灯笼 |
| `drums` | true | true · false | drum stones · 抱鼓石 |
| `walls` | 0 | 0–6000 | side wall length · 两侧墙长 |
| `material` | grey | #rrggbb or a name | brick · 砖 |
| `door` | wood_dark | #rrggbb or a name | door · 门 |

Fixed: Brick piers, lintel courses and roof keep fixed proportions; door follows the opening.
