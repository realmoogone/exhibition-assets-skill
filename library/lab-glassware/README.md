![laboratory glassware](../../drawings/lab-glassware.svg)

# laboratory glassware · 实验室玻璃器皿

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| beaker | [skp](beaker.skp) | [dwg](beaker.dwg) | [dxf](beaker.dxf) | [glb](beaker.glb) |
| erlenmeyer | [skp](erlenmeyer.skp) | [dwg](erlenmeyer.dwg) | [dxf](erlenmeyer.dxf) | [glb](erlenmeyer.glb) |
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) |
| bottle | [skp](bottle.skp) | [dwg](bottle.dwg) | [dxf](bottle.dxf) | [glb](bottle.glb) |
| tubes | [skp](tubes.skp) | [dwg](tubes.dwg) | [dxf](tubes.dxf) | [glb](tubes.glb) |
| cylinder | [skp](cylinder.skp) | [dwg](cylinder.dwg) | [dxf](cylinder.dxf) | [glb](cylinder.glb) |

```
python -m exkit build lab-glassware type=beaker height=150 fill=40 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `type` | beaker | beaker · erlenmeyer · round · bottle · tubes · cylinder | vessel · 器皿 |
| `height` | 150 | 40–1500 | height · 高 |
| `fill` | 40 | 0–80 | fill percent · 液面百分比 |
| `liquid` | #3b7bbf | #rrggbb or a name | liquid · 液体 |

Fixed: Wall thickness 2 mm; liquid level is a percentage.
