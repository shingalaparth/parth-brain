"""Parth's AI skills manager — one skill folder for Claude and Codex, every copy from Mehul tracked.

  python 90-System/tools/skills.py status                 read-only: what changed, what is new at Mehul, junction OK?
  python 90-System/tools/skills.py copy <skill> [--force] copy a skill from Mehul's brain (read-only source) into .claude/skills
  python 90-System/tools/skills.py record <skill> [--state same|modified|own] [--business X] [--note "..."]
                                                          save the skill's current fingerprint after you create or edit it
  python 90-System/tools/skills.py list                   rebuild the Skills note (50-How-To/ai-skills.md)

Real skill files live in .claude/skills/ (Claude Code). .agents/skills/ (Codex) is a Windows junction to the same folder.
Registry: 90-System/skills-registry.csv. Mehul's brain is only ever read. An overwritten skill is archived first (99-Archive/skills/).
Requires: Python 3.12, PyYAML 6.x.
"""
import csv, datetime, hashlib, os, re, shutil, sys
from pathlib import Path
import yaml

VAULT = Path(__file__).resolve().parents[2]
SKILLS = VAULT / '.claude' / 'skills'
CODEX = VAULT / '.agents' / 'skills'
MEHUL_ROOT = Path(r'E:\Business\Brains\mehul_brain')
MEHUL = MEHUL_ROOT / '.claude' / 'skills'
MAC_ROOT = '/Users/mehulkalathiya/Downloads/CoWork/'   # Mehul's Mac symlinks arrive on Windows as small text files holding this path
REGISTRY = VAULT / '90-System' / 'skills-registry.csv'
NOTE = VAULT / '50-How-To' / 'ai-skills.md'
ARCHIVE = VAULT / '99-Archive' / 'skills'
NOTE_ID = '8588283d-9b2b-4f13-a386-05b92ef25817'
FIELDS = ['skill', 'business', 'origin', 'state', 'recorded', 'mehul_hash', 'local_hash', 'note']
STATES = {'same', 'modified', 'own', 'skipped'}   # same = unchanged copy of Mehul's · modified = Mehul's, changed by Parth · own = Parth's
TODAY = datetime.date.today().isoformat()
PATH_NOTE = """> **Copied into Parth Shingala's brain on {date} from Mehul's vault (read-only source). Paths on this Windows PC:**
> - Mehul's notes (`01-Diorin/`, `00-Shared/`, `06-MLabs/`…) → read them in Mehul's live brain `E:\\Business\\Brains\\mehul_brain\\` at the same path (read-only; updated by GitHub pull).
> - `/Users/mehulkalathiya/Downloads/Diorin Creative/` → `E:\\Z temps\\Diorin Creative\\` · logos `D:\\Editing Project\\Diorin\\Logo\\` · Mac-only paths (CoWork, HyperFrames plugin cache, Mangasutra Edit) are not on this PC.
> - Write new work into Parth's brain (`30-Ventures/<venture>/` for own ventures, `35-Work-for-Others/<business>/` for Diorin, `30-Ventures/<venture>/clients/<client>/` for a venture's clients, `35-Work-for-Others/clients/<client>/` for Parth's own clients), tasks, projects and decisions into that business's own `tasks/`, `projects/`, `decisions/` (`add.py` does it); log every activity with `add.py log`. **Never write into `E:\\Business\\Brains\\mehul_brain`.** Live ad-account changes need the owner's OK.
> - **Reading vs writing:** read Mehul's files where they are (read-only). When this skill says to append to or update a file in Mehul's brain, write that row or note into Parth's brain instead, using Parth's folders: `06-MLabs/...` → `30-Ventures/mlabs-growth/` (HiveBundles products → `30-Ventures/hivebundles/`), `01-Diorin/...` → `35-Work-for-Others/diorin/`. Data and scans go in `evidence/`, plans and reviews in `strategy/`, decisions in `decisions/` (`add.py new decision`). Create the folder with its folder note (named after the folder) if it is missing.
"""


def fingerprint(folder):
    """sha256 of every file (path + content, line endings ignored) — 16 chars, or '' if the folder is missing."""
    if not folder.is_dir(): return ''
    h = hashlib.sha256()
    for p in sorted(q for q in folder.rglob('*') if q.is_file() and '__pycache__' not in q.parts):
        h.update(p.relative_to(folder).as_posix().encode())
        h.update(p.read_bytes().replace(b'\r\n', b'\n'))
    return h.hexdigest()[:16]


