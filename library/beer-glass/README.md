![beer glass](../../drawings/beer-glass.svg)

# beer glass · 啤酒杯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| mug | [skp](mug.skp) | [dwg](mug.dwg) | [dxf](mug.dxf) | [glb](mug.glb) |
| pint | [skp](pint.skp) | [dwg](pint.dwg) | [dxf](pint.dxf) | [glb](pint.glb) |
| wine | [skp](wine.skp) | [dwg](wine.dwg) | [dxf](wine.dxf) | [glb](wine.glb) |
| cup | [skp](cup.skp) | [dwg](cup.dwg) | [dxf](cup.dxf) | [glb](cup.glb) |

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
