![steam locomotive](../../drawings/steam-train.svg)

# steam locomotive · 蒸汽火车头

industry museum · square · 工业博物馆 · 广场

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| engine | [skp](engine.skp) | [dwg](engine.dwg) | [dxf](engine.dxf) | [glb](engine.glb) | 8820 × 2800 × 3730 | 6,573 | 221 KB |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) | 2646 × 840 × 1119 | 6,573 | 220 KB |
| five | [skp](five.skp) | [dwg](five.dwg) | [dxf](five.dxf) | [glb](five.glb) | 12128 × 3850 × 5129 | 8,665 | 223 KB |
| no-rails | [skp](no-rails.skp) | [dwg](no-rails.dwg) | [dxf](no-rails.dxf) | [glb](no-rails.glb) | 8000 × 2800 × 3610 | 6,183 | 159 KB |

```
python -m exkit build steam-train length=8000 drivers=3 rails=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 8000 | 1500–14000 | length · 车长 |
| `drivers` | 3 | 2–5 | driving axles · 动轮对数 |
| `rails` | true | true · false | rails · 轨道 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |
| `accent` | red | #rrggbb or a name | wheels · 轮 |

Fixed: Generic engine, not a scale model of a real class.
