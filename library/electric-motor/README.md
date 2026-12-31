![electric motor](../../drawings/electric-motor.svg)

# electric motor · 电机

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| motor | [skp](motor.skp) | [dwg](motor.dwg) | [dxf](motor.dxf) | [glb](motor.glb) | 608 × 300 × 356 | 948 | 43 KB |
| cutaway | [skp](cutaway.skp) | [dwg](cutaway.dwg) | [dxf](cutaway.dxf) | [glb](cutaway.glb) | 532 × 291 × 308 | 1,144 | 49 KB |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) | 1862 × 900 × 1066 | 1,214 | 44 KB |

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
