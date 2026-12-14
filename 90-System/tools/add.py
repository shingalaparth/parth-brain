"""Add anything to Parth's brain in the right place, the same way every time.

  python 90-System/tools/add.py kinds                                  list what you can add and where it goes
  python 90-System/tools/add.py new <kind> "<Title>" [options]         create the note (id, dates, Up link, area filled)
  python 90-System/tools/add.py new journal today|yesterday|YYYY-MM-DD  today's journal entry (makes the month/year notes too)
  python 90-System/tools/add.py new course "The Landmark Forum" --provider landmark --state completed
  python 90-System/tools/add.py new pattern "Irritated when Mom interrupts my call" --as racket
  python 90-System/tools/add.py fill                                   give an id to notes made by hand in Obsidian
  python 90-System/tools/add.py log "what happened" [--area <b>]       add a line to today's activity log (40-Action/activity/)

Options: --area <business|me|all>  --business <folder>  --section context|evidence|strategy|scripts|execution
         --due YYYY-MM-DD  --summary "one line"  --mentor <folder>  --relationship own|work-for|client  --role "..."

A task, project or decision for a business goes in that business's own folder (Parth 2026-12-14):
  30-Ventures/<b>/tasks|projects|decisions/  (or 35-Work-for-Others/...). Only area me / all stays in 40-Action.

Examples:
  add.py new task "Cut V3 alternates" --area mlabs-growth --due 2026-11-10 --summary "MLabs task: ..."   -> 30-Ventures/mlabs-growth/tasks/
  add.py new note "Hiring trap reel" --business mlabs-growth --section scripts                          -> 30-Ventures/mlabs-growth/scripts/
  add.py new business "Acme Store" --relationship own --role "Co-founder"          -> 30-Ventures/acme-store/
  add.py new business "Acme Corp" --relationship work-for --role "Content head"     -> 35-Work-for-Others/acme-corp/
  add.py new business "Pavan Website" --relationship client --role "Web build"   -> 35-Work-for-Others/clients/pavan-website/
  add.py new note "Q4 sales numbers" --business mlabs-growth --section evidence
Rules behind this tool: 90-System/how-to-add-data.md. This tool only writes inside the vault and never runs git.
"""
import datetime, os, re, sys, uuid
from pathlib import Path

VAULT = Path(os.environ.get('BRAIN_VAULT') or Path(__file__).resolve().parents[2])
TPL = VAULT / '90-System' / 'templates'
VENTURES = VAULT / '30-Ventures'   # relationship own: Parth's own ventures
WORK = VAULT / '35-Work-for-Others'       # relationship work-for: other people's businesses Parth works in
CLIENTS = WORK / 'clients'                # relationship client: paid client jobs
BIZ_ROOTS = (VENTURES, WORK, CLIENTS)
ROOT_OF = {'own': VENTURES, 'work-for': WORK, 'client': CLIENTS}
UP_OF = {'own': '[[30-Ventures/Ventures|Ventures]]', 'work-for': '[[35-Work-for-Others/Work for Others|Work for Others]]',
         'client': '[[35-Work-for-Others/clients/Clients|Clients]]'}
NOT_A_BUSINESS = {'clients'}             # sub-folders of a root that are roots themselves
TODAY = datetime.date.today()
DAILY_FMT = TODAY.isoformat()

# kind: (template, folder, file name pattern, folder-note title if the folder must be created, needs area?)
KINDS = {
    'task':           ('task',           '40-Action/tasks',     '{date}-{slug}', None,        True),
    'project':        ('project',        '40-Action/projects',  '{slug}',        None,        True),
    'decision':       ('decision',       '40-Action/decisions', '{date}-{slug}', 'Decisions', True),
    'weekly-review':  ('weekly-review',  '40-Action/reviews',   '{week}-weekly-review',   None, False),
    'monthly-review': ('monthly-review', '40-Action/reviews',   '{month}-monthly-review', None, False),
    'goal':           ('goal',           '20-Goals',              '{slug}',        None,        False),
    'person':         ('person',         '15-People',             '{slug}',        None,        False),
    'idea':           ('idea',           '30-Ventures/_ideas',  '{slug}',        None,        False),
    'lesson':         ('learning',       '60-Learning/lessons',   '{date}-{slug}', 'Lessons',   True),
    'mentor-session': ('mentor-session', '60-Learning/mentors/{mentor}', '{date}-{slug}', None, True),
    'method':         ('method',         '50-How-To',             '{slug}',        None,        False),
    'inbox':          ('inbox',          '00-Inbox',              '{date}-{slug}', None,        False),
    'course':         ('course',         '60-Learning/courses/<provider>/<slug>', '{title}', None, False),
    'pattern':        ('pattern',        '10-Me/patterns/<kind dir>', '<as>-{slug}', None,      False),
    'journal':        ('journal',        '10-Me/journal/YYYY/YYYY-MM', 'YYYY-MM-DD', None,   False),
    'note':           ('business-note',  '{bizroot}/{business}/{section}', '{dated}{slug}', '{btitle} {section}', False),
    'business':       ('business',       '30-Ventures|35-Work-for-Others[/clients]/{slug}', '{title}', None,  False),
}
SECTIONS = {'context': False, 'evidence': True, 'strategy': False, 'scripts': False, 'execution': True}   # True = file names start with the date
SECTION_TYPE = {'scripts': 'script'}     # note type when it differs from the section name
# A business's own tasks, projects and decisions live in its folder, not in 40-Action (Parth 2026-12-14).
BIZ_KIND_DIRS = {'task': 'tasks', 'project': 'projects', 'decision': 'decisions'}
ACTIVITY = VAULT / '40-Action' / 'activity'


