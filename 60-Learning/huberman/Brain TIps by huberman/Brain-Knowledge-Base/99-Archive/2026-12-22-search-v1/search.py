"""Search everything that was said.   python search.py "caffeine nap timing" [-n 12] [--notes | --transcripts] [--ep 03]
Ranks passages (BM25, word stems) from the notes and the word-for-word transcripts. No install, no index file."""
import re, sys, math, argparse
from collections import Counter
from episodes import *
sys.stdout.reconfigure(encoding="utf-8")
STOP=set("a an the of to in on for and or is are was be do does did how what why when which who i my me you your it this that with from at as by can should if about they we not".split())
def stem(w):
    for s in ("ings","ing","edly","ed","ies","es","s","ly"):
        if w.endswith(s) and len(w)-len(s)>=4: return w[:-len(s)]
    return w
def toks(s): return [stem(w) for w in re.findall(r"[a-z0-9]+",s.lower().replace("’","").replace("'","")) if w not in STOP]
_V=None
def unjoin(s):
    """Five source files have joined words ("talkabout"). Add the two parts so search finds them; the shown text stays as it is."""
    global _V
    if _V is None:
        c=Counter(w for f in TRANS.glob("T*.md") if f.name[1:3]<"27" for w in re.findall(r"[a-z]+",f.read_text(encoding="utf-8").lower()))
        _V={w for w,n in c.items() if n>=8 and (len(w)>2 or w in ("a","i","to","of","in","it","is","on","or","at","as","an","be","by","do","go","he","if","me","my","no","so","up","us","we"))}
    add=[]
    for w in set(re.findall(r"[a-z]{5,}",s.lower())):
        if w in _V: continue
        k=[(w[:i],w[i:]) for i in range(1,len(w)) if w[:i] in _V and w[i:] in _V]
        if k: add+=max(k,key=lambda p:max(map(len,p)))
    return s+" "+" ".join(add)
def passages(kind,ep):
    if kind!="transcripts":
        for f in sorted(NOTES.glob("*.md")):
            if ep and not f.name.startswith(ep): continue
            head=""
            for b in re.split(r"\n\s*\n|\n(?=[-*] |#)",f.read_text(encoding="utf-8").split("\n---\n",1)[-1]):
                b=b.strip()
                if b.startswith("#"): head=b.splitlines()[0].lstrip("# "); b="\n".join(b.splitlines()[1:]).strip()
                if len(b)>40: yield "NOTE",f.stem,head,b
    if kind!="notes":
        for f in sorted(TRANS.glob("T*.md")):
            if ep and not f.name.startswith("T"+ep): continue
            c=re.findall(r"(?m)^\[([\d:]+)\] (.*)$",f.read_text(encoding="utf-8"))
            for i in range(0,len(c),2): yield "TALK",f.stem,c[i][0]," ".join(x[1] for x in c[i:i+3])
def main():
    a=argparse.ArgumentParser(); a.add_argument("query"); a.add_argument("-n",type=int,default=12)
    a.add_argument("--notes",action="store_true"); a.add_argument("--transcripts",action="store_true"); a.add_argument("--ep")
    o=a.parse_args(); docs=list(passages("notes" if o.notes else "transcripts" if o.transcripts else "",o.ep))
    tf=[Counter(toks(d[2]+" "+(unjoin(d[3]) if d[0]=="TALK" and d[1][1:3]>="27" else d[3]))) for d in docs]; ln=[sum(t.values()) for t in tf]; N=len(docs); av=sum(ln)/max(N,1)
    q=set(toks(o.query)); df={w:sum(w in t for t in tf) for w in q}; miss=[w for w in q if not df[w]]
    sc=[(sum(math.log(1+(N-df[w]+.5)/(df[w]+.5))*t[w]*2.2/(t[w]+1.2*(.25+.75*l/av)) for w in q if t[w]),i) for i,(t,l) in enumerate(zip(tf,ln))]
    hits=[x for x in sorted(sc,reverse=True) if x[0]>0]
    if miss: print("never said (as word stems):",", ".join(miss))
    if not hits: print("NOTHING FOUND"); return
    for s,i in hits[:o.n]:
        k,n,h,b=docs[i]; print(f"\n[{k}] {n} | {h} | score {s:.1f}\n{b[:900]}")
main()
