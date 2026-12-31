![satellite](../../drawings/satellite.svg)

# satellite · 卫星

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| display | [skp](display.skp) | [dwg](display.dwg) | [dxf](display.dxf) | [glb](display.glb) |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) |
| no-dish | [skp](no-dish.skp) | [dwg](no-dish.dwg) | [dxf](no-dish.dxf) | [glb](no-dish.glb) |

```
python -m exkit build satellite size=800 panels=3 dish=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `size` | 800 | 200–3000 | body size · 星体边长 |
| `panels` | 3 | 1–6 | panels per side · 单侧帆板数 |
| `dish` | true | true · false | dish antenna · 天线 |
| `height` | 1600 | 0–6000 | centre height · 离地高 |
| `stand` | true | true · false | stand · 支架 |

Fixed: Generic form; panels mirror each other.
