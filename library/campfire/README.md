![campfire](../../drawings/campfire.svg)

# campfire · 篝火

courtyard · square · park · 庭院 · 广场 · 公园

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| fire | [skp](fire.skp) | [dwg](fire.dwg) | [dxf](fire.dxf) | [glb](fire.glb) | 968 × 973 × 621 | 2,414 | 376 KB |
| cold | [skp](cold.skp) | [dwg](cold.dwg) | [dxf](cold.dxf) | [glb](cold.glb) | 968 × 973 × 353 | 1,112 | 270 KB |
| kettle | [skp](kettle.skp) | [dwg](kettle.dwg) | [dxf](kettle.dxf) | [glb](kettle.glb) | 968 × 1002 × 1176 | 2,930 | 493 KB |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) | 2024 × 2070 × 1380 | 3,171 | 489 KB |

```
python -m exkit build campfire diameter=900 logs=8 stones=12 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 900 | 300–3000 | diameter · 直径 |
| `logs` | 8 | 3–20 | logs · 木柴数 |
| `stones` | 12 | 0–30 | ring stones · 石头数 |
| `flame` | true | true · false | flame · 火焰 |
| `kettle` | false | true · false | hanging pot · 吊锅 |

Fixed: Logs lean on one centre.
