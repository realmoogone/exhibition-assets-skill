![wayfinding pictogram](../../drawings/pictogram.svg)

# wayfinding pictogram · 导视图标

lobby · corridor · outdoor · 序厅 · 走廊 · 室外

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| arrow | [skp](arrow.skp) | [dwg](arrow.dwg) | [dxf](arrow.dxf) | [glb](arrow.glb) | 186 × 8 × 164 | 50 | 9 KB |
| restroom | [skp](restroom.skp) | [dwg](restroom.dwg) | [dxf](restroom.dxf) | [glb](restroom.glb) | 208 × 8 × 197 | 388 | 29 KB |
| man | [skp](man.skp) | [dwg](man.dwg) | [dxf](man.dxf) | [glb](man.glb) | 76 × 8 × 197 | 172 | 19 KB |
| woman | [skp](woman.skp) | [dwg](woman.dwg) | [dxf](woman.dxf) | [glb](woman.glb) | 100 × 8 × 197 | 190 | 21 KB |
| wheelchair | [skp](wheelchair.skp) | [dwg](wheelchair.dwg) | [dxf](wheelchair.dxf) | [glb](wheelchair.glb) | 288 × 21 × 288 | 419 | 42 KB |
| lift | [skp](lift.skp) | [dwg](lift.dwg) | [dxf](lift.dxf) | [glb](lift.glb) | 144 × 8 × 194 | 104 | 13 KB |
| stairs | [skp](stairs.skp) | [dwg](stairs.dwg) | [dxf](stairs.dxf) | [glb](stairs.glb) | 184 × 8 × 160 | 100 | 13 KB |
| exit | [skp](exit.skp) | [dwg](exit.dwg) | [dxf](exit.dxf) | [glb](exit.glb) | 288 × 21 × 288 | 394 | 38 KB |
| info | [skp](info.skp) | [dwg](info.dwg) | [dxf](info.dxf) | [glb](info.glb) | 192 × 8 × 192 | 309 | 30 KB |
| no-photo | [skp](no-photo.skp) | [dwg](no-photo.dwg) | [dxf](no-photo.dxf) | [glb](no-photo.glb) | 196 × 8 × 196 | 398 | 37 KB |
| cafe | [skp](cafe.skp) | [dwg](cafe.dwg) | [dxf](cafe.dxf) | [glb](cafe.glb) | 166 × 8 × 178 | 345 | 26 KB |
| cloakroom | [skp](cloakroom.skp) | [dwg](cloakroom.dwg) | [dxf](cloakroom.dxf) | [glb](cloakroom.glb) | 180 × 8 × 136 | 145 | 17 KB |

```
python -m exkit build pictogram symbol=arrow size=200 depth=8 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `symbol` | arrow | arrow · man · woman · restroom · lift · stairs · wheelchair · exit · info · no-photo · cafe · cloakroom | symbol · 图标 |
| `size` | 200 | 40–2000 | size · 高 |
| `depth` | 8 | 1–100 | depth · 厚 |
| `rotate` | 0 | 0–315 | arrow rotation in degrees · 箭头旋转角 |
| `plate` | false | true · false | back plate · 底板 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Own drawing on a 100-unit grid; strokes scale with the size.
