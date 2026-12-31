![flat cat or dog](../../drawings/pet.svg)

# flat cat or dog · 猫狗

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| dog | [skp](dog.skp) | [dwg](dog.dwg) | [dxf](dog.dxf) | [glb](dog.glb) | 583 × 23 × 600 | 294 | 33 KB |
| cat | [skp](cat.skp) | [dwg](cat.dwg) | [dxf](cat.dxf) | [glb](cat.glb) | 383 × 22 × 380 | 185 | 23 KB |
| dog-sitting | [skp](dog-sitting.skp) | [dwg](dog-sitting.dwg) | [dxf](dog-sitting.dxf) | [glb](dog-sitting.glb) | 716 × 23 × 700 | 213 | 26 KB |

```
python -m exkit build pet kind=dog height=600 material=#6b5442 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `kind` | dog | dog · cat · dog-sitting | kind · 种类 |
| `height` | 600 | 150–1200 | height · 高 |
| `material` | #6b5442 | #rrggbb or a name | material · 材质 |

Fixed: Flat outline 20 mm thick; keeps its proportions.
