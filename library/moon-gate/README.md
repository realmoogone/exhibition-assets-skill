![moon gate](../../drawings/moon-gate.svg)

# moon gate · 月洞门

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| moon | [skp](moon.skp) | [dwg](moon.dwg) | [dxf](moon.dxf) | [glb](moon.glb) |
| octagon | [skp](octagon.skp) | [dwg](octagon.dwg) | [dxf](octagon.dxf) | [glb](octagon.glb) |
| arch | [skp](arch.skp) | [dwg](arch.dwg) | [dxf](arch.dxf) | [glb](arch.glb) |
| vase | [skp](vase.skp) | [dwg](vase.dwg) | [dxf](vase.dxf) | [glb](vase.glb) |

```
python -m exkit build moon-gate width=3600 height=3000 opening=2100 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 3600 | 1800–12000 | wall width · 墙宽 |
| `height` | 3000 | 2200–6000 | wall height · 墙高 |
| `opening` | 2100 | 1400–4000 | opening diameter · 洞径 |
| `shape` | moon | moon · octagon · arch · vase | opening shape · 洞形 |
| `thickness` | 300 | 100–800 | thickness · 墙厚 |
| `trim` | 80 | 30–200 | trim width · 门套宽 |
| `coping` | true | true · false | tiled coping · 瓦顶 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Trim follows the opening.
