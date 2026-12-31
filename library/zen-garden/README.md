![courtyard garden set](../../drawings/zen-garden.svg)

# courtyard garden set · 庭院小品

ready to place as a group · 整组摆放

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| courtyard | [skp](courtyard.skp) | [dwg](courtyard.dwg) | [dxf](courtyard.dxf) | [glb](courtyard.glb) | 3600 × 2217 × 2607 | 12,816 | 2570 KB |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) | 6000 × 1674 × 2002 | 14,049 | 2578 KB |
| rocks-only | [skp](rocks-only.skp) | [dwg](rocks-only.dwg) | [dxf](rocks-only.dxf) | [glb](rocks-only.glb) | 3600 × 2000 × 1753 | 10,182 | 2400 KB |

```
python -m exkit build zen-garden length=3600 width=2000 bamboo=7 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 3600 | 1500–10000 | length · 长 |
| `width` | 2000 | 900–6000 | width · 宽 |
| `bamboo` | 7 | 0–20 | bamboo culms · 竹竿数 |
| `lantern` | true | true · false | stone lantern · 石灯笼 |
| `stones` | 4 | 0–9 | stepping stones · 汀步数 |
| `seed` | 3 | 0–9999 | random seed · 随机种子 |

Fixed: Rock, lantern, moss and bamboo are placed by proportion and scale with the bed.
