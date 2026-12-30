![wooden boat](../../drawings/boat.svg)

# wooden boat · 木船

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| canopy | [skp](canopy.skp) | [dwg](canopy.dwg) | [dxf](canopy.dxf) | [glb](canopy.glb) |
| rowing | [skp](rowing.skp) | [dwg](rowing.dwg) | [dxf](rowing.dxf) | [glb](rowing.glb) |
| fishing | [skp](fishing.skp) | [dwg](fishing.dwg) | [dxf](fishing.dxf) | [glb](fishing.glb) |

```
python -m exkit build boat length=5000 beam=1400 depth=550 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 5000 | 1500–15000 | length · 长 |
| `beam` | 1400 | 500–4000 | beam · 宽 |
| `depth` | 550 | 250–1800 | hull depth · 型深 |
| `sheer` | 350 | 0–1500 | sheer · 首尾起翘 |
| `canopy` | true | true · false | canopy · 船篷 |
| `thwarts` | 3 | 0–10 | thwarts · 横板数 |
| `mast` | 0 | 0–9000 | mast height, 0 for none · 桅高，0 为无 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Hull lines scale with length and beam.
