![wooden barrel](../../drawings/barrel.svg)

# wooden barrel · 木桶

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| standing | [skp](standing.skp) | [dwg](standing.dwg) | [dxf](standing.dxf) | [glb](standing.glb) |
| lying | [skp](lying.skp) | [dwg](lying.dwg) | [dxf](lying.dxf) | [glb](lying.glb) |
| bucket | [skp](bucket.skp) | [dwg](bucket.dwg) | [dxf](bucket.dxf) | [glb](bucket.glb) |

```
python -m exkit build barrel diameter=600 height=850 bulge=16 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 600 | 200–1500 | belly diameter · 最大直径 |
| `height` | 850 | 200–2000 | height · 高 |
| `bulge` | 16 | 0–35 | bulge percent · 鼓肚百分比 |
| `hoops` | 4 | 2–8 | hoops · 箍数 |
| `lying` | false | true · false | lying on a cradle · 横放带托架 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Staves with iron hoops.
