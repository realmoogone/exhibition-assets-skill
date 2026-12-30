"""DWG output through AutoCAD's own console (accoreconsole). Windows with AutoCAD only."""
import getpass, os, re, struct, subprocess, tempfile
from pathlib import Path

def console():
    c = os.environ.get("EXKIT_ACCORECONSOLE")
    if c: return c
    f = sorted(Path("C:/Program Files/Autodesk").glob("AutoCAD */accoreconsole.exe"))
    if not f: raise RuntimeError("DWG needs AutoCAD on this machine. Export dxf instead: AutoCAD opens it directly.")
    return str(f[-1])

def write_dwg(jobs, timeout=110):
    """jobs: [(dxf text, output path)]. One AutoCAD start handles the whole list."""
    exe = console()
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); s = ["FILEDIA 0", "CMDECHO 0"]
        blank = t/"start.dxf"; blank.write_text(jobs[0][0], encoding="ascii")
        for k, (text, out) in enumerate(jobs):
            src = t/f"j{k}.dxf"; src.write_text(text, encoding="ascii")
            tmp = t/f"j{k}.dwg"
            s.append(f'(progn (command "_.ERASE" "_ALL" "") (command "_.-PURGE" "_ALL" "*" "_N") (command "_.DXFIN" "{src.as_posix()}") (command "_.SAVEAS" "2000" "{tmp.as_posix()}") (princ))')
        s.append("(princ)"); scr = t/"run.scr"; scr.write_text("\n".join(s)+"\n", encoding="ascii")
        r = subprocess.run([exe, "/i", str(blank), "/s", str(scr)], capture_output=True, timeout=timeout, stdin=subprocess.DEVNULL)
        for k, (_, out) in enumerate(jobs):
            tmp = t/f"j{k}.dwg"
            if not tmp.exists(): raise RuntimeError(f"AutoCAD did not write {out}:\n"+r.stdout.decode("utf-16-le", "replace")[-1500:])
            Path(out).parent.mkdir(parents=True, exist_ok=True); Path(out).write_bytes(_anonymous(tmp.read_bytes()))

def _anonymous(data):
    """AutoCAD writes the Windows account name into the drawing properties. Blank it, same length.
    Safe for the 2000 format used here; newer formats carry checksums and would not open."""
    n = getpass.getuser().encode("mbcs", "replace")      # stored as length, code page byte, name
    return re.sub(re.escape(struct.pack("<H", len(n)))+b"(.)"+re.escape(n), lambda k: struct.pack("<H", len(n))+k[1]+b"-"*len(n), data, flags=re.S)