def slugify(title):
    s = re.sub(r'[^a-z0-9]+', '-', re.sub(r"['’]", '', title.lower())).strip('-')   # can't -> cant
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
        if field(frontmatter(p)[1], 'type') in ('index', 'business', 'mentor', 'journal-period', 'course'): return p
    return None


def biz_dir(slug):
    """The folder of a venture, work-for business or client, wherever it lives."""
    for root in BIZ_ROOTS:
        if slug and slug not in NOT_A_BUSINESS and (root / slug).is_dir(): return root / slug
    return None


def areas():
    return sorted(p.name for r in BIZ_ROOTS if r.exists() for p in r.iterdir()
                  if p.is_dir() and not p.name.startswith('_') and p.name not in NOT_A_BUSINESS) + ['me', 'all']


_STEMS = None
def _stem_count(stem):
    """How many notes share this file name (archive and tool folders ignored); cached per run."""
    global _STEMS
    if _STEMS is None:
        _STEMS = {}
        for f in VAULT.rglob('*.md'):
            if {'.git', '.obsidian', '99-Archive', '.claude', '.agents'} & set(f.relative_to(VAULT).parts): continue
            _STEMS[f.stem] = _STEMS.get(f.stem, 0) + 1
    return _STEMS.get(stem, 0)


def link(p, label=None):
    """Plain-name wikilink when the file name is unique in the vault (Parth 2026-12-04); full path only when two notes share it."""
    rel = p.relative_to(VAULT).with_suffix('').as_posix()
    target = p.stem if _stem_count(p.stem) <= 1 else rel
    return f'[[{target}|{label or p.stem}]]'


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
    lk = link(up, label)
    text = re.sub(r'^Up:.*$', lambda m: f'Up: {lk}', text, count=1, flags=re.M)
    # also an `up` property (Parth 2026-12-04); the Up: line stays because the checker uses it
    prop = 'up: ' + q(lk)
    if re.search(r'^up:.*$', text, re.M): return re.sub(r'^up:.*$', lambda m: prop, text, count=1, flags=re.M)
    return text.replace('\nstatus: ', '\n' + prop + '\nstatus: ', 1)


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
    if kind == 'journal': return new_journal(title, o)
    if kind == 'course': return new_course(title, slugify(title), o)
    if kind == 'pattern': return new_pattern(title, slugify(title), o)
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
        if biz_dir(slug): sys.exit(f'{biz_dir(slug).relative_to(VAULT).as_posix()} already exists')
        return new_business(title, slug, o)
    biz = biz_dir(o['business']) if kind == 'note' else biz_dir(area) if kind in BIZ_KIND_DIRS and area not in ('me', 'all') else None
    btitle = ''
    if biz:
        bn = folder_note(biz); btitle = field(frontmatter(bn)[1], 'title') if bn else biz.name
    mentor = o.get('mentor', 'mehul')
    if kind == 'note': folder = biz / o['section']
    elif biz: folder = biz / BIZ_KIND_DIRS[kind]
    else: folder = VAULT / folder_pat.format(mentor=mentor)
    up = folder_note(folder) if folder.exists() else None
    if up is None:
        if biz:
            up = make_folder_note(folder, f'{btitle} {folder.name}', folder_note(biz))
        elif fn_title:
            up = make_folder_note(folder, fn_title, folder_note(folder.parent))
        else: sys.exit(f'{folder.relative_to(VAULT).as_posix()} has no folder note; create the folder first')
    iso = TODAY.isocalendar()
    week_year, week_no = iso.year, iso.week
    asked = re.search(r'\bweek\s*0*(\d{1,2})\b', title, re.I) if kind == 'weekly-review' else None
    if asked:   # "Week 49" written on the Monday of week 50 is still week 49
        week_no = int(asked.group(1))
        week_year = iso.year - 1 if week_no > iso.week + 1 else iso.year
    name = name_pat.format(date=DAILY_FMT, slug=slug, title=title, week=f'{week_year}-W{week_no:02d}', month=TODAY.strftime('%Y-%m'),
                           dated=(DAILY_FMT + '-') if kind == 'note' and SECTIONS[o['section']] else '')
    path = folder / f'{name}.md'
    if path.exists(): sys.exit(f'{path.relative_to(VAULT).as_posix()} already exists: update it instead of making a second one')
    extra = {'summary': q(o['summary']) if o.get('summary') else None, 'area': area, 'due': o.get('due')}
    if kind == 'note': extra['type'] = SECTION_TYPE.get(o['section'], o['section'])
    text = render(template, title, extra)
    text = set_up(text, up)
    path.write_text(text, encoding='utf-8')
    print(f'created {path.relative_to(VAULT).as_posix()}')
    if not o.get('summary'): print('  -> write a one-line summary in it')
    return path


