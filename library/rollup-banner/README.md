![roll-up banner](../../drawings/rollup-banner.svg)

# roll-up banner · 易拉宝

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| rollup | [skp](rollup.skp) | [dwg](rollup.dwg) | [dxf](rollup.dxf) | [glb](rollup.glb) |
| x-stand | [skp](x-stand.skp) | [dwg](x-stand.dwg) | [dxf](x-stand.dxf) | [glb](x-stand.glb) |
| frame | [skp](frame.skp) | [dwg](frame.dwg) | [dxf](frame.dxf) | [glb](frame.glb) |
| double | [skp](double.skp) | [dwg](double.dwg) | [dxf](double.dxf) | [glb](double.glb) |

```
python -m exkit build rollup-banner width=800 height=2000 type=rollup -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 800 | 400–2000 | print width · 画面宽 |
| `height` | 2000 | 800–3000 | print height · 画面高 |
| `type` | rollup | rollup · x-stand · frame | type · 形式 |
| `double` | false | true · false | double sided · 双面 |
| `material` | paper | #rrggbb or a name | print · 画面 |

Fixed: Print area equals width by height.
