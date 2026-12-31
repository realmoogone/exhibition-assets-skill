![retro television](../../drawings/retro-tv.svg)

# retro television · 老式电视机

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| on-legs | [skp](on-legs.skp) | [dwg](on-legs.dwg) | [dxf](on-legs.dxf) | [glb](on-legs.glb) | 700 × 461 × 1178 | 1,366 | 188 KB |
| table-top | [skp](table-top.skp) | [dwg](table-top.dwg) | [dxf](table-top.dxf) | [glb](table-top.glb) | 700 × 461 × 831 | 958 | 120 KB |
| white | [skp](white.skp) | [dwg](white.dwg) | [dxf](white.dxf) | [glb](white.glb) | 700 × 461 × 1178 | 1,361 | 91 KB |
| photo-prop | [skp](photo-prop.skp) | [dwg](photo-prop.dwg) | [dxf](photo-prop.dxf) | [glb](photo-prop.glb) | 2000 × 1316 × 2400 | 1,178 | 173 KB |

```
python -m exkit build retro-tv width=700 legs=true antenna=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 700 | 250–2500 | width · 宽 |
| `legs` | true | true · false | legs · 木脚 |
| `antenna` | true | true · false | antenna · 天线 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Cabinet, tube and controls scale together; legs can be left off.
