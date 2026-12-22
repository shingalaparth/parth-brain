"""Check a note against its transcript.  python check_note.py 12 [13 ...] | all
1 quotes: every *"..."* or "..." of 4+ words must be in the transcript (words only, small transcription noise allowed)
2 time cover: no stretch over 2.5 minutes without a cited [h:mm:ss]
3 numbers: every number in the note should be said in the transcript
4 no outside links, no opinion sections"""
import re, sys, difflib
from episodes import *
sys.stdout.reconfigure(encoding="utf-8")
ONES="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS="x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def norm(s): return re.sub(r"[^a-z0-9 ]+"," ",s.lower().replace("’","'").replace("'","")).split()
def spoken(n):
    if n<20: return ONES[n]
    if n<100: return TENS[n//10]+(" "+ONES[n%10] if n%10 else "")
    if n<1000: return ONES[n//100]+" hundred"
    return ""
def sec(t):
    p=[int(x) for x in t.split(":")]; return p[0]*3600+p[1]*60+p[2] if len(p)==3 else p[0]*60+p[1]
def check(nid):
    ids=[k for k in EP if k.rstrip("abc")==nid]; n=note(ids[0])
    if not n.exists(): print(nid,"NO NOTE"); return 1
    t=n.read_text(encoding="utf-8"); bad=0
    trs=[transcript(k).read_text(encoding="utf-8").split("\n# ",1)[1] for k in ids]
    words=[]; 
    for x in trs: words+=norm(re.sub(r"(?m)^\[[\d:]+\]","",x))
    hay=" "+" ".join(words)+" "; squash=hay.replace(" ","")
    idx={}
    for p_,pair in enumerate(zip(words,words[1:])): idx.setdefault(pair,[]).append(p_)
    body=t.split("\n---\n",1)[1] if t.startswith("---") else t
    body=body.split("## Related notes")[0]
    print(f"=== {nid} {n.stem} | {len(body.split())} words (transcript {len(words)})")
    q=re.findall(r'[“"]([^“”"\n]{15,}?)[”"]',body); miss=[]
    for s in q:
        for part in re.split(r"\.\.\.|…|\[[^\]]*\]|—",s.replace("*","")):
            w=norm(part)
            if len(w)<4 or "".join(w) in squash: continue
            best=0; L=len(w); starts={}
            for a in range(L-1):
                for pos in idx.get((w[a],w[a+1]),())[:400]: starts[max(0,pos-a)]=starts.get(max(0,pos-a),0)+1
            for st in sorted(starts,key=lambda k:-starts[k])[:12]:
                best=max(best,difflib.SequenceMatcher(None,w,words[st:st+L],autojunk=False).ratio())
                if best>.9: break
            if best<.85: miss.append((round(best,2),part.strip()))
    print(f"quotes {len(q)}, not found word for word: {len(miss)}")
    for m in miss[:40]: print("   Q",m)
    bad+=len(miss)
    if len(ids)==1 or nid=="20":
        cited=sorted({sec(x) for x in [y for b in re.findall(r"\[([\d:,;–\- ]+)\]",body) for y in re.findall(r"\d:\d\d:\d\d",b)]})
        end=max(sec(x) for x in re.findall(r"(?m)^\[([\d:]+)\]",trs[0])); marks=[0]+[c for c in cited if c<=end]+[end]
        gaps=[(a,b) for a,b in zip(marks,marks[1:]) if b-a>150]
        f=lambda s:f"{s//3600}:{s%3600//60:02d}:{s%60:02d}"
        print(f"times cited {len(cited)}, past the end: {sum(c>end for c in cited)}, gaps over 2.5 min: {len(gaps)}")
        for a,b in gaps: print("   GAP",f(a),"-",f(b))
        bad+=len(gaps)
    clean=re.sub(r"\d{1,2}:\d{2}(:\d{2})?|[Ss]ections? \d+(?:(?:, | and | to )\d+)*","",re.sub(r"\[\[.*?\]\]|^#+ *\d+\.?|^\s*\d+\.","",body,flags=re.M))
    nums=set()
    for x in re.findall(r"(?<![\w.])\d[\d,]*(?:\.\d+)?",clean):
        v=x.replace(",","").rstrip(".")
        sp=spoken(int(v)) if v.isdigit() else ""
        if v in hay.replace(",","").split() or re.sub(r"\D"," ",x).strip() in hay or (sp and f" {sp}" in hay) or v in squash: continue
        nums.add(x)
    print("numbers not heard in transcript:",sorted(nums) or "none")
    links=re.findall(r"https?://\S+",body); print("outside links:",len(links)); bad+=len(links)
    tags=re.findall(r"\[(?:EXTERNAL EVIDENCE|UPDATED EVIDENCE|INTERPRETATION|COULD NOT VERIFY)[^\]]*\]|(?m:^#+ .*(?:Scorecard|Can I Skip).*)",body); print("added-material marks:",len(tags),tags[:4]); bad+=len(tags)
    return bad
if __name__=="__main__":
    a=sys.argv[1:]; a=sorted({k.rstrip("abc") for k in EP}) if a==["all"] else a
    r={x:check(x) for x in a}; print("\nRESULT", {k:("OK" if v==0 else f"{v} to look at") for k,v in r.items()})
