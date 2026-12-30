![gear](../../drawings/gear.svg)

# gear · 齿轮

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| spoked | [skp](spoked.skp) | [dwg](spoked.dwg) | [dxf](spoked.dxf) | [glb](spoked.glb) |
| solid | [skp](solid.skp) | [dwg](solid.dwg) | [dxf](solid.dxf) | [glb](solid.glb) |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) |

```
python -m exkit build gear diameter=600 teeth=24 thickness=60 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 600 | 50–3000 | outer diameter · 外径 |
| `teeth` | 24 | 6–80 | teeth · 齿数 |
| `thickness` | 60 | 5–400 | thickness · 厚 |
| `bore` | 80 | 5–1000 | bore · 轴孔 |
| `spokes` | 5 | 0–10 | spokes, 0 for solid · 轮辐数，0 为实心 |
| `upright` | false | true · false | standing upright · 立放 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Trapezoid teeth for display use, not a machining profile.
