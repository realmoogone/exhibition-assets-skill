![vintage tram](../../drawings/tram.svg)

# vintage tram · 老式电车

industry museum · square · 工业博物馆 · 广场

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| street | [skp](street.skp) | [dwg](street.dwg) | [dxf](street.dxf) | [glb](street.glb) | 9200 × 2280 × 3200 | 1,803 | 82 KB |
| short | [skp](short.skp) | [dwg](short.dwg) | [dxf](short.dxf) | [glb](short.glb) | 6200 × 2280 × 3200 | 1,793 | 82 KB |
| photo-prop | [skp](photo-prop.skp) | [dwg](photo-prop.dwg) | [dxf](photo-prop.dxf) | [glb](photo-prop.glb) | 3780 × 1280 × 2300 | 1,810 | 86 KB |
| red | [skp](red.skp) | [dwg](red.dwg) | [dxf](red.dxf) | [glb](red.glb) | 9200 × 2280 × 3200 | 1,802 | 82 KB |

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
