![exhibit unit](../../drawings/set-exhibit.svg)

# exhibit unit · 展示单元组合

ready to place as a group · 整组摆放

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| mixed | [skp](mixed.skp) | [dwg](mixed.dwg) | [dxf](mixed.dxf) | [glb](mixed.glb) | 4980 × 3575 × 3600 | 3,552 | 289 KB |
| paintings | [skp](paintings.skp) | [dwg](paintings.dwg) | [dxf](paintings.dxf) | [glb](paintings.glb) | 7380 × 2825 × 3600 | 4,580 | 212 KB |
| minimal | [skp](minimal.skp) | [dwg](minimal.dwg) | [dxf](minimal.dxf) | [glb](minimal.glb) | 3000 × 1457 × 3600 | 1,516 | 192 KB |

```
python -m exkit build set-exhibit length=4800 height=3200 frames=2 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 4800 | 2400–12000 | wall length · 墙长 |
| `height` | 3200 | 2400–5000 | wall height · 墙高 |
| `frames` | 2 | 0–8 | frames · 画框数 |
| `showcase` | true | true · false | showcase · 展柜 |
| `barrier` | true | true · false | barrier · 隔离线 |
| `bench` | true | true · false | bench · 长凳 |
| `lights` | true | true · false | track lights · 轨道灯 |
| `distance` | 900 | 500–2500 | barrier distance · 隔离距离 |

Fixed: Wall, showcase, barrier and label from the library, spaced for viewing.
