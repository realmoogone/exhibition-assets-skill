![school of koi](../../drawings/koi.svg)

# school of koi · 锦鲤

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| school | [skp](school.skp) | [dwg](school.dwg) | [dxf](school.dxf) | [glb](school.glb) | 1514 × 1376 × 165 | 1,300 | 65 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 238 × 630 × 165 | 260 | 25 KB |
| wall-of-fish | [skp](wall-of-fish.skp) | [dwg](wall-of-fish.dwg) | [dxf](wall-of-fish.dxf) | [glb](wall-of-fish.glb) | 3205 × 3408 × 165 | 4,160 | 80 KB |
| flying | [skp](flying.skp) | [dwg](flying.dwg) | [dxf](flying.dxf) | [glb](flying.glb) | 2305 × 2372 × 585 | 2,340 | 76 KB |

```
python -m exkit build koi length=600 count=5 spread=1600 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 600 | 100–2500 | fish length · 鱼长 |
| `count` | 5 | 1–24 | count · 数量 |
| `spread` | 1600 | 200–8000 | spread diameter · 散布直径 |
| `height` | 0 | 0–4000 | height above floor · 离地高 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: One low-poly fish in three bends, repeated around a loose ring.
