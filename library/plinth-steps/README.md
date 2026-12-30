![stepped plinth](../../drawings/plinth-steps.svg)

# stepped plinth · 阶梯展台

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| tiers | [skp](tiers.skp) | [dwg](tiers.dwg) | [dxf](tiers.dxf) | [glb](tiers.glb) |
| pyramid | [skp](pyramid.skp) | [dwg](pyramid.dwg) | [dxf](pyramid.dxf) | [glb](pyramid.glb) |
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) |
| seating | [skp](seating.skp) | [dwg](seating.dwg) | [dxf](seating.dxf) | [glb](seating.glb) |

```
python -m exkit build plinth-steps levels=3 width=1800 step_depth=350 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `levels` | 3 | 2–8 | levels · 级数 |
| `width` | 1800 | 400–6000 | width · 宽 |
| `step_depth` | 350 | 150–900 | depth per level · 单级深 |
| `step_height` | 250 | 80–600 | rise per level · 单级高 |
| `mode` | tiers | tiers · pyramid · round | form · 形式 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Every level is a full-height block, so levels can be pulled apart.