def mehul_dir(name):
    """Mehul's skill folder for `name`, following a Mac symlink saved as a text file. None if it does not exist."""
    p = MEHUL / name
    if p.is_file() and p.stat().st_size < 1024:
        target = p.read_text(encoding='utf-8', errors='ignore').strip()
        if target.startswith(MAC_ROOT): p = MEHUL_ROOT / target[len(MAC_ROOT):]
    return p if (p / 'SKILL.md').exists() else None


def mehul_skills():
    return sorted(p.name for p in MEHUL.iterdir() if mehul_dir(p.name)) if MEHUL.exists() else []


def load():
    if not REGISTRY.exists(): return {}
    with REGISTRY.open(encoding='utf-8', newline='') as f:
        return {r['skill']: r for r in csv.DictReader(f)}


def save(rows):
    with REGISTRY.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, FIELDS, lineterminator='\n'); w.writeheader()
        for k in sorted(rows): w.writerow({c: rows[k].get(c, '') for c in FIELDS})


def local_skills():
    return sorted(p.name for p in SKILLS.iterdir() if p.is_dir() and (p / 'SKILL.md').exists())


def describe(skill):
    t = (SKILLS / skill / 'SKILL.md').read_text(encoding='utf-8')
    m = re.match(r'---\n(.*?)\n---', t.replace('\r\n', '\n'), re.S)
    d = str((yaml.safe_load(m.group(1)) or {}).get('description', '')) if m else ''
    first = re.split(r'(?<=[.!?])\s', d.strip(), maxsplit=1)[0]
    return first.replace('|', '/')


def junction_ok():
    try: return CODEX.exists() and os.path.samefile(CODEX, SKILLS)
    except OSError: return False


def status(quiet=False):
    rows, out = load(), []
    for s in local_skills():
        r = rows.get(s)
        if not r: out.append(f'NOT RECORDED  {s}: run  skills.py record {s} --state own|same|modified'); continue
        if fingerprint(SKILLS / s) != r['local_hash']:
            out.append(f'CHANGED HERE  {s}: edited since {r["recorded"]} - run  skills.py record {s}' + (' --state modified' if r['state'] == 'same' else ''))
        if r['origin'] == 'mehul' and MEHUL.exists():
            d = mehul_dir(s); m = fingerprint(d) if d else ''
            if not m: out.append(f'GONE AT MEHUL {s}: Mehul no longer has this skill')
            elif m != r['mehul_hash']:
                how = f'skills.py copy {s}' + (' --force  (overwrites YOUR changes; old version archived)' if r['state'] != 'same' else '')
                out.append(f'MEHUL UPDATED {s}: newer version in Mehul\'s brain - to take it: {how}')
    for s, r in rows.items():
        if r['state'] != 'skipped' and not (SKILLS / s).is_dir(): out.append(f'MISSING       {s}: in the registry but no folder')
    if MEHUL.exists():
        for name in mehul_skills():
            if name not in rows:
                out.append(f'NEW AT MEHUL  {name}: not copied yet - copy it (skills.py copy {name}) or mark it skipped')
    else:
        out.append('Mehul\'s brain not found - Mehul checks skipped')
    if not junction_ok(): out.append('CODEX LINK    .agents/skills is not linked to .claude/skills - Codex may read old skills')
    if not quiet:
        print('\n'.join(out) if out else 'All skills recorded and up to date. Codex link OK.')
    return out


def record(skill, state=None, business=None, note=None, rows=None, mehul_hash=None):
    rows = rows if rows is not None else load()
    if not (SKILLS / skill / 'SKILL.md').exists(): sys.exit(f'no skill folder .claude/skills/{skill}')
    r = rows.get(skill, {'skill': skill, 'origin': 'own', 'state': 'own', 'business': 'all'})
    if state:
        if state not in STATES: sys.exit(f'state must be one of {sorted(STATES)}')
        r['state'] = state
        if state == 'own' and r.get('origin') != 'mehul': r['origin'] = 'own'
    if business: r['business'] = business
    if note is not None: r['note'] = note
    if mehul_hash is not None: r['mehul_hash'] = mehul_hash
    r['local_hash'] = fingerprint(SKILLS / skill); r['recorded'] = TODAY
    rows[skill] = r; save(rows); write_note(rows)
    print(f'recorded {skill}: {r["origin"]} / {r["state"]} / for {r["business"]}')


