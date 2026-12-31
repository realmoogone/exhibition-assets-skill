"""Zip the skill without the prebuilt files, for people who do not use Git: python tools/pack.py OUT.zip"""
import sys, zipfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent; N = "exhibition-assets-skill"
with zipfile.ZipFile(sys.argv[1], "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    F = [R/f for f in ("SKILL.md", "LICENSE", "catalog.json")]+[f for d in ("exkit", "components", "sketchup") for f in sorted((R/d).rglob("*")) if f.is_file() and "__pycache__" not in f.parts]
    for f in F: z.write(f, f"{N}/{f.relative_to(R).as_posix()}")
print(len(F), "files", Path(sys.argv[1]).stat().st_size//1024, "KB")
