![stone lantern](../../drawings/stone-lantern.svg)

# stone lantern · 石灯笼

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| hexagonal | [skp](hexagonal.skp) | [dwg](hexagonal.dwg) | [dxf](hexagonal.dxf) | [glb](hexagonal.glb) |
| square | [skp](square.skp) | [dwg](square.dwg) | [dxf](square.dxf) | [glb](square.glb) |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) |
| dark | [skp](dark.skp) | [dwg](dark.dwg) | [dxf](dark.dxf) | [glb](dark.glb) |

```
python -m exkit build stone-lantern height=1500 sides=6 light=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1500 | 400–3500 | height · 高 |
| `sides` | 6 | 4–8 | sides · 边数 |
| `light` | true | true · false | light · 灯光 |
| `material` | stone | #rrggbb or a name | material · 材质 |

Fixed: Parts keep their proportions.
