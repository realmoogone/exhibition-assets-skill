![window](../../drawings/window.svg)

# window · 窗

shop · home · scene set · 商店 · 住宅 · 场景复原

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| casement | [skp](casement.skp) | [dwg](casement.dwg) | [dxf](casement.dxf) | [glb](casement.glb) | 1280 × 150 × 1500 | 148 | 15 KB |
| arch | [skp](arch.skp) | [dwg](arch.dwg) | [dxf](arch.dxf) | [glb](arch.glb) | 1280 × 150 × 2000 | 303 | 29 KB |
| gothic | [skp](gothic.skp) | [dwg](gothic.dwg) | [dxf](gothic.dxf) | [glb](gothic.glb) | 980 × 150 × 2200 | 306 | 97 KB |
| grid | [skp](grid.skp) | [dwg](grid.dwg) | [dxf](grid.dxf) | [glb](grid.glb) | 1280 × 150 × 1500 | 252 | 15 KB |
| picture | [skp](picture.skp) | [dwg](picture.dwg) | [dxf](picture.dxf) | [glb](picture.glb) | 2480 × 150 × 1500 | 70 | 11 KB |

```
python -m exkit build window width=1200 height=1500 columns=2 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 1200 | 400–6000 | width · 宽 |
| `height` | 1500 | 400–4000 | height · 高 |
| `columns` | 2 | 1–12 | columns · 分格列 |
| `rows` | 3 | 1–12 | rows · 分格行 |
| `head` | flat | flat · arch · gothic | head shape · 窗头 |
| `frame` | 60 | 25–150 | frame width · 框宽 |
| `muntin` | 25 | 10–60 | muntin width · 分格条宽 |
| `depth` | 100 | 40–400 | depth · 厚 |
| `sill` | true | true · false | sill · 窗台 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Muntins share one width. Drawn standing on its own sill line at z = 0.
