# Check a report HTML: tags, in-page anchors, leftover template tokens, and each outside link (social sites skipped).
# Usage: python -I check_links.py <file.html>
import re, sys, subprocess
from pathlib import Path
from html.parser import HTMLParser
t = Path(sys.argv[1]).read_text(encoding='utf-8')
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st = []; s.bad = []; s.links = []
    def handle_starttag(s, tag, at):
        if tag not in ('meta','br','img','input','link'): s.st.append(tag)
        if tag == 'a': s.links.append(dict(at).get('href'))
    def handle_endtag(s, tag):
        if tag in ('meta','br','img','input','link'): return
        if s.st and s.st[-1] == tag: s.st.pop()
        else: s.bad.append(tag)
p = P(); p.feed(t); print('unclosed tags:', p.st, '| mismatched end tags:', p.bad[:5], '| links:', len(p.links), '| unique:', len(set(p.links)))
ids = set(re.findall(r'id="([^"]+)"', t)); miss = [h for h in re.findall(r'href="#([^"]+)"', t) if h not in ids]; print('broken anchors:', miss)
print('leftover tokens:', re.findall(r'__[A-Z]+__', t))
skip = ('facebook.com', 'reddit.com', 'instagram.com', 'quora.com', 'youtube.com', 'pinterest', 'indiamart.com', 'flipkart.com', 'meesho.com')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36'
for u in sorted(set(p.links)):
    if not u.startswith('http') or any(s in u for s in skip): continue
    r = subprocess.run(['curl', '-s', '-m', '20', '-L', '-o', 'NUL', '-w', '%{http_code}', '-A', UA, u], capture_output=True, text=True).stdout
    print(r, u[:110])
