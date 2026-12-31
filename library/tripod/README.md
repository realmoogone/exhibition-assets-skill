![tripod](../../drawings/tripod.svg)

# tripod · 三脚架

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| camera | [skp](camera.skp) | [dwg](camera.dwg) | [dxf](camera.dxf) | [glb](camera.glb) |
| bare | [skp](bare.skp) | [dwg](bare.dwg) | [dxf](bare.dxf) | [glb](bare.glb) |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) |
| wood | [skp](wood.skp) | [dwg](wood.dwg) | [dxf](wood.dxf) | [glb](wood.glb) |

```
python -m exkit build tripod height=1400 spread=900 camera=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1400 | 300–2200 | height · 高 |
| `spread` | 900 | 200–1600 | foot circle · 脚距直径 |
| `camera` | true | true · false | with camera · 带相机 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Three equal legs; head plate stays level.
