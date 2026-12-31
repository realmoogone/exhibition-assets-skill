![log pile](../../drawings/log-pile.svg)

# log pile · 柴火堆

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| pyramid | [skp](pyramid.skp) | [dwg](pyramid.dwg) | [dxf](pyramid.dxf) | [glb](pyramid.glb) | 836 × 602 × 501 | 1,584 | 327 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 292 × 1398 × 300 | 88 | 142 KB |
| timber | [skp](timber.skp) | [dwg](timber.dwg) | [dxf](timber.dxf) | [glb](timber.glb) | 2392 × 4000 × 1338 | 2,640 | 454 KB |

```
python -m exkit build log-pile base=6 rows=4 diameter=140 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `base` | 6 | 1–30 | logs in the bottom row · 底层根数 |
| `rows` | 4 | 1–20 | rows · 层数 |
| `diameter` | 140 | 40–600 | log diameter · 直径 |
| `length` | 600 | 200–6000 | log length · 长 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Triangular stacking; radius varies slightly with the seed.
