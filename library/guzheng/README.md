![guzheng zither](../../drawings/guzheng.svg)

# guzheng zither · 古筝

music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| guzheng | [skp](guzheng.skp) | [dwg](guzheng.dwg) | [dxf](guzheng.dxf) | [glb](guzheng.glb) | 1630 × 391 × 798 | 5,566 | 805 KB |
| guqin | [skp](guqin.skp) | [dwg](guqin.dwg) | [dxf](guqin.dxf) | [glb](guqin.glb) | 1250 × 253 × 761 | 1,784 | 177 KB |
| flat | [skp](flat.skp) | [dwg](flat.dwg) | [dxf](flat.dxf) | [glb](flat.glb) | 1630 × 340 × 178 | 5,179 | 766 KB |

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

Fixed: Arched soundboard, tapered body, one bridge per string on a diagonal. Nine strings or fewer give a guqin with neck, waist and studs.
