"""Parth's pattern report: how often each story, racket, filter, excuse ... ran, by week, month and year.

  python 90-System/tools/patterns.py report    rebuild 10-Me/patterns/Pattern report.md and the kind pages
                                               (rackets/Rackets.md, stories/Stories.md, ...) from the journal and the pattern notes
  python 90-System/tools/patterns.py status    read-only: is the report up to date?

Source of truth: each journal entry's `patterns:` (ran today), `patterns_handled:` (caught it and took the new action)
and `promises_made` / `promises_kept`. The report and the kind pages are generated: never edit them by hand. Writes only those files.
Requires: Python 3.12, PyYAML 6.x.
"""
import datetime, hashlib, json, os, re, sys, uuid
from collections import Counter
from pathlib import Path
import yaml

VAULT = Path(os.environ.get('BRAIN_VAULT') or Path(__file__).resolve().parents[2])
JOURNAL = VAULT / '10-Me' / 'journal'
PATTERNS = VAULT / '10-Me' / 'patterns'
REPORT = PATTERNS / 'Pattern report.md'
ENTRY_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
KINDS = [('racket', 'Rackets'), ('story', 'Stories'), ('excuse', 'Excuses and assumptions'), ('filter', 'Listening filters'),
         ('looking-good', 'Looking good / avoiding looking bad'), ('identity', 'Identity (genesis)'), ('winning-formula', 'Winning formula')]
KIND_DIR = {'racket': 'rackets', 'story': 'stories', 'excuse': 'excuses', 'filter': 'filters', 'looking-good': 'looking-good',
            'identity': 'identity', 'winning-formula': 'winning-formula'}   # 10-Me/patterns/<dir>/<kind>-<name>.md
KIND_PAGE = {'racket': 'Rackets', 'story': 'Stories', 'excuse': 'Excuses', 'filter': 'Filters', 'looking-good': 'Looking good',
             'identity': 'Identity', 'winning-formula': 'Winning formula'}   # one generated page per kind, in its folder
QUIET_DAYS = 30   # a pattern that has not run for this long is a candidate for "dissolving"


def meta_of(p):
    t = p.read_text(encoding='utf-8')
    if not t.startswith('---'): return {}
    end = t.find('\n---', 3)
    try: return yaml.safe_load(t[3:end]) or {}
    except yaml.YAMLError: return {}


def entries():
    out = []
    if not JOURNAL.exists(): return out
    for p in sorted(JOURNAL.rglob('*.md')):
        if not ENTRY_RE.match(p.stem): continue
        m = meta_of(p)
        if m.get('type') != 'journal': continue
        num = lambda v: v if isinstance(v, int) else None
        out.append({'date': datetime.date.fromisoformat(p.stem), 'path': p, 'patterns': list(m.get('patterns') or []),
                    'handled': list(m.get('patterns_handled') or []), 'made': num(m.get('promises_made')), 'kept': num(m.get('promises_kept')), 'written': bool(m.get('summary'))})
    return out


def patterns():
    out = {}
    if not PATTERNS.exists(): return out
    for p in sorted(PATTERNS.rglob('*.md')):
        m = meta_of(p)
        if m.get('type') == 'pattern':
            out[p.stem] = {'title': m.get('title') or p.stem, 'kind': m.get('kind'), 'state': m.get('pattern_state'), 'first_seen': str(m.get('first_seen') or ''),
                           'path': p, 'rel': p.relative_to(VAULT).with_suffix('').as_posix()}
    return out


def fingerprint(es, ps):
    data = [[str(e['date']), e['patterns'], e['handled'], e['made'], e['kept'], e['written']] for e in es]
    data.append(sorted([k, v['rel'], hashlib.sha256(v['path'].read_bytes()).hexdigest()] for k, v in ps.items()))   # kind pages copy the notes
    return hashlib.sha256(json.dumps(data, ensure_ascii=False).encode()).hexdigest()[:16]


