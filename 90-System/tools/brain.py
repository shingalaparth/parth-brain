"""Parth's Brain maintenance tool.

  python 90-System/tools/brain.py check     read-only validation; exit 1 on errors, 0 if clean (warnings allowed)

Checks: YAML frontmatter parses (safe_load) · required properties per type · unique UUID ids · valid status/state/visibility/stage/relationship · summary present (warn) ·
done tasks have evidence + verification · every wikilink / markdown link resolves (vault-path, spaces, Unicode, Windows separators,
ambiguous bare names) · orphans (notes nobody links to) · every link goes both ways (links.py) · business tasks/projects/decisions in their
business folder · AI skills + people status (skills.py / people.py status) · no writes outside the vault (this tool never writes).
Requires: Python 3.12, PyYAML 6.x.
"""
import os, re, sys, uuid
from pathlib import Path
import yaml

VAULT = Path(__file__).resolve().parents[2]
SKIP_DIRS = {'.git', '.obsidian', '.trash', '99-Archive', '.claude', '.agents'}   # .claude/.agents = AI skill files, not notes
TEMPLATE_DIR = '90-System/templates'
ROOT_OK = {'AGENTS.md', 'CLAUDE.md', 'README.md', 'MAP.md', 'HOT.md', 'HOME.md', 'HOW TO USE.md'}
RAW_FILE = VAULT / '90-System' / 'raw-imports.txt'
RAW = [l.strip().rstrip('/') + '/' for l in (RAW_FILE.read_text(encoding='utf-8').splitlines() if RAW_FILE.exists() else []) if l.strip() and not l.startswith('#')]
def is_raw(r): return any(r.startswith(x) for x in RAW)
COMMON = ['id', 'title', 'type', 'status', 'created', 'updated', 'visibility']
BY_TYPE = {'task': ['state', 'owner', 'project', 'completion', 'verification'], 'project': ['state', 'owner', 'completion'],
           'goal': ['outcome', 'measure'], 'decision': ['reason', 'approved_by', 'effective'], 'learning': ['source', 'interpretation'],
           'source': ['origin', 'captured', 'classification'], 'business': ['relationship', 'business_owner', 'my_role', 'stage', 'area'],
           'idea': ['stage'], 'journal': ['date'], 'journal-period': ['period', 'unit'],
           'course': ['provider', 'course_state'], 'pattern': ['kind', 'pattern_state', 'first_seen'], 'activity': ['date']}
STATUS = {'active', 'stale', 'archived'}; VIS = {'private', 'shareable'}
STATES = {'todo', 'doing', 'blocked', 'verify', 'done', 'canceled'}; VERIF = {'reported', 'verified', 'none'}
STAGES = {'', 'idea', 'testing', 'building', 'scaling', 'paused', 'closed'}; RELS = {'own', 'work-for', 'client'}
TYPES = {'index', 'hot', 'dashboard', 'business', 'idea', 'person', 'goal', 'scoreboard', 'task', 'project', 'decision', 'review',
         'daily', 'learning', 'mentor', 'mentor-session', 'method', 'note', 'context', 'evidence', 'strategy', 'execution', 'source',
         'profile', 'history', 'registry', 'rules', 'schema', 'guide', 'journal', 'journal-period', 'course', 'pattern',
         'script', 'activity'}   # add a new type here AND in 90-System/schema.md
BIZ_ROOTS = {'30-Ventures': 'own', '35-Work-for-Others': 'work-for', '35-Work-for-Others/clients': 'client'}   # folder -> its relationship
BIZ_ROOTS.update({f'30-Ventures/{p.parent.name}/clients': 'client' for p in sorted((VAULT / '30-Ventures').glob('*/clients'))
                  if p.is_dir() and not p.parent.name.startswith('_')})   # a venture's clients, one module each (Parth 2026-12-15)
