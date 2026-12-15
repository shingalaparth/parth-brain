"""One thing, one folder (Parth 2026-12-15): finds notes about one thing that are scattered over several folders.

  python 90-System/tools/modules.py status    read-only: every project, client and friend folder, and what is wrong

A module = a venture, a business, a client, a friend (Samaj Seva) or a project. Each has its own folder with the same parts:
context/ strategy/ scripts/ execution/ evidence/ tasks/ projects/ decisions/. brain.py check runs problems() and lookalikes():
  error  a note about a project, client or friend that has its own folder sits outside that folder
  error  a folder name that is not one of the parts, or a project folder without its own note
  warn   several loose notes look like one thing that has no folder yet
A project's note can list the words that mean "this is about it":   match: "avatar-3"   (several: comma between them; default = folder name).
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import add

VAULT = add.VAULT
PARTS = set(add.SECTIONS) | set(add.BIZ_KIND_DIRS.values())
SKIP_TYPES = {'index', 'hot', 'business', 'source'}


def rel(p): return p.relative_to(VAULT).as_posix()


def meta(p): return add.frontmatter(p)[1]


def bare(stem): return re.sub(r'^\d{4}-\d{2}-\d{2}-', '', add.slugify_full(stem))


def homes():
    """Every business, client and friend folder, plus 40-Action for personal projects."""
    return [p for r in add.BIZ_ROOTS if r.exists() for p in sorted(r.iterdir())
            if p.is_dir() and not p.name.startswith('_') and p.name not in add.NOT_A_BUSINESS] + [VAULT / '40-Action']


def extra_folders(home):
    if home.parent == add.VENTURES: return {'clients'}
    if home == add.SEVA: return set(add.SEVA_NAMES)
    return set()


def sub_modules(home):
    """The clients or friends inside this home: {folder: words that mean it}."""
    out = {}
    for group in extra_folders(home):
        for c in (home / group).iterdir() if (home / group).is_dir() else ():
            if c.is_dir(): out[c] = [c.name] + ([c.name.split('-')[0]] if home == add.SEVA else [])
    return out


def loose(home):
    """Notes that sit in the home's own parts: not inside a project, client or friend folder."""
    out = []
    for part in sorted(PARTS):
        d = home / part
        if not d.is_dir(): continue
        for p in sorted(d.glob('*.md') if part == 'projects' else d.rglob('*.md')):
            if add.field(meta(p), 'type') not in SKIP_TYPES: out.append((part, p))
    return out


def owner(slug, home):
    """The project, client or friend folder in this home that a note with this name belongs to (None = none)."""
    s = f'-{slug}-'
    for folder, words in {**sub_modules(home), **{d: add.project_words(d) for d in add.project_dirs(home).values()}}.items():
        if any(f'-{w}-' in s for w in words): return folder
    return None


def problems():
    errs = []
    everywhere = {s: d for h in homes() for s, d in add.project_dirs(h).items()}
    for home in homes():
        if home.name != '40-Action':
            for d in home.iterdir():
                if d.is_dir() and d.name not in PARTS | extra_folders(home):
                    errs.append(f'{rel(d)}/: not a part of a business folder (parts: {", ".join(sorted(PARTS | extra_folders(home)))})')
        for d in (home / 'projects').iterdir() if (home / 'projects').is_dir() else ():
            if not d.is_dir(): continue
            if not (d / f'{d.name}.md').exists(): errs.append(f'{rel(d)}/: a project folder needs its own note {d.name}.md')
            if (home / 'projects' / f'{d.name}.md').exists(): errs.append(f'{rel(home)}/projects/{d.name}.md: belongs inside its folder {d.name}/')
            for x in d.iterdir():
                if x.is_dir() and x.name not in PARTS: errs.append(f'{rel(x)}/: not a part of a project folder (parts: {", ".join(sorted(PARTS))})')
        for part, p in loose(home):
            o = owner(bare(p.stem), home)
            if o: errs.append(f'{rel(p)}: is about {o.name}, so it belongs in {rel(o)}/ (one thing, one folder)')
            linked = re.search(r'\[\[([^\]|\\#]+)', add.field(meta(p), 'project'))
            target = everywhere.get(Path(linked.group(1)).name) if linked else None
            if target and target not in p.parents: errs.append(f'{rel(p)}: its project is {target.name}, so it belongs in {rel(target)}/')
    return errs


def lookalikes():
    """Loose notes that start with the same two words: probably one thing that needs its own folder."""
    warns = []
    for home in homes():
        own = set(home.name.split('-'))
        groups = {}
        for part, p in loose(home):
            words = bare(p.stem).split('-')
            while len(words) > 2 and words[0] in own: words.pop(0)
            if len(words) >= 2: groups.setdefault('-'.join(words[:2]), []).append((part, p))
        for key, notes in sorted(groups.items()):
            parts = {part for part, _ in notes}
            count = lambda name: sum(part == name for part, _ in notes)
            if (len(notes) >= 3 and len(parts) >= 2) or count('projects') >= 2 or count('decisions') >= 4:
                warns.append(f'{rel(home)}: {len(notes)} loose notes start with "{key}" ({", ".join(sorted(parts))}) - one thing? '
                             f'Give it a folder: add.py new project "..." and move them in')
    return warns


if __name__ == '__main__':
    if sys.argv[1:] != ['status']: print(__doc__); sys.exit(2)
    sys.stdout.reconfigure(encoding='utf-8')
    for h in homes():
        for d in sorted(sub_modules(h)): print(f'in {h.name:14} {rel(d)}/')
        for d in sorted(add.project_dirs(h).values()): print(f'project of {h.name:14} {rel(d)}/  ({sum(1 for _ in d.rglob("*.md"))} notes; words: {", ".join(add.project_words(d))})')
    e, w = problems(), lookalikes()
    for m in e: print('ERROR', m)
    for m in w: print('WARN ', m)
    print(f'{len(e)} errors, {len(w)} warnings'); sys.exit(1 if e else 0)
