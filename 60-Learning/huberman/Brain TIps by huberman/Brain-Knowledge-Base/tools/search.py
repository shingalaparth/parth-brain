"""Find what was said, cheaply.

  python search.py "wake up at night | cannot fall back asleep | insomnia"     best sections, short (about 1,500 tokens)
  python search.py --open 02.17                                                one full section
  python search.py --say 02 1:17:06                                            the exact words around that time

Write 2 or 3 wordings in one call, split by |. Options: -n sections (6), --ep 03 (one episode), --transcripts (search the spoken words only).
The label shows how much of the question was found. STRONG can still be off topic: read it. WEAK or NOTHING: it is probably not here."""
import re, sys, math, argparse
from collections import Counter
from episodes import *
sys.stdout.reconfigure(encoding="utf-8")
STOP=set("a an the of to in on for and or is are was be do does did how what why when which who i my me you your it this that with from at as by can should if about they we not have has had there their will would could any some so but than then get much many best good say said huberman talk tell".split())
END=("Questions this note answers","Unclear in the transcript","Map of the talk","Who is speaking","People")
def stem(w):
    for s in ("ings","ing","edly","ed","ies","es","s","ly","e"):
        if w.endswith(s) and len(w)-len(s)>=4: return w[:-len(s)]
    return w
def toks(s): return [stem(w) for w in re.findall(r"[a-z0-9]+",s.lower().replace("’","").replace("'","")) if w not in STOP]
def sections(ep=None):
    """(id, note name, heading, lines) for every section of every note. The id is episode.section number."""
    for f in sorted(NOTES.glob("*.md")):
        if ep and not f.name.startswith(ep): continue
        n=0; h=top=""; L=[]
        for l in f.read_text(encoding="utf-8").split("\n---\n",1)[-1].splitlines()+["## end"]:
            m=re.match(r"(##+) (.*)",l)
            if not m:
                if l.strip() and not l.startswith("# ") and not re.match(r"\|[-| :]+\|$",l): L.append(l.strip())
                continue
            if L and h: n+=1; yield f"{f.name[:2]}.{n}",f.stem,h,L
            L=[]; t=m[2]
            if m[1]=="##": top=t; h=t
            else: h=f"{top} > {t}"
def chunks(e):
    """[(time, words)] of one transcript file."""
    return re.findall(r"(?m)^\[([\d:]+)\] (.*)$",transcript(e).read_text(encoding="utf-8"))
_V=None
def unjoin(s):
    """Five source files have joined words ("talkabout"). Add the two parts so search finds them; the shown text stays as it is."""
    global _V
    if _V is None:
        c=Counter(w for f in TRANS.glob("T*.md") if f.name[1:3]<"27" for w in re.findall(r"[a-z]+",f.read_text(encoding="utf-8").lower()))
        _V={w for w,n in c.items() if n>=8 and (len(w)>2 or w in "a i to of in it is on or at as an be by do go he if me my no so up us we".split())}
    add=[]
    for w in set(re.findall(r"[a-z]{5,}",s.lower())):
        if w in _V: continue
        k=[(w[:i],w[i:]) for i in range(1,len(w)) if w[:i] in _V and w[i:] in _V]
        if k: add+=max(k,key=lambda p:max(map(len,p)))
    return s+" "+" ".join(add)
class Rank:
    def __init__(s,texts):
        s.tf=[Counter(toks(t)) for t in texts]; s.ln=[sum(t.values()) for t in s.tf]; s.N=len(texts); s.av=sum(s.ln)/max(s.N,1); s.df=Counter(w for t in s.tf for w in t)
    def idf(s,w): return math.log(1+(s.N-s.df[w]+.5)/(s.df[w]+.5))
    def score(s,q,i): t,l=s.tf[i],s.ln[i]; return sum(s.idf(w)*t[w]*2.2/(t[w]+1.2*(.4+.6*l/s.av)) for w in q if t[w])
    def cover(s,q,i): return sum(s.idf(w) for w in q if s.tf[i][w])/max(sum(s.idf(w) for w in q),.01)
