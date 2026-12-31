![electric motor](../../drawings/electric-motor.svg)

# electric motor · 电机

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| motor | [skp](motor.skp) | [dwg](motor.dwg) | [dxf](motor.dxf) | [glb](motor.glb) |
| cutaway | [skp](cutaway.skp) | [dwg](cutaway.dwg) | [dxf](cutaway.dxf) | [glb](cutaway.glb) |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) |

```
python -m exkit build electric-motor diameter=300 length=420 fins=24 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 300 | 80–1500 | frame diameter · 机座直径 |
| `length` | 420 | 120–2500 | body length · 机身长 |
| `fins` | 24 | 0–60 | fins · 散热筋数 |
| `cutaway` | false | true · false | show rotor · 露出转子 |
| `material` | #3f5f78 | #rrggbb or a name | material · 材质 |

Fixed: Cooling fins are evenly spaced.
