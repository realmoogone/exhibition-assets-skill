![bicycle](../../drawings/bicycle.svg)

# bicycle · 自行车

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| classic | [skp](classic.skp) | [dwg](classic.dwg) | [dxf](classic.dxf) | [glb](classic.glb) |
| basket | [skp](basket.skp) | [dwg](basket.dwg) | [dxf](basket.dxf) | [glb](basket.glb) |
| bare | [skp](bare.skp) | [dwg](bare.dwg) | [dxf](bare.dxf) | [glb](bare.glb) |

```
python -m exkit build bicycle length=1750 spokes=20 basket=false -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1750 | 600–3000 | overall length · 全长 |
| `spokes` | 20 | 8–40 | spokes · 辐条数 |
| `basket` | false | true · false | basket · 车筐 |
| `rack` | true | true · false | rear rack · 后座 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Wheel size and frame scale together; faces left.
