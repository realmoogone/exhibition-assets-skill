![pipe with valve](../../drawings/pipe-valve.svg)

# pipe with valve · 管道阀门

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| manifold | [skp](manifold.skp) | [dwg](manifold.dwg) | [dxf](manifold.dxf) | [glb](manifold.glb) |
| straight | [skp](straight.skp) | [dwg](straight.dwg) | [dxf](straight.dxf) | [glb](straight.glb) |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) |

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