BIZ_ROOTS.update({f'35-Work-for-Others/samaj-seva/{g}': 'work-for' for g in ('friends', 'family', 'community')})   # one folder per person
def biz_root(r):   # '35-Work-for-Others/clients/trivara/Trivara.md' -> '35-Work-for-Others/clients'
    return next((k for k in sorted(BIZ_ROOTS, key=len, reverse=True) if r.startswith(k + '/') and r.count('/') == k.count('/') + 2), None)
def area_values():   # venture, work-for and client folder names + me + all
    return {p.name for r in BIZ_ROOTS if (VAULT / r).exists() for p in (VAULT / r).iterdir()
            if p.is_dir() and not p.name.startswith('_') and p.name != 'clients'} | {'me', 'all'}
KIND_DIRS = {'task': 'tasks', 'project': 'projects', 'decision': 'decisions'}
def home_dir(kind_dir, area):   # where a task/project/decision with this area must live (Parth 2026-12-14)
    if area in ('me', 'all'): return f'40-Action/{kind_dir}'
    return next((f'{k}/{area}/{kind_dir}' for k in sorted(BIZ_ROOTS, key=len, reverse=True) if (VAULT / k / area).is_dir()), None)
def in_home(r, kind, want):   # its own section, or the same section inside a project folder; a project note may be its folder's own note
    here, (home, section) = Path(r).parent.as_posix(), want.rsplit('/', 1)
    inside = re.escape(home) + r'(/projects/[^/]+)+'
    return here == want or bool(re.fullmatch(f'{inside}/{section}', here)) or (kind == 'project' and bool(re.fullmatch(inside, here)))
ACTIVITY_PATH = re.compile(r'^40-Action/activity/(\d{4}-\d{2}-\d{2})\.md$')
JOURNAL_PATH = re.compile(r'^10-Me/journal/(\d{4})/(\d{4}-\d{2})/(\d{4}-\d{2}-\d{2})\.md$')
def journal_errors(r, meta, areas):   # one entry per day, filed as 10-Me/journal/YYYY/YYYY-MM/YYYY-MM-DD.md
    e, m, d = [], JOURNAL_PATH.match(r), str(meta.get('date', ''))
    if not m or not (m.group(3).startswith(m.group(2)) and m.group(2).startswith(m.group(1))):
        e.append(f'{r}: a journal entry must be 10-Me/journal/YYYY/YYYY-MM/YYYY-MM-DD.md')
    elif d != m.group(3): e.append(f'{r}: journal date {d} does not match the file name')
    for k in ('mood', 'energy'):
        v = meta.get(k)
        if v not in (None, '') and v not in (1, 2, 3, 4, 5): e.append(f'{r}: {k} must be 1-5 (or empty)')
    for a in meta.get('areas') or []:
        if a not in areas: e.append(f'{r}: journal area "{a}" is not a venture/client folder, me or all')
    if meta.get('visibility') != 'private': e.append(f'{r}: journal entries are always visibility: private')
    for p in meta.get('patterns') or []:
        if not list((VAULT / '10-Me' / 'patterns').rglob(f'{p}.md')): e.append(f'{r}: pattern "{p}" has no note in 10-Me/patterns (add.py new pattern)')
    for p in meta.get('patterns_handled') or []:
        if p not in (meta.get('patterns') or []): e.append(f'{r}: patterns_handled "{p}" is not in patterns (a pattern can only be caught on a day it ran)')
    made, kept = meta.get('promises_made'), meta.get('promises_kept')
    for k, v in (('promises_made', made), ('promises_kept', kept)):
        if v not in (None, '') and (not isinstance(v, int) or v < 0): e.append(f'{r}: {k} must be a whole number (or empty)')
    if isinstance(made, int) and isinstance(kept, int) and kept > made: e.append(f'{r}: promises_kept is more than promises_made')
    return e
