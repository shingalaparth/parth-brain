"""Start a new knowledge base: a playlist, course or set of talks kept word for word, the same way as Huberman.

  python 90-System/tools/kb_new.py "Meta Ads"        makes 60-Learning/meta-ads/ with the tools and empty folders
Steps after that: 50-How-To/add-a-knowledge-base-playlist-or-course.md"""
import re, shutil, sys
from pathlib import Path
VAULT = Path(__file__).resolve().parents[2]
TEMPLATE = VAULT / '90-System' / 'templates' / 'knowledge-base'
def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--at=')]
    at = next((Path(x[5:]) for x in sys.argv[1:] if x.startswith('--at=')), None)   # --at=<folder>: for tests outside the brain
    if len(a) != 1: print(__doc__); sys.exit(2)
    name = a[0].strip(); slug = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
    dest = (at or VAULT / '60-Learning') / slug
    if dest.exists(): sys.exit(f'{dest} already exists: add episodes to it instead')
    shutil.copytree(TEMPLATE, dest)
    for d in ('sources', 'transcripts', 'notes', 'index'): (dest / d).mkdir()
    c = dest / 'CLAUDE.md'
    c.write_text(c.read_text(encoding='utf-8').replace('{NAME}', name).replace('{FOLDER}', slug), encoding='utf-8')
    if not at:
        raw = VAULT / '90-System' / 'raw-imports.txt'; line = f'60-Learning/{slug}/'
        t = raw.read_text(encoding='utf-8')
        if line not in t.splitlines(): raw.write_text(t.rstrip('\n') + f'\n# {name} knowledge base (kb_new.py)\n{line}\n', encoding='utf-8')
    print(f'made {dest}\nnext: put the transcript files in sources/, list them in episodes.txt, then follow 50-How-To/add-a-knowledge-base-playlist-or-course.md')
if __name__ == '__main__': main()
