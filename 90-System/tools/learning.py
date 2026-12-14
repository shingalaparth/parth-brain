"""Learning -> use tracker (Parth 2026-11-27): which learning, which part, used where.

  python 90-System/tools/learning.py status [--business <b>]   what is used and what is not (read-only)
  python 90-System/tools/learning.py use --learning <note> --parts P1,P3 --business <b> --work <note> --how "one line" [--result "..."]
  python 90-System/tools/learning.py check                     read-only: both sides of every link match (brain.py runs this too)

Learning notes (60-Learning/) list reusable parts under "## Parts you can use" (P1, P2, ...; never renumber a part).
`use` writes all three places at once:
  1. <business folder>/<Business> learning used.md   the business's one log: used and not used yet (created on first use)
  2. the learning note, "## Where I used it"
  3. the work note, "## Learning used"
Log a use only when the part really went into the work note; an idea or suggestion is not a use.
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import add

VAULT = add.VAULT
LEARN = VAULT / '60-Learning'
PARTS_H, USED_H, WORK_H, LOG_H = '## Parts you can use', '## Where I used it', '## Learning used', '## Use log'
USED_HEAD = ['Date', 'Business', 'Parts', 'Used in', 'Log']
LOG_HEAD = ['Date', 'Learning', 'Parts', 'Used in', 'How it was used', 'Result']
AUTO = ('<!-- auto:start -->', '<!-- auto:end -->')


def rel(p): return p.relative_to(VAULT).as_posix()


def read(p): return p.read_text(encoding='utf-8').replace('\r\n', '\n')


def write(p, t):
    t = re.sub(r'^updated:.*$', f'updated: {add.TODAY.isoformat()}', t, count=1, flags=re.M)
    p.write_bytes(t.encode('utf-8'))


def title(p): return add.field(add.frontmatter(p)[1], 'title') or p.stem


def cell_link(p, label=None):   # a wikilink inside a table needs \| before the label
    return f'[[{rel(p)[:-3]}\\|{label or title(p)}]]'


def target(cell):   # '[[a/b\|c]]' -> 'a/b.md'
    m = re.search(r'\[\[([^\]|\\#]+)', cell)
    return m.group(1) + '.md' if m else ''


def section(text, heading):
    m = re.search(rf'^{re.escape(heading)}[^\n]*\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    return m.group(1) if m else ''


def rows(text, heading):
    out = []
    for line in section(text, heading).split('\n'):
        if not line.startswith('|'): continue
        cells = [c.strip() for c in re.split(r'(?<!\\)\|', line.strip().strip('|'))]
        if set(''.join(cells)) <= set('-: '): continue
        out.append(cells)
    return out[1:]   # drop the header row


def parts(p):
    return {r[0]: r[1] for r in rows(read(p), PARTS_H) if len(r) > 1 and re.fullmatch(r'P\d+', r[0])}


def learnings():
    return sorted(p for p in LEARN.rglob('*.md') if add.field(add.frontmatter(p)[1], 'type') == 'learning') if LEARN.exists() else []


def logs():
    return sorted(p for r in add.BIZ_ROOTS if r.exists() for p in r.glob('*/* learning used.md'))


def log_path(business):
    folder = add.biz_dir(business)
    if not folder: sys.exit(f'--business must be one of {add.areas()[:-2]}')
    bn = add.folder_note(folder)
    return folder / f'{title(bn) if bn else business} learning used.md', folder, bn


def find_note(name, pool, what):
    n = name.replace('\\', '/').removesuffix('.md').lower()
    hits = [p for p in pool if rel(p)[:-3].lower() == n] or [p for p in pool if p.stem.lower() == n]
    if len(hits) != 1: sys.exit(f'{what} "{name}": ' + ('not found' if not hits else 'more than one match, give the full vault path'))
    return hits[0]


def add_row(text, heading, header, row):
    line = '| ' + ' | '.join(row) + ' |'
    table = '| ' + ' | '.join(header) + ' |\n|' + '---|' * len(header)
    m = re.search(rf'^{re.escape(heading)}[^\n]*\n', text, re.M)
    if not m: return text.rstrip('\n') + f'\n\n{heading}\n{table}\n{line}\n'
    nxt = re.search(r'^## ', text[m.end():], re.M)
    end = m.end() + nxt.start() if nxt else len(text)
    body = text[m.end():end].rstrip('\n')
    if '\n|---' not in '\n' + body: body = (body + '\n' if body else '') + table
    return text[:m.end()] + body + '\n' + line + '\n' + ('\n' if nxt else '') + text[end:]


def summary_table(log_text):
    """For every learning this business has used: which parts are used and which are not yet."""
    used = {}
    for r in rows(log_text, LOG_H):
        if len(r) > 2: used.setdefault(target(r[1]), set()).update(x.strip() for x in r[2].split(','))
    out = ['| Learning | Used parts | Not used yet |', '|---|---|---|']
    for k in sorted(used):
        p = VAULT / k
        if not p.exists(): continue
        all_parts = parts(p)
        left = [f'{i} {t}' for i, t in all_parts.items() if i not in used[k]]
        done = [f'{i} {all_parts[i]}' for i in all_parts if i in used[k]]
        out.append(f'| {cell_link(p)} | {"<br>".join(done)} | {"<br>".join(left) or "all used"} |')
    return '\n'.join(out)


def with_summary(log_text):
    a, b = AUTO
    return re.sub(rf'{a}.*?{b}', lambda m: f'{a}\n{summary_table(log_text)}\n{b}', log_text, flags=re.S)


def new_log(path, bn, business):
    name = path.stem
    t = add.render('business-note', name, {
        'summary': add.q(f'Which learning was used at {title(bn)}, which part, where, and what is not used yet.'),
        'area': business, 'type': 'context'})
    t = add.set_up(t, bn)
    t = t[:t.index(f'# {name}')] + f"""# {name}