PATTERN_KINDS = {'story', 'racket', 'filter', 'looking-good', 'excuse', 'identity', 'winning-formula'}
KIND_DIR = {'racket': 'rackets', 'story': 'stories', 'excuse': 'excuses', 'filter': 'filters', 'looking-good': 'looking-good',
            'identity': 'identity', 'winning-formula': 'winning-formula'}   # same as patterns.py
PATTERN_STATES = {'candidate', 'active', 'dissolving', 'dissolved'}
COURSE_STATES = ('planned', 'enrolled', 'attending', 'completed', 'dropped')
def pattern_errors(r, meta):   # 10-Me/patterns/<kind>-<slug>.md
    e = []
    if meta.get('kind') not in PATTERN_KINDS: e.append(f'{r}: pattern kind must be one of {", ".join(sorted(PATTERN_KINDS))}')
    elif not (r.startswith(f'10-Me/patterns/{KIND_DIR[meta["kind"]]}/') and Path(r).stem.startswith(meta['kind'] + '-')):
        e.append(f'{r}: a {meta["kind"]} pattern must be 10-Me/patterns/{KIND_DIR[meta["kind"]]}/{meta["kind"]}-<name>.md')
    if meta.get('pattern_state') not in PATTERN_STATES: e.append(f'{r}: pattern_state must be one of {", ".join(sorted(PATTERN_STATES))}')
    return e
def journal_warns(r, meta):
    return [f'{r}: person "{p}" has no note in 15-People (add.py new person)' for p in meta.get('people') or []
            if not (VAULT / '15-People' / f'{p}.md').exists()]
WIKI = re.compile(r'(!?)\[\[([^\]|#^]+)(?:[#^][^\]|]*)?(?:\|[^\]]*)?\]\]')
MDLINK = re.compile(r'\[[^\]]*\]\(([^)\s]+?)\)')

def rel(p): return p.relative_to(VAULT).as_posix()

