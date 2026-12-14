"""Two-way links (Parth 2026-12-14): when note A links to note B, B links back to A, so a click works from both sides.

  python 90-System/tools/links.py status    read-only: notes whose "Linked from" list is missing or out of date
  python 90-System/tools/links.py fix       write the "Linked from" list at the bottom of each of those notes

A note that is linked to but does not link back gets a "## Linked from" list at its bottom, kept by this tool.
Not counted: hub pages (home, hot, folder notes, rules), logs (journal, activity), the Up link (the folder note
answers it) and imported sources, which are never edited. Obsidian's "Linked mentions" still shows those.
Links inside the list itself are ignored, so the list never feeds itself. brain.py check fails while a list is out of date.
"""
import os, re, sys
from pathlib import Path
import yaml

VAULT = Path(__file__).resolve().parents[2]
SKIP_DIRS = {'.git', '.obsidian', '.trash', '99-Archive', '.claude', '.agents'}
HUB = {'index', 'business', 'hot', 'dashboard', 'journal-period', 'registry', 'rules', 'schema', 'guide',
       'journal', 'activity', 'mentor', 'course', 'root'}   # 'root' = CLAUDE.md, AGENTS.md, MAP, HOT, HOME … (no properties)
NO_EDIT = {'source'}                               # imported copies are never edited
HEAD = '## Linked from\n<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->'
END = '<!-- /links.py -->'
BLOCK = re.compile(r'\n*## Linked from\n<!-- links\.py:.*?<!-- /links\.py -->\n?', re.S)
WIKI = re.compile(r'\[\[([^\]|#^]+)(?:[#^][^\]|]*)?(?:\|[^\]]*)?\]\]')


def rel(p): return p.relative_to(VAULT).as_posix()


def all_files():
    for root, dirs, fs in os.walk(VAULT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in fs: yield Path(root) / f


def meta(text):
    if not text.startswith('---'): return {}
    end = text.find('\n---', 3)
    try: return (yaml.safe_load(text[3:end]) or {}) if end > 0 else {}
    except yaml.YAMLError: return {}


def graph():
    """Notes, their type/title, and who links to whom (Up links, code spans and the managed list left out)."""
    raw_file = VAULT / '90-System' / 'raw-imports.txt'
    raw = [l.strip().rstrip('/') + '/' for l in (raw_file.read_text(encoding='utf-8').splitlines() if raw_file.exists() else [])
           if l.strip() and not l.startswith('#')]
    files = list(all_files())
    stems = {}
    for p in files: stems.setdefault(p.stem.lower(), []).append(p)
    notes = {rel(p): p for p in files if p.suffix == '.md' and not rel(p).startswith('90-System/templates')
             and not any(rel(p).startswith(x) for x in raw)}
    by_rel = {r[:-3].lower(): r for r in notes}
    info, out = {}, {}
    for r, p in notes.items():
        t = p.read_text(encoding='utf-8')
        m = meta(t)
        info[r] = (m.get('type') or ('root' if '/' not in r else None), str(m.get('title') or p.stem), t)
        body = re.sub(r'^(Up|up):.*$', '', re.sub(r'`[^`\n]*`', '', BLOCK.sub('', t)), flags=re.M)
        hits = set()
        for mm in WIKI.finditer(body):
            k = mm.group(1).strip().rstrip('\\').replace('\\', '/').lower()
            hit = by_rel.get(k)
            if not hit:
                same = stems.get(Path(k).name, [])
                hit = rel(same[0]) if len(same) == 1 and rel(same[0]) in notes else None
            if hit and hit != r: hits.add(hit)
        out[r] = hits
    return notes, info, out, stems


def link(r, title, stems):
    stem = Path(r).stem
    target = stem if len(stems.get(stem.lower(), [])) == 1 else r[:-3]
    return f'[[{target}|{title}]]' if title != stem else f'[[{target}]]'


def wanted():
    """For every note: the text it should have once its "Linked from" list is right."""
    notes, info, out, stems = graph()
    back = {r: set() for r in notes}
    for a, targets in out.items():
        if info[a][0] in HUB: continue
        for b in targets:
            if info[b][0] in HUB or info[b][0] in NO_EDIT or a in out.get(b, ()): continue
            back[b].add(a)
    result = {}
    for b, froms in back.items():
        text = info[b][2]
        base = BLOCK.sub('\n', text).rstrip('\n') + '\n'
        if froms:
            items = sorted(froms, key=lambda a: info[a][1].lower())
            base = base + '\n' + HEAD + '\n' + '\n'.join(f'- {link(a, info[a][1], stems)}' for a in items) + '\n' + END + '\n'
        if base.rstrip('\n') != text.rstrip('\n'): result[b] = (notes[b], base)
    return result


def problems():
    """For brain.py check."""
    return [f'{r}: its "Linked from" list is out of date - run python 90-System/tools/links.py fix' for r in sorted(wanted())]


def fix():
    w = wanted()
    for r, (p, text) in sorted(w.items()):
        p.write_text(text, encoding='utf-8'); print(f'linked back: {r}')
    print(f'{len(w)} notes updated')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'status':
        ps = problems(); print('\n'.join(ps) or 'every link goes both ways'); sys.exit(1 if ps else 0)
    elif cmd == 'fix': fix()
    else: print(__doc__); sys.exit(2)
