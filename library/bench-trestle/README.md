![trestle bench](../../drawings/bench-trestle.svg)

# trestle bench · 中式条凳

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) |
| stool | [skp](stool.skp) | [dwg](stool.dwg) | [dxf](stool.dxf) | [glb](stool.glb) |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) |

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
