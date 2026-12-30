![shipping container](../../drawings/container.svg)

# shipping container · 集装箱

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| 20ft | [skp](20ft.skp) | [dwg](20ft.dwg) | [dxf](20ft.dxf) | [glb](20ft.glb) |
| 40ft | [skp](40ft.skp) | [dwg](40ft.dwg) | [dxf](40ft.dxf) | [glb](40ft.glb) |
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) |
| kiosk | [skp](kiosk.skp) | [dwg](kiosk.dwg) | [dxf](kiosk.dxf) | [glb](kiosk.glb) |

```
python -m exkit build container size=20 high_cube=false doors=0 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `size` | 20 | 10 · 20 · 40 | length in feet · 尺（英尺） |
| `high_cube` | false | true · false | high cube · 高柜 |
| `doors` | 0 | 0–180 | door angle in degrees · 箱门开启角（度） |
| `pitch` | 280 | 150–600 | corrugation pitch · 瓦楞间距 |
| `window` | false | true · false | side opening · 侧开口 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: ISO outside width 2438 mm; corrugated sides.
