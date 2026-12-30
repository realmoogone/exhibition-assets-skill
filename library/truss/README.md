![box truss](../../drawings/truss.svg)

# box truss · 桁架

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| portal | [skp](portal.skp) | [dwg](portal.dwg) | [dxf](portal.dxf) | [glb](portal.glb) |
| booth | [skp](booth.skp) | [dwg](booth.dwg) | [dxf](booth.dxf) | [glb](booth.glb) |
| tower | [skp](tower.skp) | [dwg](tower.dwg) | [dxf](tower.dxf) | [glb](tower.glb) |
| beam | [skp](beam.skp) | [dwg](beam.dwg) | [dxf](beam.dxf) | [glb](beam.glb) |

```
python -m exkit build truss form=portal width=4000 depth=3000 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `form` | portal | portal · beam · tower · booth | form · 形式：门架、横梁、立柱、四柱棚 |
| `width` | 4000 | 1000–15000 | width · 宽 |
| `depth` | 3000 | 1000–12000 | depth, booth only · 深（四柱棚） |
| `height` | 3000 | 500–8000 | height · 高 |
| `section` | 300 | 150–600 | section size · 截面边长 |
| `chord` | 50 | 20–80 | chord diameter · 主管直径 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Square box section with zigzag webs.
