![scholar's rock with holes](../../drawings/scholar-rock.svg)

# scholar's rock with holes · 太湖石

courtyard · square · park · 庭院 · 广场 · 公园

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| upright | [skp](upright.skp) | [dwg](upright.dwg) | [dxf](upright.dxf) | [glb](upright.glb) | 1440 × 730 × 2300 | 9,000 | 2190 KB |
| leaning | [skp](leaning.skp) | [dwg](leaning.dwg) | [dxf](leaning.dxf) | [glb](leaning.glb) | 1690 × 720 × 2470 | 9,000 | 2180 KB |
| peak | [skp](peak.skp) | [dwg](peak.dwg) | [dxf](peak.dxf) | [glb](peak.glb) | 1060 × 710 × 2580 | 9,000 | 2164 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 2470 × 860 × 1280 | 9,000 | 2197 KB |
| mountain | [skp](mountain.skp) | [dwg](mountain.dwg) | [dxf](mountain.dxf) | [glb](mountain.glb) | 2220 × 790 × 1930 | 9,000 | 2183 KB |
| desk | [skp](desk.skp) | [dwg](desk.dwg) | [dxf](desk.dxf) | [glb](desk.glb) | 230 × 138 × 330 | 9,610 | 2302 KB |

```
python -m exkit build scholar-rock form=upright width=1440 depth=730 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `form` | upright | upright · leaning · peak · low · mountain | form · 石形：立峰、欹侧、瘦峰、卧石、连峰 |
| `width` | 1440 | 120–6000 | width · 宽 |
| `depth` | 730 | 80–4000 | depth · 深 |
| `height` | 2300 | 150–8000 | height · 高 |
| `base` | false | true · false | wooden stand · 木座 |

Fixed: Five sculpted forms, open right through and finished on every side. Width, depth and height stretch separately; keep each within about 40 percent of the form's own proportion.
