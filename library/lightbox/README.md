![light box](../../drawings/lightbox.svg)

# light box · 灯箱

lobby · corridor · outdoor · 序厅 · 走廊 · 室外

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| poster | [skp](poster.skp) | [dwg](poster.dwg) | [dxf](poster.dxf) | [glb](poster.glb) | 1200 × 100 × 800 | 44 | 9 KB |
| banner | [skp](banner.skp) | [dwg](banner.dwg) | [dxf](banner.dxf) | [glb](banner.glb) | 5000 × 100 × 600 | 44 | 9 KB |
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) | 700 × 100 × 700 | 340 | 33 KB |

```
python -m exkit build lightbox width=1200 height=800 depth=100 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 1200 | 200–8000 | width · 宽 |
| `height` | 800 | 200–4000 | height · 高 |
| `depth` | 100 | 25–300 | depth · 厚 |
| `frame` | 20 | 5–100 | frame width · 边框宽 |
| `shape` | rect | rect · round | shape · 形状 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Even front face, slim frame.
