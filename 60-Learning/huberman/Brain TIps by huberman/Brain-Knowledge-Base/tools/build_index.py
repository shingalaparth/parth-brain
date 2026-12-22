"""Build the episode index, topic index and question index from the notes themselves."""
import re, sys
from collections import defaultdict
from episodes import *
sys.stdout.reconfigure(encoding="utf-8")
top=defaultdict(lambda:[None,set()]); eps=[]; qs=[]; body={}
for f in sorted(NOTES.glob("*.md")):
    t=f.read_text(encoding="utf-8"); fm=t.split("\n---\n",1)[0]
    g=lambda k:(re.search(rf"(?m)^{k}:\s*(.*)$",fm) or [0,""])[1].strip()
    lst=lambda k:[x.strip().strip("\"'") for x in g(k).strip("[]").split(",") if x.strip()]
    eps.append((f.stem,", ".join(lst("speakers")),g("length").strip('"'),", ".join(lst("topics"))))
    for x in lst("topics"):
        k=re.sub(r"[^a-z0-9]+"," ",x.lower()).strip(); top[k][0]=top[k][0] or x; top[k][1].add(f.stem)
    body[f.stem]=" "+re.sub(r"[^a-z0-9]+"," ",t.split("\n---\n",1)[-1].split("## Questions this note answers")[0].lower())+" "
    m=re.search(r"(?ms)^## Questions this note answers\s*\n(.*?)(?=^## |\Z)",t)
    if m: qs.append((f.stem,m[1].strip()))
(KB/"01-Podcast-Index").mkdir(exist_ok=True); (KB/"03-Topic-Index").mkdir(exist_ok=True)
def also(k,main):
    """Other episodes whose note uses the topic's words 3 times or more."""
    p=re.compile(r" "+re.escape(k)+r"(?:s|es)? "); return [e for e,b in sorted(body.items()) if e not in main and len(p.findall(b))>=3]
def line(k,v):
    a=also(k,v[1]); return f"- **{v[0]}**: "+" · ".join(f"[[{e}]]" for e in sorted(v[1]))+((" | also in: "+" · ".join(f"[[{e}]]" for e in a)) if a else "")
H="---\ntype: index\n---\n"
(KB/"01-Podcast-Index"/"Podcast Index.md").write_text(H+"# Podcast Index\n\n| Episode | Speakers | Length | Topics |\n|---|---|---|---|\n"+"\n".join(f"| [[{a}]] | {b} | {c} | {d} |" for a,b,c,d in eps)+"\n",encoding="utf-8")
(KB/"03-Topic-Index"/"Topic Index.md").write_text(H+"# Topic Index\n\nEvery topic, with the episodes where it is a main topic. \"Also in\" lists other episodes that speak about it.\n\n"+"\n".join(line(k,v) for k,v in sorted(top.items()))+"\n",encoding="utf-8")
(KB/"03-Topic-Index"/"Question Index.md").write_text(H+"# Question Index\n\n"+"\n\n".join(f"## [[{a}]]\n{b}" for a,b in qs)+"\n",encoding="utf-8")
print(len(eps),"episodes",len(top),"topics",len(qs),"question lists")
