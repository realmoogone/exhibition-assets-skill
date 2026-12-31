![box truss](../../drawings/truss.svg)

# box truss · 桁架

exhibition hall · office · shop · 展厅 · 办公 · 商店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| portal | [skp](portal.skp) | [dwg](portal.dwg) | [dxf](portal.dxf) | [glb](portal.glb) | 4240 × 540 × 3006 | 6,708 | 47 KB |
| booth | [skp](booth.skp) | [dwg](booth.dwg) | [dxf](booth.dxf) | [glb](booth.glb) | 6240 × 6240 × 3506 | 25,320 | 61 KB |
| tower | [skp](tower.skp) | [dwg](tower.dwg) | [dxf](tower.dxf) | [glb](tower.glb) | 540 × 540 × 3006 | 2,178 | 29 KB |
| beam | [skp](beam.skp) | [dwg](beam.dwg) | [dxf](beam.dxf) | [glb](beam.glb) | 4013 × 300 × 300 | 2,752 | 27 KB |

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
