![stone lantern](../../drawings/stone-lantern.svg)

# stone lantern · 石灯笼

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| hexagonal | [skp](hexagonal.skp) | [dwg](hexagonal.dwg) | [dxf](hexagonal.dxf) | [glb](hexagonal.glb) | 676 × 780 × 1500 | 898 | 148 KB |
| square | [skp](square.skp) | [dwg](square.dwg) | [dxf](square.dxf) | [glb](square.glb) | 552 × 552 × 1500 | 740 | 137 KB |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) | 270 × 312 × 600 | 864 | 147 KB |
| dark | [skp](dark.skp) | [dwg](dark.dwg) | [dxf](dark.dxf) | [glb](dark.glb) | 721 × 721 × 1500 | 1,042 | 153 KB |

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
