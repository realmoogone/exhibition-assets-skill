![bonsai](../../drawings/bonsai.svg)

# bonsai · 盆景

lobby · courtyard · lounge · 大堂 · 庭院 · 休息区

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| bonsai | [skp](bonsai.skp) | [dwg](bonsai.dwg) | [dxf](bonsai.dxf) | [glb](bonsai.glb) | 570 × 278 × 600 | 15,730 | 552 KB |
| upright | [skp](upright.skp) | [dwg](upright.dwg) | [dxf](upright.dxf) | [glb](upright.glb) | 633 × 343 × 800 | 15,747 | 649 KB |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) | 900 × 522 × 750 | 16,214 | 567 KB |

```
python -m exkit build bonsai height=600 pot_width=480 pads=5 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 600 | 150–3000 | overall height · 总高 |
| `pot_width` | 480 | 120–2400 | pot width · 盆宽 |
| `pads` | 5 | 1–9 | foliage pads · 叶片层数 |
| `lean` | 25 | 0–45 | lean · 斜度 |
| `pot` | ceramic | #rrggbb or a name | pot · 盆 |

Fixed: Gnarled trunk with surface roots; needle pads sit on the branch ends.
