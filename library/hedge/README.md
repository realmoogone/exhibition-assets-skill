![hedge](../../drawings/hedge.svg)

# hedge · 绿篱

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| hedge | [skp](hedge.skp) | [dwg](hedge.dwg) | [dxf](hedge.dxf) | [glb](hedge.glb) |
| planter | [skp](planter.skp) | [dwg](planter.dwg) | [dxf](planter.dxf) | [glb](planter.glb) |
| tall | [skp](tall.skp) | [dwg](tall.dwg) | [dxf](tall.dxf) | [glb](tall.glb) |
| lawn-strip | [skp](lawn-strip.skp) | [dwg](lawn-strip.dwg) | [dxf](lawn-strip.dxf) | [glb](lawn-strip.glb) |

```
python -m exkit build hedge length=2000 width=450 height=900 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 2000 | 300–12000 | length · 长 |
| `width` | 450 | 150–2000 | width · 宽 |
| `height` | 900 | 150–3500 | height · 高 |
| `box` | 0 | 0–800 | planter box height, 0 for none · 花箱高，0 为无 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | leaf | #rrggbb or a name | material · 材质 |

Fixed: Faceted top; planter box is optional.