def secs(t): return sum(int(a)*b for a,b in zip(t.split(":"),(3600,60,1)))
def spoken(qs,n,ep):
    D=[(e,c[i][0]," ".join(x[1] for x in c[i:i+3])) for e in EP if not ep or e.startswith(ep) for c in [chunks(e)] for i in range(0,len(c),2)]
    R=Rank([unjoin(d[2]) if d[0]>="27" else d[2] for d in D]); out=[]
    for sc,i in sorted(((max(R.score(q,i) for q in qs),i) for i in range(len(D))),reverse=True):
        if sc<=0 or len(out)>=n: break
        if any(D[j][0]==D[i][0] and abs(j-i)<2 for j in out): continue
        out.append(i)
    print("\nSPOKEN WORDS (word for word)")
    for i in out: print(f"\n[{D[i][0]}] {note(D[i][0]).stem[3:]} | {D[i][1]} | {max(R.cover(q,i) for q in qs):.0%} of the question's words\n{D[i][2][:700]}")
    if not out: print("NOTHING FOUND")
def main():
    a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("query",nargs="?"); a.add_argument("-n",type=int,default=6)
    a.add_argument("--transcripts",action="store_true"); a.add_argument("--ep"); a.add_argument("--open",nargs="+"); a.add_argument("--say",nargs=2)
    o=a.parse_args()
    if o.open:
        if len(o.open)>3: print("Only the first 3 are opened, to save credits. Left out:",", ".join(o.open[3:]),"\n")
        got=[x for x in sections() if x[0] in o.open[:3]]
        if not got: print("No such section")
        for i,n,h,L in got: print(f"[{i}] {n} | {h}\n"+"\n".join(L)+"\n")
        return
    if o.say:
        for e in [k for k in EP if k.rstrip("abc")==o.say[0].rstrip("abc")]:
            c=chunks(e); t=secs(o.say[1])
            if t<=secs(c[-1][0])+60: print(f"[{e}] {note(e).stem[3:]}\n"+"\n".join(f"[{x[0]}] {x[1]}" for x in c if -35<=secs(x[0])-t<=65)); return
        print("No such time"); return
    if not o.query: a.print_help(); return
    qs=[q for q in (list(dict.fromkeys(toks(x))) for x in o.query.split("|")) if q]
    if not qs: print("NOTHING TO SEARCH FOR"); return
    if o.transcripts: return spoken(qs,o.n,o.ep)
    S=[s for s in sections(o.ep) if not any(s[2].startswith(x) for x in END)]
    R=Rank([" ".join([s[2]]*3+s[3]) for s in S])
    val=lambda i:max(R.score(q,i)*(.35+.65*R.cover(q,i)) for q in qs)
    order=[i for v,i in sorted(((val(i),i) for i in range(len(S))),reverse=True) if v>0]
    never=sorted({w for q in qs for w in q if not R.df[w]})
    if never: print("Not in any note (word stems):",", ".join(never))
    best=max((R.cover(q,i) for i in order[:3] for q in qs),default=0)
    print("MATCH:",("STRONG" if best>=.8 else "PARTLY" if best>=.55 else "WEAK, probably not in the knowledge base")+f" ({best:.0%} of the question's words in one section)")
    if order:
        bi,bq=max(((i,q) for i in order[:3] for q in qs),key=lambda x:R.cover(x[1],x[0])); gone=[w for w in bq if not R.tf[bi][w]]
        if gone: print("Missing even there:",", ".join(gone),"(do not answer this part unless you find it)")
    pick,per=[],Counter()
    for i in order:
        if per[S[i][1]]<3: pick.append(i); per[S[i][1]]+=1
        if len(pick)==(o.n if best>=.55 else 2): break
    allq={w for q in qs for w in q}
    for i in pick:
        sid,n,h,L=S[i]; r=[(sum(R.idf(w) for w in set(toks(l)) if w in allq),-j) for j,l in enumerate(L)]
        keep=sorted(-j for s,j in sorted(r,reverse=True)[:4] if s>0 and s>=.45*max(r)[0]); used=0; print(f"\n[{sid}] {n} | {h}")
        for j in keep:
            if used and used+len(L[j])>800: continue
            print(L[j]); used+=len(L[j])
        if len(L)>len(keep): print(f"  (+{len(L)-len(keep)} more lines: --open {sid})")
    more=[]
    for i in order[:40]:
        if S[i][1] not in {S[j][1] for j in pick} and S[i][1] not in {S[j][1] for j in more} and max(R.cover(q,i) for q in qs)>=.55: more.append(i)
    if more and best>=.55: print("\nALSO IN: "+" ; ".join(f"[{S[i][0]}] {S[i][1][3:].split(' — ')[0]}: {S[i][2][:60]}" for i in more[:8]))
    if best<.55: spoken(qs,2,o.ep)
if __name__=="__main__": main()
