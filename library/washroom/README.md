![washroom fittings](../../drawings/washroom.svg)

# washroom fittings · 洗手台与马桶

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| toilet | [skp](toilet.skp) | [dwg](toilet.dwg) | [dxf](toilet.dxf) | [glb](toilet.glb) |
| basin | [skp](basin.skp) | [dwg](basin.dwg) | [dxf](basin.dxf) | [glb](basin.glb) |
| vanity | [skp](vanity.skp) | [dwg](vanity.dwg) | [dxf](vanity.dxf) | [glb](vanity.glb) |
| long-vanity | [skp](long-vanity.skp) | [dwg](long-vanity.dwg) | [dxf](long-vanity.dxf) | [glb](long-vanity.glb) |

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
