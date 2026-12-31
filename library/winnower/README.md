![winnowing machine](../../drawings/winnower.svg)

# winnowing machine · 扇谷风车

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| full-size | [skp](full-size.skp) | [dwg](full-size.dwg) | [dxf](full-size.dxf) | [glb](full-size.glb) | 1660 × 762 × 1400 | 1,116 | 312 KB |
| model | [skp](model.skp) | [dwg](model.dwg) | [dxf](model.dxf) | [glb](model.glb) | 683 × 320 × 580 | 1,116 | 312 KB |
| dark | [skp](dark.skp) | [dwg](dark.dwg) | [dxf](dark.dxf) | [glb](dark.glb) | 1660 × 762 × 1400 | 1,116 | 247 KB |

```
python -m exkit build winnower length=1700 height=1400 depth=480 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1700 | 600–3000 | length · 长 |
| `height` | 1400 | 500–2500 | height · 高 |
| `depth` | 480 | 180–1000 | depth · 深 |
| `blades` | 6 | 3–8 | blades · 扇叶数 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Drum, hopper and chutes scale together; fan blades turn inside the drum.
