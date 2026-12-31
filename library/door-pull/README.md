![door pull handle](../../drawings/door-pull.svg)

# door pull handle · 门拉手

shop · home · scene set · 商店 · 住宅 · 场景复原

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| round-bar | [skp](round-bar.skp) | [dwg](round-bar.dwg) | [dxf](round-bar.dxf) | [glb](round-bar.glb) | 104 × 81 × 800 | 404 | 16 KB |
| square-bar | [skp](square-bar.skp) | [dwg](square-bar.dwg) | [dxf](square-bar.dxf) | [glb](square-bar.glb) | 104 × 81 × 1200 | 356 | 14 KB |
| ring | [skp](ring.skp) | [dwg](ring.dwg) | [dxf](ring.dxf) | [glb](ring.glb) | 436 × 76 × 219 | 840 | 35 KB |
| half-disc | [skp](half-disc.skp) | [dwg](half-disc.dwg) | [dxf](half-disc.dxf) | [glb](half-disc.glb) | 660 × 75 × 600 | 270 | 20 KB |
| arc | [skp](arc.skp) | [dwg](arc.dwg) | [dxf](arc.dxf) | [glb](arc.glb) | 316 × 81 × 499 | 988 | 38 KB |

```
python -m exkit build door-pull style=bar length=800 size=32 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `style` | bar | bar · square · ring · disc · arc | style · 样式 |
| `length` | 800 | 80–2400 | length · 长 |
| `size` | 32 | 10–80 | bar size · 杆径 |
| `standoff` | 65 | 25–150 | standoff · 离门距 |
| `pair` | true | true · false | pair · 成对 |
| `material` | brass | #rrggbb or a name | material · 材质 |

Fixed: Standoff and fixing discs stay fixed; length sets the bar.
