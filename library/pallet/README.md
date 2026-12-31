![pallet](../../drawings/pallet.svg)

# pallet · 托盘

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 1200 × 1000 × 145 | 572 | 89 KB |
| stack | [skp](stack.skp) | [dwg](stack.dwg) | [dxf](stack.dxf) | [glb](stack.glb) | 1200 × 1000 × 725 | 2,860 | 93 KB |
| eu-size | [skp](eu-size.skp) | [dwg](eu-size.dwg) | [dxf](eu-size.dxf) | [glb](eu-size.glb) | 1200 × 800 × 145 | 572 | 89 KB |

```
python -m exkit build pallet length=1200 width=1000 height=145 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1200 | 600–1500 | length · 长 |
| `width` | 1000 | 600–1500 | width · 宽 |
| `height` | 145 | 100–200 | height · 高 |
| `boards` | 7 | 3–15 | top boards · 面板数 |
| `stack` | 1 | 1–12 | stacked · 叠放层数 |
| `material` | wood_light | #rrggbb or a name | material · 材质 |

Fixed: Three bearers.
