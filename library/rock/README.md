![landscape rock](../../drawings/rock.svg)

# landscape rock · 景石

courtyard · square · park · 庭院 · 广场 · 公园

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| boulder | [skp](boulder.skp) | [dwg](boulder.dwg) | [dxf](boulder.dxf) | [glb](boulder.glb) | 1200 × 800 × 900 | 1,280 | 219 KB |
| standing | [skp](standing.skp) | [dwg](standing.dwg) | [dxf](standing.dxf) | [glb](standing.glb) | 700 × 500 × 2000 | 1,280 | 216 KB |
| flat | [skp](flat.skp) | [dwg](flat.dwg) | [dxf](flat.dxf) | [glb](flat.glb) | 1500 × 800 × 250 | 1,280 | 220 KB |
| smooth | [skp](smooth.skp) | [dwg](smooth.dwg) | [dxf](smooth.dxf) | [glb](smooth.glb) | 1200 × 800 × 900 | 1,280 | 218 KB |

```
python -m exkit build rock width=1200 depth=800 height=900 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 1200 | 100–6000 | width · 宽 |
| `depth` | 800 | 100–6000 | depth · 深 |
| `height` | 900 | 60–6000 | height · 高 |
| `rough` | 35 | 0–60 | roughness percent · 粗糙度百分比 |
| `detail` | 3 | 1–4 | detail level · 细分级 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | stone | #rrggbb or a name | material · 材质 |

Fixed: Shape comes from the seed; flat underside.
