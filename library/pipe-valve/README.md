![pipe with valve](../../drawings/pipe-valve.svg)

# pipe with valve · 管道阀门

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 1260 × 165 × 790 | 1,484 | 87 KB |
| manifold | [skp](manifold.skp) | [dwg](manifold.dwg) | [dxf](manifold.dxf) | [glb](manifold.glb) | 3260 × 165 × 790 | 4,106 | 89 KB |
| straight | [skp](straight.skp) | [dwg](straight.dwg) | [dxf](straight.dxf) | [glb](straight.glb) | 1200 × 100 × 650 | 114 | 13 KB |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) | 2680 × 496 × 1270 | 1,568 | 93 KB |

```
python -m exkit build pipe-valve diameter=100 length=1200 valves=1 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 100 | 20–600 | pipe diameter · 管径 |
| `length` | 1200 | 300–6000 | length · 长 |
| `valves` | 1 | 0–6 | valves · 阀门数 |
| `height` | 600 | 0–3000 | centre height · 离地高 |
| `elbows` | true | true · false | end elbows · 两端弯头 |
| `material` | metal | #rrggbb or a name | material · 材质 |
| `wheel` | red | #rrggbb or a name | handwheel · 手轮 |

Fixed: Flanges and handwheel follow the pipe size.