def new_business(title, slug, o):
    rel = o.get('relationship', 'own')
    if rel not in ('own', 'work-for', 'client'): sys.exit('--relationship must be own, work-for or client')
    root = ROOT_OF[rel]          # own -> 30-Ventures; work-for -> 35-Work-for-Others; client -> 35-Work-for-Others/clients
    folder = root / slug; folder.mkdir(parents=True)
    note = folder / f'{title}.md'
    note.write_text(render('business', title, {
        'summary': q(o.get('summary') or f'{title}: one line about what this business is.'),
        'relationship': rel, 'my_role': q(o.get('role', '')), 'area': slug,
    }).replace('CHANGE-ME', slug).replace('[[30-Ventures/Ventures|Ventures]]', UP_OF[rel]), encoding='utf-8')
    hot = folder / f'{title} hot.md'
    hot.write_text(set_up(render('hot', f'{title} hot', {'summary': q(f'What is live at {title} right now.')}), note),
                   encoding='utf-8')
    reg = VAULT / '90-System' / 'module-registry.md'
    t = reg.read_text(encoding='utf-8'); marker = '<!-- add.py: new modules go above this line -->'
    row = f'| {title} ({rel}) | `{root.relative_to(VAULT).as_posix()}/{slug}/` | active | {DAILY_FMT} |\n'
    reg.write_text(t.replace(marker, row + marker) if marker in t else t + '\n' + row, encoding='utf-8')
    print(f'created {note.relative_to(VAULT).as_posix()}\ncreated {hot.relative_to(VAULT).as_posix()}\nadded to module registry')
    print(f'  -> tasks for it use  --area {slug};  add a column to 20-Goals/money-scoreboard.md once it earns')
    return note


def fill():
    """Give a UUID to notes created by hand (id: empty) and set missing created/updated."""
    journal_fill()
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


# ---------- courses: 60-Learning/courses/<provider>/<course>/<Course>.md ----------
COURSES = VAULT / '60-Learning' / 'courses'
COURSE_STATES = ('planned', 'enrolled', 'attending', 'completed', 'dropped')


def new_course(title, slug, o):
    prov = o.get('provider')
    if not prov: sys.exit('course needs --provider <folder>, e.g. --provider landmark')
    prov = slugify(prov)
    pdir = COURSES / prov
    if not pdir.exists():
        make_folder_note(pdir, o.get('provider-title', prov.replace('-', ' ').title()), folder_note(COURSES))
    folder = pdir / slug
    if folder.exists(): sys.exit(f'{folder.relative_to(VAULT).as_posix()} already exists: update it instead')
    state = o.get('state', 'planned')
    if state not in COURSE_STATES: sys.exit(f'--state must be one of {COURSE_STATES}')
    folder.mkdir(parents=True)
    path = folder / f'{title}.md'
    text = render('course', title, {'summary': q(o['summary']) if o.get('summary') else None,
                                    'provider': prov, 'course_state': state})
    path.write_text(set_up(text, folder_note(pdir)), encoding='utf-8')
    print(f'created {path.relative_to(VAULT).as_posix()}')
    return path


# ---------- patterns: 10-Me/patterns/<kind>-<slug>.md (rackets, stories, filters ...) ----------
PATTERNS = VAULT / '10-Me' / 'patterns'
PATTERN_KINDS = ('story', 'racket', 'filter', 'looking-good', 'excuse', 'identity', 'winning-formula')


