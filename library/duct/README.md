![air duct run](../../drawings/duct.svg)

# air duct run · 风管

exhibition hall · office · shop · 展厅 · 办公 · 商店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) | 4000 × 451 × 1034 | 1,366 | 36 KB |
| rectangular | [skp](rectangular.skp) | [dwg](rectangular.dwg) | [dxf](rectangular.dxf) | [glb](rectangular.glb) | 4000 × 660 × 964 | 826 | 19 KB |
| branched | [skp](branched.skp) | [dwg](branched.dwg) | [dxf](branched.dxf) | [glb](branched.glb) | 6000 × 2224 × 1034 | 2,246 | 50 KB |
| black | [skp](black.skp) | [dwg](black.dwg) | [dxf](black.dxf) | [glb](black.glb) | 7000 × 451 × 1034 | 2,430 | 37 KB |

```
python -m exkit build duct length=4000 size=400 shape=round -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 4000 | 800–12000 | length · 长 |
| `size` | 400 | 120–1200 | duct size · 管径或管宽 |
| `shape` | round | round · rectangular | section · 截面 |
| `drop` | 600 | 100–5000 | drop to duct top · 管顶距顶 |
| `diffusers` | 3 | 0–12 | diffusers · 风口数 |
| `branches` | 0 | 0–4 | branches · 支管数 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Hangers and diffusers are evenly spaced.
