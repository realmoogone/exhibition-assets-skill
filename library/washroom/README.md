![washroom fittings](../../drawings/washroom.svg)

# washroom fittings · 洗手台与马桶

lobby · multi-storey hall · 大堂 · 多层展厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| toilet | [skp](toilet.skp) | [dwg](toilet.dwg) | [dxf](toilet.dxf) | [glb](toilet.glb) | 405 × 710 × 806 | 1,188 | 84 KB |
| basin | [skp](basin.skp) | [dwg](basin.dwg) | [dxf](basin.dxf) | [glb](basin.glb) | 600 × 485 × 2000 | 756 | 60 KB |
| vanity | [skp](vanity.skp) | [dwg](vanity.dwg) | [dxf](vanity.dxf) | [glb](vanity.glb) | 1600 × 520 × 2000 | 748 | 83 KB |
| long-vanity | [skp](long-vanity.skp) | [dwg](long-vanity.dwg) | [dxf](long-vanity.dxf) | [glb](long-vanity.glb) | 3600 × 520 × 2000 | 1,412 | 83 KB |

```
python -m exkit build washroom type=toilet basins=2 length=1600 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `type` | toilet | toilet · basin · vanity | type · 类型 |
| `basins` | 2 | 1–6 | basins · 台盆数 |
| `length` | 1600 | 500–5000 | counter length · 台长 |
| `mirror` | true | true · false | mirror · 镜子 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Generic ceramic shapes.
