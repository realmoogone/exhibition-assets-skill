![campfire](../../drawings/campfire.svg)

# campfire · 篝火

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| fire | [skp](fire.skp) | [dwg](fire.dwg) | [dxf](fire.dxf) | [glb](fire.glb) |
| cold | [skp](cold.skp) | [dwg](cold.dwg) | [dxf](cold.dxf) | [glb](cold.glb) |
| kettle | [skp](kettle.skp) | [dwg](kettle.dwg) | [dxf](kettle.dxf) | [glb](kettle.glb) |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) |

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
