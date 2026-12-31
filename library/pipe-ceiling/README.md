![exposed services ceiling](../../drawings/pipe-ceiling.svg)

# exposed services ceiling · 工业管道吊顶

exhibition hall · office · shop · 展厅 · 办公 · 商店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| loft | [skp](loft.skp) | [dwg](loft.dwg) | [dxf](loft.dxf) | [glb](loft.glb) | 3600 × 6000 × 880 | 2,340 | 56 KB |
| dense | [skp](dense.skp) | [dwg](dense.dwg) | [dxf](dense.dxf) | [glb](dense.glb) | 4800 × 6000 × 880 | 4,496 | 58 KB |
| pipes-only | [skp](pipes-only.skp) | [dwg](pipes-only.dwg) | [dxf](pipes-only.dxf) | [glb](pipes-only.glb) | 3600 × 6000 × 880 | 2,474 | 42 KB |
| black | [skp](black.skp) | [dwg](black.dwg) | [dxf](black.dxf) | [glb](black.glb) | 3600 × 6000 × 880 | 2,340 | 56 KB |

```
python -m exkit build pipe-ceiling length=6000 width=3600 drop=900 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 6000 | 1500–20000 | length · 长 |
| `width` | 3600 | 1200–12000 | width · 宽 |
| `drop` | 900 | 400–2500 | drop to lowest point · 最低点下沉 |
| `ducts` | 1 | 0–4 | ducts · 风管数 |
| `duct` | 350 | 150–800 | duct diameter · 风管直径 |
| `pipes` | 5 | 0–16 | pipes · 水管数 |
| `trays` | 1 | 0–4 | cable trays · 桥架数 |
| `branches` | 3 | 0–12 | cross branches · 横向支管数 |
| `material` | metal_black | #rrggbb or a name | pipes · 管道 |
| `duct_material` | metal | #rrggbb or a name | ducts · 风管 |

Fixed: Services run parallel in layers so nothing collides.
