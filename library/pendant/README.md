![pendant light](../../drawings/pendant.svg)

# pendant light · 吊灯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| dome | [skp](dome.skp) | [dwg](dome.dwg) | [dxf](dome.dxf) | [glb](dome.glb) |
| cone-row | [skp](cone-row.skp) | [dwg](cone-row.dwg) | [dxf](cone-row.dxf) | [glb](cone-row.glb) |
| globe | [skp](globe.skp) | [dwg](globe.dwg) | [dxf](globe.dxf) | [glb](globe.glb) |
| woven | [skp](woven.skp) | [dwg](woven.dwg) | [dxf](woven.dxf) | [glb](woven.glb) |
| cylinder | [skp](cylinder.skp) | [dwg](cylinder.dwg) | [dxf](cylinder.dxf) | [glb](cylinder.glb) |
| bell | [skp](bell.skp) | [dwg](bell.dwg) | [dxf](bell.dxf) | [glb](bell.glb) |

```
python -m exkit build pendant shade=dome diameter=400 height=250 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `shade` | dome | dome · cone · globe · cylinder · bell · woven | shade · 灯罩 |
| `diameter` | 400 | 80–2000 | diameter · 直径 |
| `height` | 250 | 60–1500 | shade height · 罩高 |
| `drop` | 1000 | 200–6000 | overall drop · 总吊高 |
| `count` | 1 | 1–20 | lights · 盏数 |
| `spacing` | 700 | 150–3000 | spacing · 间距 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Shade is turned round one axis.
