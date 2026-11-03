"""Copy people data from Mehul's brain into Parth's person notes, and keep it fresh after every GitHub pull.

  python 90-System/tools/people.py status     read-only: which copied blocks are older than Mehul's current files
  python 90-System/tools/people.py refresh    re-copy every block listed in 90-System/people-sources.csv

Each person note (15-People/<person>.md) has Parth's own part on top and one block per source:
    <!-- from-mehul:<key> start -->  …copied text…  <!-- from-mehul:<key> end -->
Only text between the markers is replaced; Parth's own notes are never touched. Mehul's brain is only read.
Links in copied text are turned into plain text, so they never break this brain's link check.
To add a source: add a row to people-sources.csv (person note, key, Mehul path, title), add the two marker lines, run refresh.
"""
import csv, datetime, hashlib, re, sys
from pathlib import Path

VAULT = Path(__file__).resolve().parents[2]
MEHUL = Path(r'E:\Business\Brains\mehul_brain')
SOURCES = VAULT / '90-System' / 'people-sources.csv'
TODAY = datetime.date.today().isoformat()
BLOCK = re.compile(r'<!-- from-mehul:(?P<key>[\w-]+) start -->.*?<!-- from-mehul:(?P=key) end -->', re.S)
NEVER = ('04-Me/',)   # Mehul stopped sharing 04-Me on GitHub (2026-10-09): never copy from it


def sources():
    with SOURCES.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def read_source(rel):
    if rel.replace('\\', '/').startswith(NEVER): sys.exit(f'{rel}: Mehul does not share this folder; not copied')
    p = MEHUL / rel
    raw = p.read_bytes()
    text = raw.decode('utf-8').replace('\r\n', '\n')
    return hashlib.sha256(raw.replace(b'\r\n', b'\n')).hexdigest()[:16], text


def clean(text):
    """Body without frontmatter/Up line; links → plain text so nothing points into Mehul's folders from here."""
    text = re.sub(r'\A---\n.*?\n---\n', '', text, flags=re.S)
    text = re.sub(r'^Up:.*\n', '', text, flags=re.M)
    text = re.sub(r'!?\[\[([^\]|]+)\|([^\]]+)\]\]', r'\2', text)               # [[path|label]] → label
    text = re.sub(r'!?\[\[([^\]]+)\]\]', lambda m: m.group(1).split('/')[-1], text)
    text = re.sub(r'!?\[([^\]]*)\]\(([^)\s]+)\)', lambda m: m.group(1) if re.match(r'https?:', m.group(2)) is None else f'{m.group(1)} ({m.group(2)})', text)
    text = re.sub(r'^(#{1,4}) ', lambda m: '#' * min(len(m.group(1)) + 2, 6) + ' ', text, flags=re.M)   # nest under the block heading
    return text.strip()


def block(row, h, body):
    return (f"<!-- from-mehul:{row['key']} start -->\n"
            f"### {row['title']}\n"
            f"> Copied from Mehul's brain `{row['source']}` on {TODAY} (fingerprint `{h}`). **Do not edit inside this block**: "
            f"`people.py refresh` replaces it. Reported by Mehul's brain; mentor material is source, not a rule for this brain.\n\n"
            f"{body}\n"
            f"<!-- from-mehul:{row['key']} end -->")


def stamp(note_text, key):
    m = re.search(rf'<!-- from-mehul:{key} start -->.*?fingerprint `([0-9a-f]+)`', note_text, re.S)
    return m.group(1) if m else ''


def status(quiet=False):
    out = []
    for row in sources():
        note = VAULT / row['note']
        if not note.exists(): out.append(f"MISSING NOTE  {row['note']}"); continue
        if not (MEHUL / row['source']).exists(): out.append(f"GONE AT MEHUL {row['source']} (for {row['note']})"); continue
        h, _ = read_source(row['source'])
        old = stamp(note.read_text(encoding='utf-8'), row['key'])
        if old != h: out.append(f"OUT OF DATE   {row['note']} [{row['key']}]: Mehul's file changed - run  people.py refresh")
    if not quiet: print('\n'.join(out) if out else 'All people blocks match Mehul\'s brain.')
    return out


def refresh():
    for row in sources():
        note = VAULT / row['note']; t = note.read_text(encoding='utf-8')
        if f"<!-- from-mehul:{row['key']} start -->" not in t:
            sys.exit(f"{row['note']}: add the marker lines for '{row['key']}' first")
        h, src = read_source(row['source'])
        new = BLOCK.sub(lambda m: block(row, h, clean(src)) if m.group('key') == row['key'] else m.group(0), t)
        new = re.sub(r'^updated: .*$', f'updated: {TODAY}', new, count=1, flags=re.M) if new != t else new
        note.write_text(new, encoding='utf-8')
        print(f"refreshed {row['note']} [{row['key']}] from {row['source']}")


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'status': sys.exit(1 if status() else 0)
    elif cmd == 'refresh': refresh()
    else: print(__doc__); sys.exit(2)
