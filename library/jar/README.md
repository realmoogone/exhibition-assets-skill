![ceramic jar](../../drawings/jar.svg)

# ceramic jar · 陶罐

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| jar | [skp](jar.skp) | [dwg](jar.dwg) | [dxf](jar.dxf) | [glb](jar.glb) |
| vase | [skp](vase.skp) | [dwg](vase.dwg) | [dxf](vase.dxf) | [glb](vase.glb) |
| bottle | [skp](bottle.skp) | [dwg](bottle.dwg) | [dxf](bottle.dxf) | [glb](bottle.glb) |
| bowl | [skp](bowl.skp) | [dwg](bowl.dwg) | [dxf](bowl.dxf) | [glb](bowl.glb) |
| vat | [skp](vat.skp) | [dwg](vat.dwg) | [dxf](vat.dxf) | [glb](vat.glb) |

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
