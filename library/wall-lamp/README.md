![wall lamp](../../drawings/wall-lamp.svg)

# wall lamp · 壁灯

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| shade | [skp](shade.skp) | [dwg](shade.dwg) | [dxf](shade.dxf) | [glb](shade.glb) | 220 × 232 × 131 | 432 | 39 KB |
| picture-light | [skp](picture-light.skp) | [dwg](picture-light.dwg) | [dxf](picture-light.dxf) | [glb](picture-light.glb) | 450 × 200 × 66 | 130 | 16 KB |
| up-down | [skp](up-down.skp) | [dwg](up-down.dwg) | [dxf](up-down.dxf) | [glb](up-down.glb) | 100 × 130 × 208 | 64 | 10 KB |
| industrial | [skp](industrial.skp) | [dwg](industrial.dwg) | [dxf](industrial.dxf) | [glb](industrial.glb) | 138 × 159 × 206 | 860 | 53 KB |

```
python -m exkit build wall-lamp height=1700 width=220 projection=200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1700 | 0–6000 | mounting height · 安装高度 |
| `width` | 220 | 80–1500 | lamp width · 灯宽 |
| `projection` | 200 | 60–800 | projection · 挑出 |
| `style` | shade | shade · picture · box · cage | style · 样式 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Mounted with its back on the wall.
