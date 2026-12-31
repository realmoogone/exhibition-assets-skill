![tripod](../../drawings/tripod.svg)

# tripod · 三脚架

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| camera | [skp](camera.skp) | [dwg](camera.dwg) | [dxf](camera.dxf) | [glb](camera.glb) | 800 × 696 × 1378 | 1,204 | 93 KB |
| bare | [skp](bare.skp) | [dwg](bare.dwg) | [dxf](bare.dxf) | [glb](bare.glb) | 800 × 696 × 1400 | 794 | 57 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 630 × 548 × 578 | 1,188 | 84 KB |
| wood | [skp](wood.skp) | [dwg](wood.dwg) | [dxf](wood.dxf) | [glb](wood.glb) | 800 × 696 × 1378 | 1,204 | 206 KB |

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
