![bow harp](../../drawings/konghou.svg)

# bow harp · 箜篌 / 竖琴

music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| display | [skp](display.skp) | [dwg](display.dwg) | [dxf](display.dxf) | [glb](display.glb) | 944 × 293 × 1296 | 1,402 | 141 KB |
| loose | [skp](loose.skp) | [dwg](loose.dwg) | [dxf](loose.dxf) | [glb](loose.glb) | 964 × 143 × 1296 | 1,002 | 211 KB |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) | 1888 × 587 × 2593 | 1,988 | 158 KB |

```
python -m exkit build konghou height=1300 strings=14 base=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1300 | 300–3000 | height · 高 |
| `strings` | 14 | 5–30 | strings · 弦数 |
| `base` | true | true · false | stand · 底座 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: Bow, neck and strings keep one curve at any size.
