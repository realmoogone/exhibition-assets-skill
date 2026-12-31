![ceramic jar](../../drawings/jar.svg)

# ceramic jar · 陶罐

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| jar | [skp](jar.skp) | [dwg](jar.dwg) | [dxf](jar.dxf) | [glb](jar.glb) | 300 × 300 × 350 | 1,658 | 231 KB |
| vase | [skp](vase.skp) | [dwg](vase.dwg) | [dxf](vase.dxf) | [glb](vase.glb) | 220 × 220 × 450 | 1,442 | 207 KB |
| bottle | [skp](bottle.skp) | [dwg](bottle.dwg) | [dxf](bottle.dxf) | [glb](bottle.glb) | 200 × 200 × 400 | 1,658 | 110 KB |
| bowl | [skp](bowl.skp) | [dwg](bowl.dwg) | [dxf](bowl.dxf) | [glb](bowl.glb) | 180 × 180 × 80 | 974 | 69 KB |
| vat | [skp](vat.skp) | [dwg](vat.dwg) | [dxf](vat.dxf) | [glb](vat.glb) | 800 × 800 × 700 | 1,010 | 153 KB |

```
python -m exkit build jar form=jar height=350 diameter=300 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `form` | jar | jar · vase · bottle · bowl · vat | form · 器形：罐、瓶、长颈瓶、碗、缸 |
| `height` | 350 | 40–1500 | height · 高 |
| `diameter` | 300 | 40–1500 | maximum diameter · 最大直径 |
| `wall` | 6 | 2–40 | wall thickness · 壁厚 |
| `material` | ceramic | #rrggbb or a name | material · 材质 |

Fixed: Turned profiles; not copies of any artefact.
