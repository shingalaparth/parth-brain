"""Add anything to Parth's brain in the right place, the same way every time.

  python 90-System/tools/add.py kinds                                  list what you can add and where it goes
  python 90-System/tools/add.py new <kind> "<Title>" [options]         create the note (id, dates, Up link, area filled)
  python 90-System/tools/add.py fill                                   give an id to notes made by hand in Obsidian

Options: --area <business|me|all>  --business <folder>  --section context|evidence|strategy|execution
         --due YYYY-MM-DD  --summary "one line"  --mentor <folder>  --relationship own|work-for|client  --role "..."

Examples:
  add.py new task "Cut V3 alternates" --area mlabs-growth --due 2026-11-10 --summary "MLabs task: ..."
  add.py new business "Acme Store" --relationship own --role "Co-founder"
  add.py new note "Q4 sales numbers" --business mlabs-growth --section evidence
Rules behind this tool: 90-System/how-to-add-data.md. This tool only writes inside the vault and never runs git.
"""
import datetime, os, re, sys, uuid
from pathlib import Path

VAULT = Path(os.environ.get('BRAIN_VAULT') or Path(__file__).resolve().parents[2])
TPL = VAULT / '90-System' / 'templates'
BIZ = VAULT / '30-Businesses'
TODAY = datetime.date.today()
DAILY_FMT = TODAY.isoformat()

# kind: (template, folder, file name pattern, folder-note title if the folder must be created, needs area?)
KINDS = {
    'task':           ('task',           '40-Planning/tasks',     '{date}-{slug}', None,        True),
    'project':        ('project',        '40-Planning/projects',  '{slug}',        None,        True),
    'decision':       ('decision',       '40-Planning/decisions', '{date}-{slug}', 'Decisions', True),
    'weekly-review':  ('weekly-review',  '40-Planning/reviews',   '{week}-weekly-review',   None, False),
    'monthly-review': ('monthly-review', '40-Planning/reviews',   '{month}-monthly-review', None, False),
    'goal':           ('goal',           '20-Goals',              '{slug}',        None,        False),
    'person':         ('person',         '15-People',             '{slug}',        None,        False),
    'idea':           ('idea',           '30-Businesses/_ideas',  '{slug}',        None,        False),
    'lesson':         ('learning',       '60-Learning/lessons',   '{date}-{slug}', 'Lessons',   True),
    'mentor-session': ('mentor-session', '60-Learning/mentors/{mentor}', '{date}-{slug}', None, True),
    'method':         ('method',         '50-How-To',             '{slug}',        None,        False),
    'inbox':          ('inbox',          '00-Inbox',              '{date}-{slug}', None,        False),
    'note':           ('business-note',  '30-Businesses/{business}/{section}', '{dated}{slug}', '{btitle} {section}', False),
    'business':       ('business',       '30-Businesses/{slug}',  '{title}',       None,        False),
}
SECTIONS = {'context': False, 'evidence': True, 'strategy': False, 'execution': True}   # True = file names start with the date


def slugify(title):
    s = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
    return s[:60].rstrip('-') or 'note'


def frontmatter(p):
    t = p.read_text(encoding='utf-8')
    m = re.match(r'---\n(.*?)\n---', t.replace('\r\n', '\n'), re.S)
    return t, (m.group(1) if m else '')


def field(fm, key):
    m = re.search(rf'^{key}:\s*(.*)$', fm, re.M)
    return m.group(1).strip().strip('"') if m else ''


def folder_note(folder):
    """The folder's own note: the .md file in it whose type is index or business."""
    for p in sorted(folder.glob('*.md')):
        if field(frontmatter(p)[1], 'type') in ('index', 'business', 'mentor'): return p
    return None


def areas():
    return sorted(p.name for p in BIZ.iterdir() if p.is_dir() and not p.name.startswith('_')) + ['me', 'all']


def link(p, label=None):
    rel = p.relative_to(VAULT).with_suffix('').as_posix()
    return f'[[{rel}|{label or p.stem}]]'


def render(template, title, extra):
    t = (TPL / f'{template}.md').read_text(encoding='utf-8')
    t = t.replace('{{title}}', title).replace('{{date:YYYY-MM-DD}}', DAILY_FMT).replace('{{date}}', DAILY_FMT)
    t = re.sub(r'^id:\s*$', f'id: {uuid.uuid4()}', t, count=1, flags=re.M)
    for k, v in extra.items():
        if v is None: continue
        if re.search(rf'^{k}:.*$', t, re.M): t = re.sub(rf'^{k}:.*$', lambda m: f'{k}: {v}', t, count=1, flags=re.M)
        else: t = t.replace('\nstatus: ', f'\n{k}: {v}\nstatus: ', 1)
    return t


def set_up(text, up):
    """Point the note's Up: line at its folder note (labelled with that note's title)."""
    if up is None: return text
    label = field(frontmatter(up)[1], 'title') or up.stem
    return re.sub(r'^Up:.*$', lambda m: f'Up: {link(up, label)}', text, count=1, flags=re.M)


def make_folder_note(folder, title, up):
    """Create a folder with its folder note (auto-listing table) the first time something goes in it."""
    folder.mkdir(parents=True, exist_ok=True)
    note = folder / f'{title}.md'
    rel = folder.relative_to(VAULT).as_posix()
    note.write_text(set_up(render('folder-note', title, {
        'summary': q(f'{title}: every note in {rel}, listed automatically.'),
    }).replace('FOLDER-PATH', rel), up), encoding='utf-8')
    print(f'created folder note {note.relative_to(VAULT).as_posix()}')
    return note