def copy(skill, force=False, business=None):
    src, dst = mehul_dir(skill), SKILLS / skill
    if not src: sys.exit(f'Mehul has no skill "{skill}" in {MEHUL}')
    rows = load(); r = rows.get(skill)
    if dst.exists():
        changed = r and fingerprint(dst) != r['local_hash']
        if r and (r['state'] in ('modified', 'own') or changed) and not force:
            sys.exit(f'{skill} has your own changes here. Re-run with --force to replace it (your version is archived first).')
        bak = ARCHIVE / f'{skill}-{TODAY}'
        n = 1
        while bak.exists(): n += 1; bak = ARCHIVE / f'{skill}-{TODAY}-{n}'
        shutil.copytree(dst, bak); shutil.rmtree(dst)
        print(f'old version archived -> {bak}')
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns('__pycache__'))
    md = dst / 'SKILL.md'; t = md.read_bytes().decode('utf-8').replace('\r\n', '\n')
    m = re.match(r'---\n.*?\n---\n', t, re.S)
    cut = m.end() if m else 0
    md.write_bytes((t[:cut] + '\n' + PATH_NOTE.format(date=TODAY) + '\n' + t[cut:].lstrip('\n')).encode('utf-8'))
    prev = r or {}
    rows[skill] = {'skill': skill, 'business': business or prev.get('business', 'all'), 'origin': 'mehul', 'state': 'same',
                   'note': prev.get('note', '')}
    record(skill, rows=rows, mehul_hash=fingerprint(src))


def write_note(rows=None):
    rows = rows if rows is not None else load()
    by_origin = {'own': 'Parth (own)', 'mehul': "Mehul's brain"}
    state_txt = {'same': 'same as Mehul', 'modified': 'changed by Parth', 'own': 'Parth\'s own', 'skipped': 'not copied'}
    lines = ['| Skill | For | From | State | What it does | Recorded |', '|---|---|---|---|---|---|']
    for s in local_skills():
        r = rows.get(s, {})
        lines.append(f'| `{s}` | {r.get("business", "?")} | {by_origin.get(r.get("origin"), "?")} | {state_txt.get(r.get("state"), "not recorded")} | {describe(s)} | {r.get("recorded", "")} |')
    skipped = sorted(s for s, r in rows.items() if r['state'] == 'skipped')
    text = f"""---
id: {NOTE_ID}
title: AI skills — what each one does
type: index
summary: Every AI skill Claude and Codex use in this brain — what it does, which business it is for, where it came from, and how to add or update one.
status: active
created: 2026-11-03
updated: {TODAY}
visibility: private
---
Up: [[50-How-To/How-To|How-To]]

# AI skills

**This note is rebuilt by the tool; don't edit it by hand.** To change a skill, edit its folder, then run the `record` command below.
- **Files:** `.claude/skills/<skill>/SKILL.md`, a hidden folder that Obsidian does not show.
- **Codex:** reads `.agents/skills/`, which is linked to the same folder. One copy, always the same.
- **Registry:** `90-System/skills-registry.csv`.

{chr(10).join(lines)}

**Mehul's skills not copied on purpose:** {', '.join(f'`{s}`' for s in skipped) or 'none'}.

## How to…
| I want to… | Tell the AI / run |
|---|---|
| See what changed (new or updated skills at Mehul, my edits) | `python 90-System/tools/skills.py status` |
| Copy a skill from Mehul | `python 90-System/tools/skills.py copy <skill>`. It refuses to overwrite a skill you changed unless you add `--force`, and archives the old version first. |
| Save after I (or the AI) edited a skill | `python 90-System/tools/skills.py record <skill>` (add `--state modified` if it was Mehul's) |
| Make a brand-new skill of my own | Create `.claude/skills/<business>-<name>/SKILL.md`, then `python 90-System/tools/skills.py record <business>-<name> --state own --business <business>` |

**Name rule for new skills:** start with the business: `diorin-…`, `mlabs-…`, `hive-…`. Skills that work for every business get no prefix.
"""
    NOTE.write_bytes(text.encode('utf-8'))


if __name__ == '__main__':
    a = sys.argv[1:]
    opt = lambda k: a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else None
    if not a: print(__doc__); sys.exit(2)
    if a[0] == 'status': sys.exit(1 if status() else 0)
    elif a[0] == 'list': write_note(); print(f'rebuilt {NOTE.relative_to(VAULT).as_posix()}')
    elif a[0] == 'record' and len(a) > 1: record(a[1], opt('--state'), opt('--business'), opt('--note'))
    elif a[0] == 'copy' and len(a) > 1: copy(a[1], '--force' in a, opt('--business'))
    else: print(__doc__); sys.exit(2)
