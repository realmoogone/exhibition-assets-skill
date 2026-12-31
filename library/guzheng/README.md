![guzheng zither](../../drawings/guzheng.svg)

# guzheng zither · 古筝

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| guzheng | [skp](guzheng.skp) | [dwg](guzheng.dwg) | [dxf](guzheng.dxf) | [glb](guzheng.glb) |
| guqin | [skp](guqin.skp) | [dwg](guqin.dwg) | [dxf](guqin.dxf) | [glb](guqin.glb) |
| flat | [skp](flat.skp) | [dwg](flat.dwg) | [dxf](flat.dxf) | [glb](flat.glb) |

```
python -m exkit build guzheng length=1630 width=340 strings=21 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1630 | 700–2500 | length · 琴长 |
| `width` | 340 | 150–600 | width · 琴宽 |
| `strings` | 21 | 5–25 | strings · 弦数 |
| `stand` | 620 | 0–900 | stand height, 0 for none · 架高，0 为无 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Bridges run on a diagonal; strings follow the count.
