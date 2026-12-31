![air conditioner](../../drawings/air-conditioner.svg)

# air conditioner · 空调

lobby · multi-storey hall · 大堂 · 多层展厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| split | [skp](split.skp) | [dwg](split.dwg) | [dxf](split.dxf) | [glb](split.glb) | 900 × 218 × 305 | 93 | 14 KB |
| outdoor | [skp](outdoor.skp) | [dwg](outdoor.dwg) | [dxf](outdoor.dxf) | [glb](outdoor.glb) | 850 × 347 × 638 | 2,124 | 138 KB |
| grille | [skp](grille.skp) | [dwg](grille.dwg) | [dxf](grille.dxf) | [glb](grille.glb) | 1000 × 25 × 320 | 298 | 10 KB |

```
python -m exkit build air-conditioner width=900 height=2200 type=split -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 900 | 600–1300 | width · 宽 |
| `height` | 2200 | 0–5000 | height of underside · 底边高度 |
| `type` | split | split · outdoor · cassette-panel | type · 类型 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Wall unit hangs at the mounting height.
