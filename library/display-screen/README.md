![display screen](../../drawings/display-screen.svg)

# display screen · 显示屏

exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| tv-55 | [skp](tv-55.skp) | [dwg](tv-55.dwg) | [dxf](tv-55.dxf) | [glb](tv-55.glb) | 1238 × 77 × 705 | 58 | 10 KB |
| portrait-43 | [skp](portrait-43.skp) | [dwg](portrait-43.dwg) | [dxf](portrait-43.dxf) | [glb](portrait-43.glb) | 556 × 77 × 972 | 58 | 10 KB |
| tv-85 | [skp](tv-85.skp) | [dwg](tv-85.dwg) | [dxf](tv-85.dxf) | [glb](tv-85.glb) | 1902 × 77 × 1079 | 58 | 10 KB |

```
python -m exkit build display-screen inches=55 portrait=false bezel=10 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `inches` | 55 | 19–110 | diagonal in inches · 尺寸（英寸） |
| `portrait` | false | true · false | portrait · 竖屏 |
| `bezel` | 10 | 2–40 | bezel · 边框 |
| `thickness` | 45 | 15–120 | thickness · 厚 |
| `gap` | 30 | 10–400 | wall gap · 离墙 |

Fixed: 16:9.