def new_pattern(title, slug, o):
    k = o.get('as')
    if k not in PATTERN_KINDS: sys.exit(f'pattern needs --as one of {PATTERN_KINDS}')
    sys.path.insert(0, str(Path(__file__).parent)); import patterns as pt
    pt.VAULT = VAULT; pt.JOURNAL = VAULT / '10-Me' / 'journal'; pt.PATTERNS = PATTERNS; pt.REPORT = PATTERNS / 'Pattern report.md'
    path = PATTERNS / pt.KIND_DIR[k] / f'{k}-{slug}.md'
    if list(PATTERNS.rglob(path.name)): sys.exit(f'{path.stem} already exists: add to it instead')
    if path.exists(): sys.exit(f'{path.relative_to(VAULT).as_posix()} already exists: add to it instead')
    path.parent.mkdir(parents=True, exist_ok=True)
    text = render('pattern', title, {'summary': q(o['summary']) if o.get('summary') else None, 'kind': k,
                                     'pattern_state': o.get('state', 'candidate'), 'source': q(o['source']) if o.get('source') else None})
    text = text.replace('SLUG', path.stem).replace('[[KIND-PAGE]]', f'[[10-Me/patterns/{pt.KIND_DIR[k]}/{pt.KIND_PAGE[k]}|{pt.KIND_PAGE[k]}]]')
    path.write_text(text, encoding='utf-8')
    pt.report()   # the kind page and counts now include it
    print(f'created {path.relative_to(VAULT).as_posix()}  (journal entries list it as: {path.stem})')
    return path


# ---------- journal: 10-Me/journal/YYYY/YYYY-MM/YYYY-MM-DD.md ----------
JOURNAL = VAULT / '10-Me' / 'journal'
ENTRY_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')


def journal_date(s):
    s = (s or 'today').strip().lower()
    if s == 'today': return TODAY
    if s == 'yesterday': return TODAY - datetime.timedelta(days=1)
    try: return datetime.date.fromisoformat(s)
    except ValueError: sys.exit('journal date must be today, yesterday or YYYY-MM-DD')


def date_tokens(t, d):
    """Fill the Obsidian-style {{date:...}} tokens the journal templates use, for date d."""
    for tok, val in [('{{date:dddd, D MMMM YYYY}}', f'{d:%A}, {d.day} {d:%B %Y}'), ('{{date:MMMM YYYY}}', f'{d:%B %Y}'),
                     ('{{date:YYYY-MM-DD}}', d.isoformat()), ('{{date:YYYY-MM}}', f'{d:%Y-%m}'), ('{{date:YYYY}}', f'{d:%Y}'),
                     ('{{date:dddd}}', f'{d:%A}')]:
        t = t.replace(tok, val)
    return t


def journal_period(d, unit):
    """The year note (2026/2026.md) or month note (2026/2026-11/2026-11.md); created on first use."""
    year = JOURNAL / f'{d:%Y}'
    folder, name, title = (year, f'{d:%Y}', f'{d:%Y}') if unit == 'year' else (year / f'{d:%Y-%m}', f'{d:%Y-%m}', f'{d:%B %Y}')
    note = folder / f'{name}.md'
    if note.exists(): return note
    up = JOURNAL / 'Journal.md' if unit == 'year' else journal_period(d, 'year')
    folder.mkdir(parents=True, exist_ok=True)
    t = (TPL / 'journal-period.md').read_text(encoding='utf-8')
    for k, v in {'{{title}}': title, '{{period}}': name, '{{unit}}': unit,
                 '{{list_heading}}': 'Months' if unit == 'year' else 'Days',
                 '{{list_type}}': 'journal-period' if unit == 'year' else 'journal',
                 'FOLDER-PATH': folder.relative_to(VAULT).as_posix(), '{{date:YYYY-MM-DD}}': DAILY_FMT}.items():
        t = t.replace(k, v)
    t = re.sub(r'^id:\s*$', f'id: {uuid.uuid4()}', t, count=1, flags=re.M)
    t = re.sub(r'^summary: ""$', 'summary: ' + q(f'Journal {title}: the {unit} summary and its ' + ('months.' if unit == 'year' else 'daily entries.')), t, count=1, flags=re.M)
    note.write_text(set_up(t, up), encoding='utf-8')
    print(f'created {note.relative_to(VAULT).as_posix()}')
    return note