def q(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


def new(kind, title, o):
    if kind not in KINDS: sys.exit(f'unknown kind "{kind}". Run: add.py kinds')
    template, folder_pat, name_pat, fn_title, needs_area = KINDS[kind]
    slug = slugify(title)
    area = o.get('area')
    if kind == 'note':
        b, sec = o.get('business'), o.get('section')
        if b not in areas()[:-2]: sys.exit(f'--business must be one of {areas()[:-2]}')
        if sec not in SECTIONS: sys.exit(f'--section must be one of {list(SECTIONS)}')
        area = b
    if needs_area and not area: sys.exit(f'{kind} needs --area (one of {areas()})')
    if area and area not in areas(): sys.exit(f'--area must be one of {areas()}')
    if kind == 'business':
        if (BIZ / slug).exists(): sys.exit(f'30-Businesses/{slug} already exists')
        return new_business(title, slug, o)
    btitle = ''
    if kind == 'note':
        bn = folder_note(BIZ / o['business']); btitle = field(frontmatter(bn)[1], 'title') if bn else o['business']
    mentor = o.get('mentor', 'mehul')
    folder = VAULT / folder_pat.format(business=o.get('business', ''), section=o.get('section', ''), mentor=mentor)
    up = folder_note(folder) if folder.exists() else None
    if up is None:
        if kind == 'note':
            up = make_folder_note(folder, f'{btitle} {o["section"]}', folder_note(BIZ / o['business']))
        elif fn_title:
            up = make_folder_note(folder, fn_title, folder_note(folder.parent))
        else: sys.exit(f'{folder.relative_to(VAULT).as_posix()} has no folder note; create the folder first')
    iso = TODAY.isocalendar()
    name = name_pat.format(date=DAILY_FMT, slug=slug, title=title, week=f'{iso.year}-W{iso.week:02d}', month=TODAY.strftime('%Y-%m'),
                           dated=(DAILY_FMT + '-') if kind == 'note' and SECTIONS[o['section']] else '')
    path = folder / f'{name}.md'
    if path.exists(): sys.exit(f'{path.relative_to(VAULT).as_posix()} already exists: update it instead of making a second one')
    extra = {'summary': q(o['summary']) if o.get('summary') else None, 'area': area, 'due': o.get('due')}
    if kind == 'note': extra['type'] = o['section']
    text = render(template, title, extra)
    text = set_up(text, up)
    path.write_text(text, encoding='utf-8')
    print(f'created {path.relative_to(VAULT).as_posix()}')
    if not o.get('summary'): print('  -> write a one-line summary in it')
    return path


def new_business(title, slug, o):
    folder = BIZ / slug; folder.mkdir()
    rel = o.get('relationship', 'own')
    if rel not in ('own', 'work-for', 'client'): sys.exit('--relationship must be own, work-for or client')
    note = folder / f'{title}.md'
    note.write_text(render('business', title, {
        'summary': q(o.get('summary') or f'{title}: one line about what this business is.'),
        'relationship': rel, 'my_role': q(o.get('role', '')), 'area': slug,
    }).replace('CHANGE-ME', slug), encoding='utf-8')
    hot = folder / f'{title} hot.md'
    hot.write_text(set_up(render('hot', f'{title} hot', {'summary': q(f'What is live at {title} right now.')}), note),
                   encoding='utf-8')
    reg = VAULT / '90-System' / 'module-registry.md'
    t = reg.read_text(encoding='utf-8'); marker = '<!-- add.py: new modules go above this line -->'
    row = f'| {title} ({rel}) | `30-Businesses/{slug}/` | active | {DAILY_FMT} |\n'
    reg.write_text(t.replace(marker, row + marker) if marker in t else t + '\n' + row, encoding='utf-8')
    print(f'created {note.relative_to(VAULT).as_posix()}\ncreated {hot.relative_to(VAULT).as_posix()}\nadded to module registry')
    print(f'  -> tasks for it use  --area {slug};  add a column to 20-Goals/money-scoreboard.md once it earns')
    return note


def fill():
    """Give a UUID to notes created by hand (id: empty) and set missing created/updated."""
    n = 0
    for p in VAULT.rglob('*.md'):
        parts = set(p.relative_to(VAULT).parts)
        if parts & {'.git', '.obsidian', 'templates', '99-Archive', 'sources', '.claude', '.agents'}: continue
        t, fm = frontmatter(p)
        if not fm: continue
        new_t = t
        if re.search(r'^id:\s*$', fm, re.M): new_t = re.sub(r'^id:\s*$', f'id: {uuid.uuid4()}', new_t, count=1, flags=re.M)
        if new_t != t: p.write_text(new_t, encoding='utf-8'); n += 1; print(f'id added: {p.relative_to(VAULT).as_posix()}')
    print(f'{n} notes given an id')


def kinds():
    print(f'{"kind":15} {"goes to":40} file name')
    for k, (tpl, folder, name, _, needs) in KINDS.items():
        print(f'{k:15} {folder:40} {name}.md' + ('   (needs --area)' if needs else ''))
    print(f'\nareas: {", ".join(areas())}\nsections for "note": {", ".join(SECTIONS)}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    if a[0] == 'kinds': kinds()
    elif a[0] == 'fill': fill()
    elif a[0] == 'new' and len(a) >= 3:
        opts = {}
        i = 3
        while i < len(a):
            if a[i].startswith('--') and i + 1 < len(a): opts[a[i][2:]] = a[i + 1]; i += 2
            else: sys.exit(f'bad option {a[i]}')
        new(a[1], a[2], opts)
    else: print(__doc__); sys.exit(2)
