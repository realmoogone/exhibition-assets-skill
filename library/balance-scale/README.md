![balance scale](../../drawings/balance-scale.svg)

# balance scale · 天平

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| level | [skp](level.skp) | [dwg](level.dwg) | [dxf](level.dxf) | [glb](level.glb) |
| tipped | [skp](tipped.skp) | [dwg](tipped.dwg) | [dxf](tipped.dxf) | [glb](tipped.glb) |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) |

```
python -m exkit build balance-scale height=420 span=400 tilt=0 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 420 | 150–2500 | height · 高 |
| `span` | 400 | 150–2500 | beam length · 横梁长 |
| `tilt` | 0 | -20–20 | beam tilt · 倾角（度） |
| `material` | brass | #rrggbb or a name | material · 材质 |

Fixed: Pans hang level at any beam angle.
