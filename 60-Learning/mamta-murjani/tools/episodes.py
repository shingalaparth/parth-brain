"""The episode list comes from episodes.txt:  id | note title | source file name starts with"""
import pathlib
KB = pathlib.Path(__file__).resolve().parent.parent
SRC, NOTES, TRANS, INDEX = KB / "sources", KB / "notes", KB / "transcripts", KB / "index"
NAME = KB.name.replace("-", " ").title()
EP = {}
for _l in (KB / "episodes.txt").read_text(encoding="utf-8-sig").splitlines():
    _p = [x.strip() for x in _l.split("|")]
    if _l.strip().startswith("#") or len(_p) < 3 or not _p[0]: continue
    EP[_p[0]] = (f"{_p[0].rstrip('abc')} {_p[1]}", _p[2], _p[1])   # note name, source start, title
def source(i):
    m = [f for f in SRC.iterdir() if f.is_file() and f.name.startswith(EP[i][1])]
    assert len(m) == 1, f"episode {i}: {len(m)} files in sources/ start with '{EP[i][1]}' (need exactly 1)"
    return m[0]
def transcript(i):
    return next(TRANS.glob(f"T{i} *.md"))
def note(i):
    return NOTES / (EP[i][0] + ".md")
