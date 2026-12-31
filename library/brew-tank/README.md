![brewing tank](../../drawings/brew-tank.svg)

# brewing tank · 酿酒罐

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| fermenter | [skp](fermenter.skp) | [dwg](fermenter.dwg) | [dxf](fermenter.dxf) | [glb](fermenter.glb) | 1224 × 1320 × 3000 | 1,934 | 82 KB |
| kettle | [skp](kettle.skp) | [dwg](kettle.dwg) | [dxf](kettle.dxf) | [glb](kettle.glb) | 1632 × 1760 × 2600 | 1,900 | 77 KB |
| row | [skp](row.skp) | [dwg](row.dwg) | [dxf](row.dxf) | [glb](row.glb) | 6444 × 1320 × 3000 | 7,736 | 85 KB |

```
python -m exkit build brew-tank diameter=1200 height=3000 count=1 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 1200 | 300–3500 | diameter · 直径 |
| `height` | 3000 | 800–8000 | overall height · 总高 |
| `count` | 1 | 1–8 | tanks · 数量 |
| `type` | fermenter | fermenter · kettle | type · 类型 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Cone, dome and legs follow the diameter.
