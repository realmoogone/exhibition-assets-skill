![totem sign](../../drawings/totem-sign.svg)

# totem sign · 导视立牌

lobby · corridor · outdoor · 序厅 · 走廊 · 室外

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| directory | [skp](directory.skp) | [dwg](directory.dwg) | [dxf](directory.dxf) | [glb](directory.glb) | 600 × 127 × 2200 | 286 | 16 KB |
| slim | [skp](slim.skp) | [dwg](slim.dwg) | [dxf](slim.dxf) | [glb](slim.glb) | 350 × 127 × 1800 | 182 | 16 KB |
| outdoor | [skp](outdoor.skp) | [dwg](outdoor.dwg) | [dxf](outdoor.dxf) | [glb](outdoor.glb) | 1200 × 307 × 4500 | 286 | 16 KB |

```
python -m exkit build totem-sign width=600 height=2200 thickness=120 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 600 | 250–2000 | width · 宽 |
| `height` | 2200 | 900–6000 | height · 高 |
| `thickness` | 120 | 40–500 | thickness · 厚 |
| `rows` | 4 | 0–12 | directory rows · 信息行数 |
| `band` | 300 | 0–1500 | header band height · 顶部色带高 |
| `band_material` | red | #rrggbb or a name | band · 色带 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Recessed plinth; rows are blank fields for your own graphics.
