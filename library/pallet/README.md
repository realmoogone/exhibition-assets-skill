![pallet](../../drawings/pallet.svg)

# pallet · 托盘

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| stack | [skp](stack.skp) | [dwg](stack.dwg) | [dxf](stack.dxf) | [glb](stack.glb) |
| eu-size | [skp](eu-size.skp) | [dwg](eu-size.dwg) | [dxf](eu-size.dxf) | [glb](eu-size.glb) |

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