def new_journal(when, o):
    d = journal_date(when)
    journal_period(d, 'month')
    path = JOURNAL / f'{d:%Y}' / f'{d:%Y-%m}' / f'{d.isoformat()}.md'
    if path.exists():
        print(f'{path.relative_to(VAULT).as_posix()} already exists: add to it (one entry per day)'); return path
    t = date_tokens((TPL / 'journal.md').read_text(encoding='utf-8'), d)
    t = re.sub(r'^id:\s*$', f'id: {uuid.uuid4()}', t, count=1, flags=re.M)
    t = re.sub(r'^(created|updated): .*$', lambda m: f'{m.group(1)}: "{DAILY_FMT}"', t, flags=re.M)
    if o.get('summary'): t = re.sub(r'^summary: ""$', 'summary: ' + q(o['summary']), t, count=1, flags=re.M)
    path.write_text(t, encoding='utf-8')
    print(f'created {path.relative_to(VAULT).as_posix()}')
    return path


def journal_fill():
    """Entries made with the Obsidian Daily notes button: create their missing month and year notes."""
    if not JOURNAL.exists(): return
    for p in JOURNAL.rglob('*.md'):
        if ENTRY_RE.match(p.stem): journal_period(datetime.date.fromisoformat(p.stem), 'month')


# ---------- activity log: 40-Action/activity/YYYY-MM-DD.md, one line per thing done in the brain ----------
def log_activity(text, o):
    """Add one line to today's activity log: what Parth did in the brain with an AI and where it was saved (Parth 2026-12-14)."""
    text = ' '.join(text.split())
    if not text: sys.exit('log needs a line of text')
    area = o.get('area')
    if area and area not in areas(): sys.exit(f'--area must be one of {areas()}')
    ACTIVITY.mkdir(parents=True, exist_ok=True)
    up = folder_note(ACTIVITY) or make_folder_note(ACTIVITY, 'Activity log', folder_note(ACTIVITY.parent))
    path = ACTIVITY / f'{DAILY_FMT}.md'
    if not path.exists():
        path.write_text(set_up(render('activity', f'Activity {DAILY_FMT}', {
            'date': DAILY_FMT, 'summary': q(f'What happened in the brain on {DAILY_FMT}: every talk with an AI and where it was saved.'),
        }), up), encoding='utf-8')
        print(f'created {path.relative_to(VAULT).as_posix()}')
    t = path.read_text(encoding='utf-8').rstrip('\n')
    tag = f'**{area}** · ' if area and area not in ('me', 'all') else ''
    t = re.sub(r'^updated:.*$', f'updated: "{DAILY_FMT}"', t, count=1, flags=re.M) + f'\n- {datetime.datetime.now():%H:%M} · {tag}{text}\n'
    path.write_text(t, encoding='utf-8')
    print(f'logged in {path.relative_to(VAULT).as_posix()}')


def kinds():
    print(f'{"kind":15} {"goes to":40} file name')
    for k, (tpl, folder, name, _, needs) in KINDS.items():
        if k in BIZ_KIND_DIRS: folder = f'<business>/{BIZ_KIND_DIRS[k]} (me, all: {folder})'
        print(f'{k:15} {folder.replace("{bizroot}", "30-Ventures|35-Work-for-Others[/clients]"):40} {name}.md' + ('   (needs --area)' if needs else ''))
    print(f'\nareas: {", ".join(areas())}\nsections for "note": {", ".join(SECTIONS)}\nlog: add.py log "what happened" -> {ACTIVITY.relative_to(VAULT).as_posix()}/{DAILY_FMT}.md')


def options(args):
    """Split '--key value' options from the plain words (options may come before or after the title)."""
    opts, rest, i = {}, [], 0
    while i < len(args):
        if args[i].startswith('--'):
            if i + 1 >= len(args): sys.exit(f'option {args[i]} needs a value')
            opts[args[i][2:]] = args[i + 1]; i += 2
        else: rest.append(args[i]); i += 1
    return opts, rest


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    if a[0] == 'kinds': kinds()
    elif a[0] == 'fill': fill()
    elif a[0] == 'new' and len(a) == 2 and a[1] == 'journal': new_journal('today', {})
    elif a[0] == 'new' and len(a) >= 3:
        # Options may come before or after the title (the guide writes `note --business <b> --section ...`).
        opts, rest = options(a[2:])
        if len(rest) != 1: sys.exit(f'give exactly one title in quotes (got {len(rest)}: {rest})')
        new(a[1], rest[0], opts)
    elif a[0] == 'log' and len(a) >= 2:
        opts, rest = options(a[1:])
        log_activity(' '.join(rest), opts)
    else: print(__doc__); sys.exit(2)
