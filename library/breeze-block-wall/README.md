![breeze block wall](../../drawings/breeze-block-wall.svg)

# breeze block wall · 镂空砖墙

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| circle | [skp](circle.skp) | [dwg](circle.dwg) | [dxf](circle.dxf) | [glb](circle.glb) |
| diamond | [skp](diamond.skp) | [dwg](diamond.dwg) | [dxf](diamond.dxf) | [glb](diamond.glb) |
| quarter | [skp](quarter.skp) | [dwg](quarter.dwg) | [dxf](quarter.dxf) | [glb](quarter.glb) |
| terracotta-cross | [skp](terracotta-cross.skp) | [dwg](terracotta-cross.dwg) | [dxf](terracotta-cross.dxf) | [glb](terracotta-cross.glb) |

```
python -m exkit build breeze-block-wall columns=10 rows=8 block=200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `columns` | 10 | 1–60 | columns · 列数 |
| `rows` | 8 | 1–30 | rows · 行数 |
| `block` | 200 | 100–400 | block size · 砖边长 |
| `depth` | 100 | 50–250 | depth · 厚 |
| `rim` | 22 | 8–60 | rim thickness · 边厚 |
| `pattern` | circle | circle · square · diamond · quarter · cross | pattern · 花型 |
| `material` | concrete | #rrggbb or a name | material · 材质 |

Fixed: One block repeated; joints 8 mm.
