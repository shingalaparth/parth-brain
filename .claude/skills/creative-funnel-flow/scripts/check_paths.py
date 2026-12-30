"""Check that every file path named in our agents and creative skills exists (run from the brain root).
Why: on 2026-12-30 two copied agents pointed to a method file that is only in Mehul's brain."""
import re, os, glob, sys
M = 'E:/Business/Brains/mehul_brain/'
files = glob.glob('.claude/agents/*/*.md') + [p for s in ('creative-funnel-flow', 'funnel-fit', 'static-ad-creatives', 'brand-creative-approval') for p in glob.glob(f'.claude/skills/{s}/**/*.md', recursive=True)]
bad = 0
for p in files:
    t = open(p, encoding='utf-8').read()
    if '> **Copied into Parth' in t: t = t.split('\n# ', 1)[-1]  # skip the copy header of Mehul's skills
    for m in set(re.findall(r'`((?:E:/Business/Brains/mehul_brain/)?(?:\.claude|00-Shared|50-How-To|90-System)/[\w./ -]+?\.(?:md|py))`', t)):
        if not os.path.exists(m):
            bad += 1; print('MISSING', p, '->', m, '(exists in Mehul\'s brain: add the full path)' if os.path.exists(M + m) else '')
print(len(files), 'files checked,', bad, 'missing paths')

# Part 2: is the flow connected? Every file a step reads must be written by a step above it,
# and every agent must name, in its own file, the files the table gives it.
agents = {os.path.basename(p)[:-3]: open(p, encoding='utf-8').read() for p in glob.glob('.claude/agents/*/*.md')}
rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in open('.claude/skills/creative-funnel-flow/references/handoff.md', encoding='utf-8') if re.match(r'\| \d+ \|', l)]
written, gaps = set(), 0
for step, who, reads, writes in rows:
    for f in re.findall(r'`([^`]+)`', reads):
        if '.' in f and f not in written: gaps += 1; print('BROKEN step', step, who, 'reads', f, 'but no earlier step writes it')
        if who in agents and '.' in f and f not in agents[who]: gaps += 1; print('NOT NAMED: agent', who, 'does not mention', f)
    for f in re.findall(r'`([^`]+)`', writes):
        written.add(f)
        if who in agents and f not in agents[who]: gaps += 1; print('NOT NAMED: agent', who, 'does not say it writes', f)
    if who not in agents and who != 'lead': gaps += 1; print('NO SUCH AGENT', who)
unused = [a for a in agents if a not in {r[1] for r in rows}]
print(len(rows), 'hand-overs checked,', gaps, 'gaps; agents outside the flow:', unused or 'none')
sys.exit(1 if bad or gaps else 0)
