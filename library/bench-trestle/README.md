![trestle bench](../../drawings/bench-trestle.svg)

# trestle bench · 中式条凳

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) | 1100 × 293 × 460 | 182 | 82 KB |
| stool | [skp](stool.skp) | [dwg](stool.dwg) | [dxf](stool.dxf) | [glb](stool.glb) | 420 × 332 × 420 | 182 | 82 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 600 × 233 × 260 | 182 | 82 KB |

```
python -m exkit build bench-trestle length=1100 depth=160 height=460 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1100 | 400–2400 | length · 长 |
| `depth` | 160 | 120–400 | seat depth · 凳面深 |
| `height` | 460 | 200–520 | height · 高 |
| `splay` | 70 | 0–140 | leg splay · 腿外撇 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Splayed legs, cross rail between each pair.
