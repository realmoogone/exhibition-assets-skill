# Contributing

Use an issue to ask for a component or report a wrong size. Use a pull request to change files.

## Only share what is yours

Contribute work you made yourself. Do not upload or trace downloaded models, manufacturers' files, or a named designer's furniture, even if the download was free. Everything here is given away under MIT and CC0, so it has to be ours to give.

## Add a component

1. Copy `template/component.py` to `components/<id>.py`. The id is lower-case English with hyphens.
2. Write the parameters and `build`. Units are mm, Z is up, the front faces -Y.
3. Test: `python tests/check.py <id>` and `python tests/quality.py <id>`
4. Update the catalogue: `python -m exkit index`
5. Open a pull request. The same test runs on it automatically.

Drawings and prebuilt files are made by the maintainer after merging.

## What the test checks

Every default, preset, minimum, maximum and option is built. Each part must be a closed solid. Floor items stand on z = 0. A combination that cannot work must raise `ValueError` with a message that says what to change. `quality.py` finds flickering faces, slivers and versions over 18,000 faces.

## What makes a good component

- Parameters people really change: overall sizes, counts, one or two styles.
- Sizes that should not stretch, such as board thickness or a foot rest height, stay fixed or get their own parameter. Say so in `locked`.
- Smooth outlines and few faces. A round leg needs 12 sides; use `curve()` from `exkit.forms` for turned profiles.
- Detail people notice: joints, nails, hoops, seams, feet.
- Chamfers and textures are added on export (`exkit/surface.py`). Set `m.parts[-1].grain` when wood grain should follow another direction.
- Named parts, grouped: `legs/leg`, `glass/pane`.

## Translations

Edit the table in `tools/readme.py`, then run `python tools/readme.py`. New languages are one more row.

---

# 参与贡献

- 只提交自己做的内容。不要上传或描摹网上下载的模型、厂家文件和有名有姓的设计师家具，免费下载的也不行。
- 复制 `template/component.py`，写好参数和 `build`，运行 `python tests/check.py <id>` 和 `python tests/quality.py <id>`，再运行 `python -m exkit index`，然后提交 PR。
- 翻译改 `tools/readme.py` 里的表格。
- 不会写代码也可以帮忙：在 Issue 里写明要什么组件、常用尺寸、哪些尺寸需要调。
