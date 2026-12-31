![vintage tram](../../drawings/tram.svg)

# vintage tram · 老式电车

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| street | [skp](street.skp) | [dwg](street.dwg) | [dxf](street.dxf) | [glb](street.glb) |
| short | [skp](short.skp) | [dwg](short.dwg) | [dxf](short.dxf) | [glb](short.glb) |
| photo-prop | [skp](photo-prop.skp) | [dwg](photo-prop.dwg) | [dxf](photo-prop.dxf) | [glb](photo-prop.glb) |
| red | [skp](red.skp) | [dwg](red.dwg) | [dxf](red.dxf) | [glb](red.glb) |

```
python -m exkit build tram length=8000 width=2200 height=3200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 8000 | 2500–15000 | length · 车长 |
| `width` | 2200 | 900–3000 | width · 车宽 |
| `height` | 3200 | 1200–4000 | height · 车高 |
| `windows` | 6 | 2–14 | side windows · 侧窗数 |
| `rails` | true | true · false | rails · 轨道 |
| `material` | #2f5d50 | #rrggbb or a name | material · 材质 |

Fixed: Generic body; window bays follow the length.
