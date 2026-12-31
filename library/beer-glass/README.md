![beer glass](../../drawings/beer-glass.svg)

# beer glass · 啤酒杯

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| mug | [skp](mug.skp) | [dwg](mug.dwg) | [dxf](mug.dxf) | [glb](mug.glb) | 122 × 90 × 160 | 322 | 30 KB |
| pint | [skp](pint.skp) | [dwg](pint.dwg) | [dxf](pint.dxf) | [glb](pint.glb) | 90 × 90 × 160 | 366 | 33 KB |
| wine | [skp](wine.skp) | [dwg](wine.dwg) | [dxf](wine.dxf) | [glb](wine.glb) | 80 × 80 × 210 | 372 | 35 KB |
| cup | [skp](cup.skp) | [dwg](cup.dwg) | [dxf](cup.dxf) | [glb](cup.glb) | 115 × 85 × 95 | 314 | 31 KB |

```
python -m exkit build beer-glass height=160 diameter=90 type=mug -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 160 | 50–1500 | height · 高 |
| `diameter` | 90 | 30–900 | rim diameter · 口径 |
| `type` | mug | mug · pint · wine · cup | type · 杯型 |
| `foam` | 18 | 0–40 | foam percent · 泡沫百分比 |
| `drink` | #d99a2b | #rrggbb or a name | drink · 饮料 |

Fixed: Foam and level follow the glass.