def link(stem, ps):
    return f"[[{ps[stem]['rel']}\\|{ps[stem]['title']}]]" if stem in ps else f'`{stem}` (no note)'


def link_plain(stem, ps):
    return f"[[{ps[stem]['rel']}|{ps[stem]['title']}]]" if stem in ps else f'`{stem}`'


def counts(es):
    ran, caught = Counter(), Counter()
    for e in es:
        ran.update(set(e['patterns'])); caught.update(set(e['handled']))
    return ran, caught


def integrity(es):
    made = sum(e['made'] or 0 for e in es); kept = sum(e['kept'] or 0 for e in es)
    return f'{kept}/{made} ({round(100 * kept / made)}%)' if made else '—'


def top(ran, ps, kind):
    best = [(n, s) for s, n in ran.items() if ps.get(s, {}).get('kind') == kind]
    if not best: return '—'
    n, s = max(best, key=lambda x: (x[0], x[1]))
    return f'{link(s, ps)} ×{n}'


def month_key(d): return f'{d:%Y-%m}'
def week_key(d): y, w, _ = d.isocalendar(); return f'{y}-W{w:02d}'


def build(today=None):
    today = today or datetime.date.today()
    es, ps = entries(), patterns()
    periods = [('This week', week_key(today), lambda e: week_key(e['date']) == week_key(today)),
               ('This month', f'{today:%B %Y}', lambda e: month_key(e['date']) == month_key(today)),
               ('This year', f'{today:%Y}', lambda e: e['date'].year == today.year),
               ('All time', 'since ' + (str(es[0]['date']) if es else '—'), lambda e: True)]
    L = []
    w = L.append
    w('Up: [[10-Me/patterns/Patterns|Patterns]]\n')
    w('# Pattern report\n')
    w(f'**Generated from the journal by `patterns.py report` on {today}. Do not edit by hand.** '
      f'{sum(e["written"] for e in es)} journal days written' + (f' ({es[0]["date"]} → {es[-1]["date"]}).' if any(e["written"] for e in es) else '.') +
      ' "Ran" = days the pattern showed up. "Caught" = days I caught it and took the new action.\n')

    w('## At a glance')
    w('| Period | Days journaled | Patterns ran | Caught | Top racket | Top story | Top excuse | Integrity (kept/made) |')
    w('|---|---|---|---|---|---|---|---|')
    for name, label, f in periods:
        sel = [e for e in es if f(e)]
        ran, caught = counts(sel)
        w(f'| **{name}** ({label}) | {sum(e["written"] for e in sel)} | {sum(ran.values())} | {sum(caught.values())} | {top(ran, ps, "racket")} | '
          f'{top(ran, ps, "story")} | {top(ran, ps, "excuse")} | {integrity(sel)} |')
    w('')

    sel = {name: counts([e for e in es if f(e)]) for name, _, f in periods}
    last = {}
    for e in es:
        for s in e['patterns']: last[s] = e['date']
    w('## Most run, by kind')
    w('Sorted by how often each ran in all time. Focus next week on the top one, and plan its new action before it runs again.\n')
    for kind, label in KINDS:
        stems = sorted({s for s, v in ps.items() if v['kind'] == kind} | {s for s in sel['All time'][0] if ps.get(s, {}).get('kind') == kind},
                       key=lambda s: (-sel['All time'][0][s], s))
        if not stems: continue
        w(f'### {label}')
        w('| Pattern | Week | Month | Year | All time | Caught (all time) | Last ran | State |')
        w('|---|---|---|---|---|---|---|---|')
        for s in stems:
            r = [sel[n][0][s] for n, _, _ in periods]
            w(f"| {link(s, ps)} | {r[0]} | {r[1]} | {r[2]} | {r[3]} | {sel['All time'][1][s]} | {last.get(s, '—')} | {ps.get(s, {}).get('state', '—')} |")
        w('')
    unknown = sorted(s for s in sel['All time'][0] if s not in ps)
    if unknown: w('**In the journal but without a note:** ' + ', '.join(f'`{s}`' for s in unknown) + '\n')

    months = []
    d = today.replace(day=1)
    for _ in range(6):
        months.insert(0, d); d = (d - datetime.timedelta(days=1)).replace(day=1)
    w('## Month by month (last 6 months)')
    w('How many days each pattern ran. A pattern getting weaker = the new action is working.\n')
    w('| Pattern | ' + ' | '.join(f'{m:%b %Y}' for m in months) + ' | Trend |')
    w('|---|' + '---|' * len(months) + '---|')
    any_row = False
    for s in sorted(sel['All time'][0], key=lambda s: (-sel['All time'][0][s], s)):
        row = [sum(1 for e in es if s in e['patterns'] and month_key(e['date']) == month_key(m)) for m in months]
        if not any(row): continue
        any_row = True
        trend = '↓ weaker' if row[-1] < row[-2] else ('↑ stronger' if row[-1] > row[-2] else '→ same')
        w(f'| {link(s, ps)} | ' + ' | '.join(str(x) for x in row) + f' | {trend} |')
    if not any_row: w('| *(no patterns recorded yet)* |' + ' |' * len(months) + ' |')
    w('')

    w('## Integrity by week (last 8 weeks)')
    w('| Week | Days journaled | Promises kept / made |')
    w('|---|---|---|')
    for i in range(7, -1, -1):
        wk = week_key(today - datetime.timedelta(weeks=i))
        s_ = [e for e in es if week_key(e['date']) == wk]
        w(f'| {wk} | {sum(e["written"] for e in s_)} | {integrity(s_)} |')
    w('')

    w(f'## Quiet for {QUIET_DAYS}+ days')
    quiet = [s for s, v in ps.items() if v['state'] in ('active', 'dissolving') and s in last and (today - last[s]).days >= QUIET_DAYS]
    w('\n'.join(f'- {link_plain(s, ps)}: last ran {last[s]}. Ready for `dissolving` or `dissolved`?' for s in sorted(quiet)) or
      '- None yet.')
    cands = sorted(s for s, v in ps.items() if v['state'] == 'candidate')
    w('\n## Waiting for my confirmation (candidates)')
    w('\n'.join(f'- {link_plain(s, ps)}' for s in cands) or '- None.')
    for kind, label in KINDS: kind_page(kind, label, today, es, ps, sel, periods, last)
    return '\n'.join(L) + '\n', fingerprint(es, ps)


