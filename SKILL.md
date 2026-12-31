---
name: exhibition-assets-skill
description: Find, resize and export ready-made 3D and CAD components for museums, exhibitions, retail and interiors (showcases, plinths, display walls, seating, tables, shelving, screens, doors, lighting, ceilings, signage, barriers, Chinese gateways, pavilions, scholar's rocks and bracket sets, instruments, laboratory and industrial props, vehicles, plants, stairs and lifts, complete sets) as SketchUp SKP, DWG, DXF, GLB, OBJ, plus IES light files. Use when modelling or furnishing a space, or when the user asks for a component, asset, model or CAD block. 展陈设计组件库：展柜、展台、展墙、沙发、椅子、桌子、货架、窗棂、牌坊、亭子、斗拱、乐器、实验室、工业道具、车辆、植物、灯具、吊顶等，可按尺寸生成 SketchUp 与 CAD 文件。
---

# Exhibition Assets Skill

221 parametric components. Look one up, set its numbers, export. Do not model these objects by hand.

Unit: mm. Z up. Front faces -Y. Origin: centre of the footprint on the floor; wall items have their back at y=0; ceiling items hang below z=0.

## Get it

Needs Python 3.9+ and nothing else. If `exkit/` and `components/` sit beside this file, the library is already here: run every command below from this folder. Otherwise fetch it without the prebuilt files:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/realmoogone/exhibition-assets-skill
cd exhibition-assets-skill
git sparse-checkout set exkit components sketchup
```

To install it for good, clone into your skills folder, for example `~/.claude/skills/exhibition-assets-skill`. No Git: unzip https://github.com/realmoogone/exhibition-assets-skill/releases/latest/download/exhibition-assets-skill.zip there. Write output with `-o` to the user's project, not into this folder.

No shell? Read `https://raw.githubusercontent.com/realmoogone/exhibition-assets-skill/main/catalog.json`, choose an `id` and a preset, and link `library/{id}/{preset}.{skp|dwg|dxf|glb}` under the same address.

## Use it

```
python -m exkit search 展柜 glass          # English or Chinese words
python -m exkit show showcase-table        # parameters, ranges, presets, what is fixed
python -m exkit build showcase-table length=1800 hood=400 -f skp,dxf -o out
python -m exkit build sofa-modular -p chaise seats=4 -f glb -n lobby-sofa -o out
python -m exkit ies --beam 24 --lumens 1200 -o out/spot24.ies
python -m exkit ies --kind wallwash --peak 35 --lumens 2000 -o out/wash.ies
```

`build` prints the final size in `info.size_mm`. Compare it with the size the user asked for. Overall width is often a result: a sofa is `seats × seat_width + arms`, a grid shelf is `columns × (cell_width + board) + board`. Solve for the inputs, build, then check `size_mm`.

A value outside its range is refused with the allowed range. Tell the user; do not scale the mesh to get round it, since scaling distorts legs, frames and glass.

## Formats

| need | format | works on |
|---|---|---|
| SketchUp 2021 or later, native | `skp` | Windows with SketchUp installed |
| SketchUp, any computer | `rb`, then `load 'file.rb'` in the Ruby Console | Windows, macOS |
| AutoCAD | `dxf` (plan, front and side as three blocks) | everywhere |
| AutoCAD, native | `dwg` | Windows with AutoCAD installed |
| Blender, Rhino, web, Unreal | `glb`, `obj` | everywhere |
| your own code | `json` (meshes, texture coordinates and one matrix per part) | everywhere |

SKP, GLB and JSON carry small chamfers and wood, stone, metal and fabric textures at true scale. Resizing rebuilds them, so grain and chamfers never stretch. `library/{id}/README.md` lists size, face count and file weight of every ready-made version, with a picture of each.

## Inside SketchUp

```ruby
load 'C:/path/exhibition-assets-skill/sketchup/exkit.rb'
ExKit.insert('sofa-modular', seats: 3, at: [2000, 0, 0], rot: 90)
ExKit.update(seats: 4)     # rebuilds the selected component, keeps its position
ExKit.params               # current values of the selected component
```

If Python is not on the path, set `ENV['EXKIT_PYTHON']` first.

## Your user's own files

People often have SKP, DWG or IES files of their own. Index them once, then search them together with this library:

```
python -m exkit local scan "D:/models"          # a folder, or an Eagle library folder
python -m exkit local search 官帽椅 --ext skp    # JSON: name, tags, path, thumb
```

```ruby
ExKit.insert_file('D:/models/chair.skp', at: [0, 0, 0], rot: 90)
```

The index stays in `~/.exkit/local.json`. Look at `thumb` before choosing. These files have a fixed size; use a component from this library when the size has to change. Never upload them or add them to a pull request: most come from vendors and cannot be given away.

## Sets

`set-dining`, `set-lounge`, `set-exhibit`, `tea-room` and `workstation` are made of single components. Each piece stays a separate named group. For one chair only, build `chair-dining`.

## Several objects in one scene

```python
from exkit import Model, make
from exkit.export import write
room = Model(); room.id, room.params, room.info = "room", {}, {}
room.place(make("display-wall", length=6000), 0, 0, 0, name="wall")
room.place(make("showcase-table", length=1800), 0, -900, 0, rot=0, name="case")
write(room, "glb", "out/room.glb")
```

## Limits to state

Generic forms. For design and visualisation, not structural, fire or fabrication documents. IES files are calculated, not measured.
