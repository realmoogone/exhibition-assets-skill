![touch kiosk](../../drawings/touch-kiosk.svg)

# touch kiosk · 触摸一体机

exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| console | [skp](console.skp) | [dwg](console.dwg) | [dxf](console.dxf) | [glb](console.glb) | 1032 × 568 × 1258 | 84 | 13 KB |
| portrait | [skp](portrait.skp) | [dwg](portrait.dwg) | [dxf](portrait.dxf) | [glb](portrait.glb) | 865 × 420 × 1618 | 58 | 10 KB |
| table | [skp](table.skp) | [dwg](table.dwg) | [dxf](table.dxf) | [glb](table.glb) | 1519 × 890 × 802 | 58 | 10 KB |

```
python -m exkit build touch-kiosk inches=43 style=console height=950 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `inches` | 43 | 15–86 | screen diagonal in inches · 屏幕尺寸（英寸） |
| `style` | console | console · portrait · table | form · 形式 |
| `height` | 950 | 700–1300 | operating height · 操作高度 |
| `tilt` | 30 | 0–60 | tilt in degrees · 倾角（度） |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: 16:9 screen; size follows the diagonal.