# ---------- kind pages: one readable page per kind (rackets/Rackets.md ...), generated ----------
SHOW = [('What happens', 'What happens'), ('The story I tell myself', 'Story'), ('What it costs me', 'Cost'),
        ('What I get from it (payoff)', 'Payoff'), ('Where it comes from (root)', 'Root'), ('New action instead', 'New action')]
LOG_LINES = 5   # newest log lines shown per pattern on its kind page (the full log stays in the pattern note)


def sections(path):
    """{heading: text} of a pattern note, without HTML comments, code blocks or 'not recorded yet' placeholders."""
    t = path.read_text(encoding='utf-8')
    t = t[t.find('\n---', 3) + 4:] if t.startswith('---') else t
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S); t = re.sub(r'```.*?```', '', t, flags=re.S)
    out = {}
    for block in re.split(r'^## ', t, flags=re.M)[1:]:
        head, _, body = block.partition('\n')
        lines = [l for l in body.strip().splitlines() if l.strip() and not l.strip().startswith('*Not recorded yet') and not l.strip().startswith('*Not known yet')]
        out[head.strip()] = '\n'.join(lines).strip()
    return out


def kind_page(kind, label, today, es, ps, sel, periods, last):
    folder = PATTERNS / KIND_DIR[kind]; folder.mkdir(parents=True, exist_ok=True)
    page = folder / f'{KIND_PAGE[kind]}.md'
    old = meta_of(page) if page.exists() else {}
    stems = sorted((s for s, v in ps.items() if v['kind'] == kind), key=lambda s: (-sel['All time'][0][s], s))
    L = [f"---\nid: {old.get('id') or uuid.uuid4()}\ntitle: {KIND_PAGE[kind]}\ntype: registry\n"
         f'summary: "All my {label.lower()} on one page: what each one is, its new action, how often it ran and its latest log. Generated by patterns.py."\n'
         f"generated: {today}\nstatus: active\ncreated: {old.get('created') or today}\nupdated: {today}\nvisibility: private\n---",
         'Up: [[10-Me/patterns/Patterns|Patterns]]\n', f'# {KIND_PAGE[kind]}\n',
         f'**All my {label.lower()} on one page.** Generated every night by `patterns.py report`, so don\'t edit it here: '
         'each pattern\'s own note (linked below) is the one to change. Meaning: '
         f'[[60-Learning/courses/landmark/forum/distinctions|distinctions]]. All counts: [[10-Me/patterns/Pattern report|Pattern report]].\n']
    if not stems:
        L.append(f'No {label.lower()} recorded yet. The first one is created when it shows up in the journal.\n')
    else:
        L.append('| Pattern | Week | Month | Year | All time | Caught | Last ran | State |')
        L.append('|---|---|---|---|---|---|---|---|')
        for s in stems:
            r = [sel[n][0][s] for n, _, _ in periods]
            L.append(f"| {link(s, ps)} | {r[0]} | {r[1]} | {r[2]} | {r[3]} | {sel['All time'][1][s]} | {last.get(s, '—')} | {ps[s]['state']} |")
        L.append('')
        for s in stems:
            sec = sections(ps[s]['path'])
            L.append(f"## {ps[s]['title']}")
            L.append(f"Ran **{sel['All time'][0][s]}×** (this month {sel['This month'][0][s]}×), caught {sel['All time'][1][s]}×. "
                     f"State: `{ps[s]['state']}` · full note: {link_plain(s, ps)}\n")
            for head, short in SHOW:
                if not sec.get(head): continue
                if sec[head].lstrip().startswith('- '): L.append(f'**{short}:**'); L.append(sec[head] + '\n')   # a list: label on its own line
                else: L.append(f'**{short}:** ' + sec[head].replace('\n', '  \n') + '\n')
            log = [l for l in sec.get('Log', '').splitlines() if l.lstrip().startswith('- ')]
            if log:
                L.append(f'**Latest log** ({min(len(log), LOG_LINES)} of {len(log)}):')
                L.extend(log[-LOG_LINES:]); L.append('')
    page.write_text('\n'.join(L) + '\n', encoding='utf-8')