def files():
    for root, dirs, fs in os.walk(VAULT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in fs: yield Path(root) / f

def frontmatter(text):
    if not text.startswith('---'): return None, text
    end = text.find('\n---', 3)
    if end < 0: return None, text
    return yaml.safe_load(text[3:end]) or {}, text[end + 4:]

def check():
    errs, warns = [], []
    all_files = list(files())
    by_rel = {rel(p).lower(): p for p in all_files}
    arch = VAULT / '99-Archive'   # archived versions are not checked, but a full-path link to one ("Older version: [[99-Archive/…]]") resolves
    if arch.exists(): by_rel.update({rel(p).lower(): p for p in arch.rglob('*.md')})
    by_stem = {}
    for p in all_files:
        by_stem.setdefault(p.stem.lower(), []).append(p); by_stem.setdefault(p.name.lower(), []).append(p)
    ids, inbound = {}, {rel(p): 0 for p in all_files if p.suffix == '.md'}
    has_up = set()   # a note with a working Up: link is connected; folder notes list their notes automatically
    AREAS = area_values()

    def resolve(target, src):
        t = target.strip().rstrip('\\').replace('\\', '/')   # rstrip: the '\|' escape Obsidian needs inside tables
        cands = [t, t + '.md'] if not t.lower().endswith(('.md', '.base', '.csv', '.png', '.jpg', '.pdf')) else [t]
        for c in cands:  # vault-path
            if c.lower() in by_rel: return by_rel[c.lower()]
        for c in cands:  # relative to the note
            q = (src.parent / c).resolve()
            if q.exists() and VAULT in q.parents: return q
        hits = by_stem.get(Path(t).name.lower(), []) or by_stem.get(t.lower(), [])
        if len(hits) == 1: return hits[0]
        if len(hits) > 1: return 'AMBIGUOUS'
        return None

    for p in all_files:
        if p.suffix != '.md': continue
        r = rel(p)
        text = p.read_text(encoding='utf-8')
        try: meta, body = frontmatter(text)
        except yaml.YAMLError as e:
            if is_raw(r): continue
            errs.append(f'{r}: YAML error {e}'); continue
        is_tpl = r.startswith(TEMPLATE_DIR)
        raw_copy = is_raw(r)
        if not is_tpl and not raw_copy and r not in ROOT_OK - {'MAP.md', 'HOT.md', 'HOME.md', 'HOW TO USE.md'}:
            if meta is None: errs.append(f'{r}: no frontmatter'); meta = {}
            else:
                for k in COMMON:
                    if k not in meta or meta[k] in (None, ''): errs.append(f'{r}: missing {k}')
                for k in BY_TYPE.get(meta.get('type'), []):
                    if k not in meta or meta[k] is None: errs.append(f'{r}: {meta.get("type")} missing {k}')
                i = str(meta.get('id', ''))
                try: uuid.UUID(i)
                except ValueError: errs.append(f'{r}: id is not a UUID')
                if i in ids: errs.append(f'{r}: duplicate id with {ids[i]}')
                ids[i] = r
                if meta.get('status') not in STATUS: errs.append(f'{r}: bad status {meta.get("status")}')
                if meta.get('visibility') not in VIS: errs.append(f'{r}: bad visibility')
                if meta.get('type') == 'task':
                    if meta.get('state') not in STATES: errs.append(f'{r}: bad task state {meta.get("state")}')
                    if meta.get('verification') not in VERIF: errs.append(f'{r}: bad verification')
                    if meta.get('state') == 'done' and not meta.get('evidence'): errs.append(f'{r}: done without evidence')
                    if meta.get('state') == 'blocked' and not meta.get('waiting_on'): warns.append(f'{r}: blocked without waiting_on')
                if meta.get('type') in ('business', 'idea') and (meta.get('stage') or '') not in STAGES: errs.append(f'{r}: bad stage {meta.get("stage")}')
                if meta.get('type') == 'business' and meta.get('relationship') not in RELS: errs.append(f'{r}: bad relationship')
                if meta.get('type') == 'business' and meta.get('relationship') in RELS and biz_root(r) and BIZ_ROOTS[biz_root(r)] != meta.get('relationship'):
                    want = ' or '.join(f'{k}/' for k, v in BIZ_ROOTS.items() if v == meta.get('relationship'))
                    errs.append(f'{r}: relationship "{meta.get("relationship")}" belongs in {want}')
                if not meta.get('summary') and meta.get('type') != 'source': warns.append(f'{r}: no summary (one line: what this file holds)')
                if 'Up:' not in body and r not in ROOT_OK: warns.append(f'{r}: no Up: link')
                if meta.get('type') not in TYPES: warns.append(f'{r}: unknown type "{meta.get("type")}" (allowed types: 90-System/schema.md)')
                if meta.get('area') not in (None, '') and meta.get('area') not in AREAS:
                    errs.append(f'{r}: area "{meta.get("area")}" is not a business folder (use one of: {", ".join(sorted(AREAS))})')
                if meta.get('type') in ('task', 'project', 'decision') and not meta.get('area'): warns.append(f'{r}: {meta.get("type")} has no area')
                if meta.get('type') in KIND_DIRS and meta.get('area') in AREAS:
                    want = home_dir(KIND_DIRS[meta['type']], meta['area'])
                    if want and not in_home(r, meta['type'], want):
                        errs.append(f'{r}: a {meta["type"]} for {meta["area"]} belongs in {want}/ (business work lives in its own folder)')
                if meta.get('type') == 'activity':
                    m = ACTIVITY_PATH.match(r)
                    if not m: errs.append(f'{r}: an activity log must be 40-Action/activity/YYYY-MM-DD.md')
                    elif str(meta.get('date', '')) != m.group(1): errs.append(f'{r}: activity date {meta.get("date")} does not match the file name')
                if meta.get('type') == 'journal': errs.extend(journal_errors(r, meta, AREAS)); warns.extend(journal_warns(r, meta))
                if meta.get('type') == 'pattern': errs.extend(pattern_errors(r, meta))
                if meta.get('type') == 'course' and meta.get('course_state') not in COURSE_STATES:
                    errs.append(f'{r}: course_state must be one of {", ".join(COURSE_STATES)}')
                up = re.search(r'^Up:.*?\[\[([^\]|#]+)', body, re.M)
                if up and resolve(up.group(1), p) not in (None, 'AMBIGUOUS'): has_up.add(r)
        scan = '' if is_tpl else re.sub(r'`[^`\n]*`', '', text)   # ignore links shown as code
        is_source = (meta or {}).get('type') == 'source'           # source copies stay unchanged: their old links only warn
        report = warns if (is_source or raw_copy) else errs
        if raw_copy: scan = ''   # raw copies keep the source vault's links; not validated here
        for m in WIKI.finditer(scan):
            hit = resolve(m.group(2), p)
            if hit == 'AMBIGUOUS': report.append(f'{r}: ambiguous link [[{m.group(2)}]] — use the vault path')
            elif hit is None: report.append(f'{r}: broken link [[{m.group(2)}]]')
            else:
                k = rel(hit)
                if k in inbound and k != r: inbound[k] += 1
        for m in MDLINK.finditer(scan):
            t = m.group(1)
            if re.match(r'^[a-z]+:', t, re.I) or t.startswith('#'): continue
            hit = resolve(t.split('#')[0].replace('%20', ' '), p)
            if hit in (None, 'AMBIGUOUS'): report.append(f'{r}: broken markdown link ({t})')
            else:
                k = rel(hit)
                if k in inbound and k != r: inbound[k] += 1
    for k, n in inbound.items():
        if n == 0 and k not in has_up and k not in ROOT_OK and not is_raw(k) and not k.startswith(TEMPLATE_DIR) and not k.startswith('40-Action/daily/'):
            warns.append(f'{k}: orphan (no note links to it)')
    try:   # skills: registry, Mehul updates, Codex link (read-only)
        sys.path.insert(0, str(Path(__file__).parent)); import skills
        warns += [f'skills: {m}' for m in skills.status(quiet=True)]
        import people
        warns += [f'people: {m}' for m in people.status(quiet=True)]
    except Exception as e: warns.append(f'skills: check failed ({e})')
    try:   # the pattern report must match the journal (patterns.py)
        import importlib.util as _iu
        _sp = _iu.spec_from_file_location('patterns', Path(__file__).with_name('patterns.py')); _pm = _iu.module_from_spec(_sp); _sp.loader.exec_module(_pm)
        _pm.VAULT, _pm.JOURNAL, _pm.PATTERNS = VAULT, VAULT / '10-Me' / 'journal', VAULT / '10-Me' / 'patterns'; _pm.REPORT = _pm.PATTERNS / 'Pattern report.md'
        _why = _pm.stale()
        if _why: warns.append(f'10-Me/patterns/Pattern report.md: {_why}')
    except Exception as _e: warns.append(f'pattern report not checked: {_e}')
    try:   # learning use links must match on both sides (learning.py)
        sys.path.insert(0, str(Path(__file__).parent)); import learning
        errs += learning.problems()
    except Exception as _e: warns.append(f'learning links not checked: {_e}')
    try:   # one thing, one folder (modules.py, Parth 2026-12-15)
        import modules
        errs += modules.problems(); warns += modules.lookalikes()
    except Exception as _e: warns.append(f'modules not checked: {_e}')
    try:   # every link goes both ways (links.py, Parth 2026-12-14)
        import links
        errs += links.problems()
    except Exception as _e: warns.append(f'two-way links not checked: {_e}')
    for w in warns: print('WARN ', w)
    for e in errs: print('ERROR', e)
    print(f'checked {sum(1 for p in all_files if p.suffix == ".md")} notes · {len(errs)} errors · {len(warns)} warnings')
    return 1 if errs else 0

if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] != 'check':
        print(__doc__); sys.exit(2)
    sys.exit(check())
