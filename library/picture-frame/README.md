![picture frame](../../drawings/picture-frame.svg)

# picture frame · 画框

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| print | [skp](print.skp) | [dwg](print.dwg) | [dxf](print.dxf) | [glb](print.glb) | 780 × 35 × 980 | 82 | 67 KB |
| oil | [skp](oil.skp) | [dwg](oil.dwg) | [dxf](oil.dxf) | [glb](oil.glb) | 1380 × 60 × 1080 | 74 | 11 KB |
| bevel | [skp](bevel.skp) | [dwg](bevel.dwg) | [dxf](bevel.dxf) | [glb](bevel.glb) | 820 × 35 × 1020 | 90 | 68 KB |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) | 2180 × 35 × 1680 | 82 | 67 KB |

```
python -m exkit build picture-frame width=600 height=800 frame=30 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 600 | 100–4000 | artwork width · 画芯宽 |
| `height` | 800 | 100–4000 | artwork height · 画芯高 |
| `frame` | 30 | 8–200 | frame width · 框宽 |
| `depth` | 35 | 15–120 | frame depth · 框厚 |
| `mat` | 60 | 0–300 | mat width · 卡纸宽 |
| `profile` | flat | flat · bevel · stepped | profile · 线型 |
| `glazed` | true | true · false | glazing · 玻璃 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |
| `art` | paper | #rrggbb or a name | artwork · 画芯 |

Fixed: Mitred corners.