def report():
    body, fp = build()
    old = meta_of(REPORT) if REPORT.exists() else {}
    today = datetime.date.today().isoformat()
    fm = (f"---\nid: {old.get('id') or uuid.uuid4()}\ntitle: Pattern report\ntype: registry\n"
          f'summary: "How often each story, racket, filter and excuse ran, by week, month, year and all time, plus integrity. Generated from the journal by patterns.py."\n'
          f"data_fingerprint: {fp}\ngenerated: {today}\nstatus: active\ncreated: {old.get('created') or today}\nupdated: {today}\nvisibility: private\n---\n")
    PATTERNS.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(fm + body, encoding='utf-8')
    print(f'wrote {REPORT.relative_to(VAULT).as_posix()}')


def stale():
    """'' if the report matches the journal, else the reason (used by brain.py check)."""
    if not REPORT.exists(): return 'missing: run python 90-System/tools/patterns.py report'
    if any(not (PATTERNS / KIND_DIR[k] / f'{KIND_PAGE[k]}.md').exists() for k in KIND_DIR):
        return 'a kind page is missing: run python 90-System/tools/patterns.py report'
    if str(meta_of(REPORT).get('data_fingerprint')) != fingerprint(entries(), patterns()):
        return 'out of date with the journal: run python 90-System/tools/patterns.py report'
    return ''


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['report']: report()
    elif a == ['status']: print(stale() or 'pattern report is up to date')
    else: print(__doc__); sys.exit(2)
