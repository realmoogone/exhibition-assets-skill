![stone circle](../../drawings/stone-ring.svg)

# stone circle · 石阵

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| circle | [skp](circle.skp) | [dwg](circle.dwg) | [dxf](circle.dxf) | [glb](circle.glb) | 6456 × 6456 × 2793 | 720 | 101 KB |
| standing | [skp](standing.skp) | [dwg](standing.dwg) | [dxf](standing.dxf) | [glb](standing.glb) | 6454 × 6467 × 2346 | 216 | 82 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 4178 × 4176 × 880 | 216 | 83 KB |

```
python -m exkit build stone-ring diameter=6000 stones=12 height=2400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 6000 | 2000–20000 | diameter · 直径 |
| `stones` | 12 | 3–40 | stones · 石柱数 |
| `height` | 2400 | 500–6000 | stone height · 石高 |
| `lintels` | true | true · false | lintels · 横石 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | stone | #rrggbb or a name | material · 材质 |

Fixed: Stones are seeded, not copied from a site.