Read this before doing new work here. All learnings and parts: `python 90-System/tools/learning.py status --business {business}`.
Rows are added by `learning.py use`. You can update the **Result** cell by hand (label it measured or reported).

{LOG_H}
| {' | '.join(LOG_HEAD)} |
|{'---|' * len(LOG_HEAD)}

## Used and not used yet
Only learnings already used here are listed. This table is rebuilt by the tool.

{AUTO[0]}
{AUTO[1]}
"""
    path.write_bytes(t.encode('utf-8'))
    print(f'created {rel(path)}')


def use(o):
    for k in ('learning', 'parts', 'business', 'work', 'how'):
        if not o.get(k): sys.exit(f'use needs --{k}')
    if any(c in o['how'] + o.get('result', '') for c in '|\n'): sys.exit('--how and --result must be one line without "|"')
    ln = find_note(o['learning'], learnings(), 'learning note')
    have = parts(ln)
    if not have: sys.exit(f'{rel(ln)} has no "{PARTS_H}" table: add P1, P2, ... first')
    wanted = [x.strip().upper() for x in o['parts'].split(',') if x.strip()]
    bad = [x for x in wanted if x not in have]
    if bad or not wanted: sys.exit(f'unknown part(s) {bad}; this note has {", ".join(have)}')
    log, folder, bn = log_path(o['business'])
    if not bn: sys.exit(f'{rel(folder)} has no business note')
    pool = [p for p in VAULT.rglob('*.md') if not set(p.relative_to(VAULT).parts) & {'.git', '.claude', '.agents', '99-Archive', 'templates'}]
    work = find_note(o['work'], pool, 'work note')
    in_business = folder in work.parents
    planning = (VAULT / '40-Action') in work.parents and add.field(add.frontmatter(work)[1], 'area') == o['business']
    if not (in_business or planning) or work == log:
        sys.exit(f'--work must be a work note inside {rel(folder)} (its tasks, projects and decisions live there too)')
    date, ids = add.TODAY.isoformat(), ', '.join(wanted)
    if log.exists() and any(len(r) > 3 and target(r[1]) == rel(ln) and r[2] == ids and target(r[3]) == rel(work) for r in rows(read(log), LOG_H)):
        sys.exit('this use is already logged')
    if not log.exists(): new_log(log, bn, o['business'])
    t = add_row(read(log), LOG_H, LOG_HEAD, [date, cell_link(ln), ids, cell_link(work), o['how'], o.get('result') or 'not known yet'])
    write(log, with_summary(t))
    write(ln, add_row(read(ln), USED_H, USED_HEAD, [date, cell_link(bn), ids, cell_link(work), cell_link(log, 'log')]))
    wt = read(work)
    line = f'- {date}: {add.link(ln, title(ln))}, parts {ids} ({"; ".join(have[i] for i in wanted)}). {o["how"]} Log: {add.link(log, log.stem)}'
    if re.search(rf'^{WORK_H}\s*$', wt, re.M): wt = re.sub(rf'^{WORK_H}\s*\n', lambda m: f'{WORK_H}\n{line}\n', wt, count=1, flags=re.M)
    else: wt = wt.rstrip('\n') + f'\n\n{WORK_H}\n{line}\n'
    write(work, wt)
    print(f'logged: {rel(ln)} {ids} -> {rel(work)}\n  updated {rel(log)}, {rel(ln)}, {rel(work)}')


def problems():
    """Every mismatch between the learning side, the business log and the work note."""
    errs, a, b = [], set(), set()
    for p in learnings():
        for r in rows(read(p), USED_H):
            if len(r) > 3: a.add((r[0], rel(p), r[2], target(r[3])))
    for log in logs():
        t = read(log)
        for r in rows(t, LOG_H):
            if len(r) < 4: continue
            date, ln, ids, work = r[0], target(r[1]), r[2], target(r[3])
            b.add((date, ln, ids, work))
            if not (VAULT / ln).exists(): errs.append(f'{rel(log)}: learning note {ln} is missing'); continue
            bad = [x.strip() for x in ids.split(',') if x.strip() not in parts(VAULT / ln)]
            if bad: errs.append(f'{rel(log)}: {ln} has no part {", ".join(bad)}')
            if not (VAULT / work).exists(): errs.append(f'{rel(log)}: work note {work} is missing')
            else:
                # Links may use the full path or the plain note name (note-format rule, Parth 2026-12-04).
                ws = section(read(VAULT / work), WORK_H)
                if f'[[{ln[:-3]}' not in ws and f'[[{Path(ln).stem}|' not in ws and f'[[{Path(ln).stem}]]' not in ws:
                    errs.append(f'{work}: no link back to {ln} under "{WORK_H}"')
        if with_summary(t) != t: errs.append(f'{rel(log)}: "Used and not used yet" is out of date (run: learning.py refresh)')
    errs += [f'{x[1]}: use of {x[2]} in {x[3]} is missing from the business log' for x in sorted(a - b)]
    errs += [f'{x[1]}: "{USED_H}" is missing the use of {x[2]} in {x[3]}' for x in sorted(b - a)]
    return errs


def refresh():
    for log in logs():
        t = read(log); n = with_summary(t)
        if n != t: write(log, n); print(f'rebuilt {rel(log)}')


def status(business=None):
    log_rows = []
    for log in logs():
        if business and log != log_path(business)[0]: continue
        log_rows += [(log.parent.name, r) for r in rows(read(log), LOG_H) if len(r) > 3]
    if business: log_path(business)   # stops on an unknown business
    for p in learnings():
        have = parts(p)
        if not have: print(f'\n{rel(p)}  (no parts listed yet)'); continue
        print(f'\n{rel(p)}  - {title(p)}')
        for i, text in have.items():
            hits = [(b, r) for b, r in log_rows if target(r[1]) == rel(p) and i in [x.strip() for x in r[2].split(',')]]
            where = '; '.join(f'{b} {r[0]} -> {target(r[3])}' for b, r in hits)
            print(f'  {"USED    " if hits else "NOT USED"} {i}  {text}' + (f'   [{where}]' if hits else ''))


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
    a = sys.argv[1:]
    if not a or a[0] not in ('status', 'use', 'check', 'refresh') or len(a) % 2 == 0: print(__doc__); sys.exit(2)
    o = {a[i].lstrip('-'): a[i + 1] for i in range(1, len(a), 2)}
    if a[0] == 'use': use(o)
    elif a[0] == 'status': status(o.get('business'))
    elif a[0] == 'refresh': refresh()
    else:
        e = problems()
        print('\n'.join(e) if e else 'All learning links match.')
        sys.exit(1 if e else 0)
