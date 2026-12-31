![balance scale](../../drawings/balance-scale.svg)

# balance scale · 天平

science museum · classroom · 科技馆 · 教室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| level | [skp](level.skp) | [dwg](level.dwg) | [dxf](level.dxf) | [glb](level.glb) | 550 × 179 × 420 | 1,088 | 73 KB |
| tipped | [skp](tipped.skp) | [dwg](tipped.dwg) | [dxf](tipped.dxf) | [glb](tipped.glb) | 541 × 179 × 434 | 1,088 | 73 KB |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) | 2343 × 771 × 1800 | 1,158 | 73 KB |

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
