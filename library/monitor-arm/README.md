![monitor on arm](../../drawings/monitor-arm.svg)

# monitor on arm · 显示器支架

exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 598 × 475 × 590 | 336 | 34 KB |
| dual | [skp](dual.skp) | [dwg](dual.dwg) | [dxf](dual.dxf) | [glb](dual.glb) | 1075 × 473 × 572 | 596 | 36 KB |
| ultrawide | [skp](ultrawide.skp) | [dwg](ultrawide.dwg) | [dxf](ultrawide.dxf) | [glb](ultrawide.glb) | 794 × 555 × 592 | 336 | 34 KB |
| portrait-desk | [skp](portrait-desk.skp) | [dwg](portrait-desk.dwg) | [dxf](portrait-desk.dxf) | [glb](portrait-desk.glb) | 531 × 473 × 752 | 336 | 34 KB |

```
python -m exkit build monitor-arm inches=27 height=420 reach=420 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `inches` | 27 | 15–49 | screen inches · 屏幕英寸 |
| `height` | 420 | 200–700 | screen centre height · 屏幕中心高 |
| `reach` | 420 | 150–700 | reach · 前伸 |
| `screens` | 1 | 1–2 | screens · 屏幕数 |
| `tilt` | 5 | 0–45 | tilt back in degrees · 后仰角 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Clamp and joints keep their size; reach and height move the arm.
