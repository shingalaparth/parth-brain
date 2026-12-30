#!/usr/bin/env python3
"""Funnel fit report: turn the funnel-fit-checker agent's JSON into one HTML page.

  extract <page.html> <out.txt>   strip a creative-plan HTML to plain text for the agent
  render  <result.json> <out.html> check the agent's JSON, count, rank, write the page

The questions and sources are read from 00-Shared/funnel-fit-method.md, so the page
always shows the rules the agent used. Stdlib only. Changes nothing outside <out>.
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
METHOD = Path(__file__).resolve().parent.parent / "references" / "funnel-fit-method.md"
STAGES = ["TOF", "MOF", "BOF"]
NAMES = {"TOF": "Top of funnel", "MOF": "Middle of funnel", "BOF": "Bottom of funnel", "none": "No stage"}
FORMATS = {"video", "image", "catalog", "carousel"}
e = lambda s: html.escape(str(s if s is not None else ""))


def extract(src, out):
    t = Path(src).read_text(encoding="utf-8", errors="ignore")
    t = re.sub(r"<(style|script|svg)\b.*?</\1>", "", t, flags=re.S | re.I)
    t = html.unescape(re.sub(r"<[^>]+>", "\n", t)).replace("\xa0", " ")
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in t.split("\n")]
    Path(out).write_text("\n".join(l for l in lines if l) + "\n", encoding="utf-8")
    print(f"wrote {out}: {len(lines)} lines read")


def rubric():
    """Questions {T1: (text, [C2])} and sources {C2: (title, date, url)} from the method file."""
    q, src, types = {}, {}, {}
    for line in METHOD.read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) == 3 and re.fullmatch(r"[TMB][1-5]", c[0]):
            q[c[0]] = (c[1], [k.strip() for k in c[2].split(",")])
        elif len(c) == 5 and re.fullmatch(r"C\d", c[0]):
            src[c[0]] = (c[1], c[2], c[3])
        elif len(c) == 4 and c[0] in STAGES:
            types[c[1].lower()] = c[0]
    assert len(q) == 15, f"method file must hold 15 questions, found {len(q)}"
    return q, src, types


def chase_stage(tot, type_stage=None):
    """Highest score; a tie goes to the stage of the content type, else the earliest."""
    top = max(tot.values())
    tied = [s for s in STAGES if tot[s] == top]
    return "none" if top < 5 else type_stage if type_stage in tied else tied[0]


def check(d):
    """Return a list of rule breaks. Empty list = the file follows the method."""
    bad, types = [], rubric()[2]
    for c in d.get("creatives", []):
        i = c.get("id", "?")
        sc = c.get("scores", {})
        if any(len(sc.get(s, [])) != 5 or any(m not in (0, 1, 2) for m in sc.get(s, [])) for s in STAGES):
            bad.append(f"{i}: each stage needs five marks of 0, 1 or 2"); continue
        tot = {s: sum(sc[s]) for s in STAGES}
        c["_tot"] = tot
        want = chase_stage(tot, types.get(str(c.get("type", "")).lower()))
        if c.get("chase_stage") != want:
            bad.append(f"{i}: chase_stage is {c.get('chase_stage')}, scores {tot} and type '{c.get('type')}' give {want}")
        st = c.get("stage")
        if st not in STAGES + ["none"]:
            bad.append(f"{i}: stage '{st}' is not TOF, MOF, BOF or none"); continue
        if st != c.get("chase_stage") and st != "none" and (not c.get("moved_by") or tot[st] < 5):
            bad.append(f"{i}: stage moved to {st} needs moved_by and a score of 5 or more there")
        v = c.get("verdict")
        if v not in ("make", "fix", "drop"):
            bad.append(f"{i}: verdict '{v}' is not make, fix or drop"); continue
        if v == "make" and (st == "none" or tot[st] < 7 or c.get("blocked")):
            bad.append(f"{i}: 'make' needs a stage score of 7 or more and no block")
        if v != "drop" and st == "none":
            bad.append(f"{i}: no stage reaches 5, so the verdict must be drop")
        if c.get("format") not in FORMATS:
            bad.append(f"{i}: format '{c.get('format')}' is not one of {sorted(FORMATS)}")
        if v != "drop":
            if not 2 <= len(c.get("variations", [])) <= 3:
                bad.append(f"{i}: a {v} needs 2 or 3 variations")
            o = c.get("order")
            if not c.get("blocked") and (not o or any(o.get(k) not in (0, 1, 2) for k in ("fit", "evidence", "gap", "ready"))):
                bad.append(f"{i}: make order needs fit, evidence, gap, ready as 0, 1 or 2")
            if any(not (c.get("needs") or {}).get(k) for k in ("proof", "footage", "offer", "page")):
                bad.append(f"{i}: needs must name proof, footage, offer and page (or 'none')")
    if not d.get("creatives"):
        bad.append("no creatives in the file")
    return bad


CSS = """
:root{color-scheme:light;--r:#7d0f22;--ink:#1d1a19;--mut:#655b58;--ln:#e6dcda;--soft:#f9f2f1}
*{box-sizing:border-box;min-width:0}body{margin:0;background:#fff;color:var(--ink);font:16px/1.5 Figtree,"Segoe UI",system-ui,sans-serif}
a{color:var(--r)}.band{padding:clamp(24px,4vw,52px) max(5vw,16px)}.in{max-width:1120px;margin:auto}.soft{background:var(--soft)}
h1,h2,h3{font-family:"Libre Caslon Text",Georgia,serif;font-weight:400;line-height:1.15;margin:0}
h1{font-size:clamp(30px,4.4vw,46px)}h2{font-size:clamp(24px,3vw,32px);margin-bottom:14px}h3{font-size:21px}
p{margin:0 0 10px;max-width:72ch}small,.mut{color:var(--mut);font-size:13.5px}
.hero{background:var(--r);color:#fff}.hero small{color:#f1d5d6}.hero p{margin-top:14px;font-size:18px}
table{border-collapse:collapse;width:100%;font-size:15px}th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--ln);vertical-align:top}
th{font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--mut)}td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
.wrap{overflow-x:auto}.big td.n{font-size:22px;font-weight:700}
.chip{display:inline-block;font-size:12.5px;font-weight:700;padding:2px 9px;border-radius:4px;background:#efe6e4;white-space:nowrap}
.make{background:#1f6b3a;color:#fff}.fix{background:#b3640a;color:#fff}.drop{background:var(--ink);color:#fff}.blk{background:var(--r);color:#fff}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:18px}
.card{border:1px solid var(--ln);border-radius:8px;padding:16px;background:#fff}.card h3{margin:6px 0 8px}
.bars{display:grid;grid-template-columns:44px 1fr 44px;gap:5px 8px;align-items:center;margin:10px 0;font-size:13.5px}
.bars i{display:block;height:10px;border-radius:5px;background:#d9cfcc}.bars i.on{background:var(--r)}.bars b{text-align:right}
.kv{display:grid;grid-template-columns:76px 1fr;gap:3px 10px;font-size:14.5px;margin:8px 0}.kv dt{color:var(--mut)}.kv dd{margin:0}
ul{margin:6px 0 8px;padding-left:18px;font-size:14.5px}li{margin-bottom:4px}
details{margin-top:8px;font-size:13.5px}summary{cursor:pointer;color:var(--r);font-weight:600}details td,details th{padding:5px 6px;font-size:13px}
.lab{font-size:12.5px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--mut);margin-top:10px}
@media print{.card{break-inside:avoid}details{display:none}}
"""


def render(src, out):
    d = json.loads(Path(src).read_text(encoding="utf-8"))
    bad = check(d)
    if bad:
        print("NOT WRITTEN. The result breaks the method:\n- " + "\n- ".join(bad)); sys.exit(1)
    q, sources, _ = rubric()
    cs = d["creatives"]
    live = [c for c in cs if c["verdict"] != "drop"]
    ranked = [c for c in live if not c.get("blocked")]
    for n, c in enumerate(cs):
        c["_n"] = n
        c["_sum"] = sum(c["order"].values()) if c in ranked else None
    ranked.sort(key=lambda c: (-c["_sum"], -c["order"]["evidence"], -c["order"]["ready"], c["_n"]))
    one = lambda k: f'<a href="{e(sources[k][2])}" title="{e(sources[k][0])}, {e(sources[k][1])}">{k}</a>' if k in sources else e(k)
    src_link = lambda ks: ", ".join(one(k.strip()) for k in str(ks or "").split(","))
    chip = lambda c: f'<span class="chip {c["verdict"]}">{c["verdict"]}</span>' + (' <span class="chip blk">blocked</span>' if c.get("blocked") else "")
    H = []

    # header
    H.append(f'<header class="band hero"><div class="in"><small>{e(d.get("brand_name", d.get("brand")))} · funnel fit report · {e(d.get("date"))}'
             f'{" · PROVISIONAL, no funnel card" if d.get("provisional") else ""}</small><h1>Which funnel stage each creative belongs to</h1>'
             f'<p>{e(d.get("summary"))}</p><small>Internal. Source: {e(d.get("source"))}</small></div></header>')

    # 1 count panel
    fam = lambda c: "static" if c["format"] in ("image", "carousel") else c["format"]
    rows = ""
    for s in STAGES + ["none"]:
        g = [c for c in (live if s != "none" else cs) if (c["stage"] == s if s != "none" else c["verdict"] == "drop")]
        if s == "none" and not g:
            continue
        cnt = lambda k: sum(1 for c in g if fam(c) == k)
        rows += (f'<tr><td><b>{s if s != "none" else "Dropped"}</b> <span class="mut">{NAMES[s] if s != "none" else "not counted above"}</span></td>'
                 f'<td class="n">{len(g)}</td><td class="n">{cnt("video")}</td><td class="n">{cnt("static")}</td><td class="n">{cnt("catalog")}</td></tr>')
    rows += (f'<tr><td><b>All creatives</b></td><td class="n">{len(cs)}</td><td class="n">{sum(1 for c in cs if fam(c) == "video")}</td>'
             f'<td class="n">{sum(1 for c in cs if fam(c) == "static")}</td><td class="n">{sum(1 for c in cs if fam(c) == "catalog")}</td></tr>')
    H.append('<section class="band"><div class="in"><h2>Count</h2><div class="wrap"><table class="big"><tr><th>Stage</th><th class="n">Total</th>'
             '<th class="n">Video</th><th class="n">Static</th><th class="n">Catalog</th></tr>' + rows +
             '</table></div><p class="mut">By our format for each creative. Static is image plus carousel. Stage rows count make and fix.</p></div></section>')

    # 2 verdict and make order
    rows = "".join(
        f'<tr><td class="n">{n}</td><td><a href="#c{e(c["id"])}"><b>{e(c["id"])}</b> {e(c["name"])}</a></td><td>{c["stage"]}</td><td>{e(c["format"])}</td><td>{chip(c)}</td>'
        f'<td>{e(c.get("change")) or "Nothing. Make it as written."}</td>'
        f'<td class="n" title="fit {c["order"]["fit"]}, evidence {c["order"]["evidence"]}, gap {c["order"]["gap"]}, ready {c["order"]["ready"]}"><b>{c["_sum"]}</b></td></tr>' for n, c in enumerate(ranked, 1))
    rest = [c for c in cs if c not in ranked]
    held = "".join(f'<li><a href="#c{e(c["id"])}"><b>{e(c["id"])}</b> {e(c["name"])}</a> {chip(c)} {e(c.get("change") or c.get("reason"))}</li>' for c in rest)
    H.append('<section class="band soft"><div class="in"><h2>Final verdict and what to make first</h2>'
             f'<p>{e(d.get("summary"))}</p><div class="wrap"><table><tr><th class="n">#</th><th>Creative</th><th>Stage</th><th>Format</th><th>Verdict</th>'
             '<th>What to fix before making</th><th class="n">of 8</th></tr>' + rows + '</table></div>'
             + (f'<div class="lab">Not in the order</div><ul>{held}</ul>' if held else '')
             + '<p class="mut"><b>make</b>: make it as written. <b>fix</b>: make it after the one change in the table. <b>drop</b>: do not make it. The order is the order to make and test; it does not say which ad will win.</p></div></section>')

    # 3 mix and gaps
    tg = d.get("target") or {}
    now = {s: sum(1 for c in live if c["stage"] == s) for s in STAGES}
    rows = "".join(f'<tr><td><b>{s}</b></td><td class="n">{now[s]}</td><td class="n">{e(tg.get(s, "-"))}</td>'
                   f'<td class="n">{(now[s] - tg[s]) if isinstance(tg.get(s), int) else "-":+}</td><td class="n">5</td><td class="n">{dict(TOF=10, MOF=3, BOF=2)[s]}</td></tr>'
                   if isinstance(tg.get(s), int) else
                   f'<tr><td><b>{s}</b></td><td class="n">{now[s]}</td><td class="n">-</td><td class="n">-</td><td class="n">5</td><td class="n">{dict(TOF=10, MOF=3, BOF=2)[s]}</td></tr>'
                   for s in STAGES)
    gaps = "".join(f'<tr><td><b>{e(g.get("stage"))}</b></td><td>{e(", ".join(g.get("missing", [])))}</td><td>{e(g.get("note"))}</td></tr>' for g in d.get("gaps", []))
    H.append('<section class="band"><div class="in"><h2>Mix and gaps</h2><div class="wrap"><table><tr><th>Stage</th><th class="n">This plan</th>'
             f'<th class="n">Brand target</th><th class="n">Against target</th><th class="n">Chase, usual ({src_link("C3")}, {src_link("C4")})</th>'
             f'<th class="n">Chase, when people see ads too often ({src_link("C4")})</th></tr>{rows}</table></div><p>{e(d.get("mix_note"))}</p>'
             '<p class="mut">The brand target stands. Chase\'s mixes are shown beside it.</p>'
             + (f'<div class="wrap"><table><tr><th>Stage</th><th>Content types missing</th><th>Brief first</th></tr>{gaps}</table></div>' if gaps else '')
             + '</div></section>')

    # 4 one card per creative, grouped by stage
    def card(c):
        tot = c["_tot"]
        bars = "".join(f'<span>{s}</span><i class="{"on" if s == c["stage"] else ""}" style="width:{max(tot[s], .4) * 10}%"></i><b>{tot[s]}/10</b>' for s in STAGES)
        team = (f' · team said {e(c["team_stage"])}' + (" ≠ ours" if c["team_stage"] != c["stage"] else "")) if c.get("team_stage") else ""
        moved = f'<p class="mut">Chase\'s stage: {e(c["chase_stage"])}. Brand rule moves it to {c["stage"]}: {e(c["moved_by"])}</p>' if c["stage"] != c["chase_stage"] and c.get("moved_by") else ""
        nd = c.get("needs") or {}
        needs = "".join(f'<dt>{k.title()}</dt><dd>{e(nd.get(k, ""))}</dd>' for k in ("proof", "footage", "offer", "page")) if nd else ""
        var = "".join(f'<li>{e(v.get("what"))} <span class="mut">{e(v.get("stage"))} · {e(v.get("format"))} · needs: {e(v.get("needs"))}</span></li>' for v in c.get("variations", []))
        marks = "".join(f'<tr><td>{k}</td><td>{e(q[k][0])}</td><td class="n"><b>{c["scores"][s][j]}</b></td><td>{", ".join(src_link(x) for x in q[k][1])}</td></tr>'
                        for s in STAGES for j, k in enumerate([f"{s[0]}{n}" for n in range(1, 6)]))
        return (f'<article class="card" id="c{e(c["id"])}"><span class="mut">Creative {e(c["id"])} · {e(c["format"])}{team}</span> {chip(c)}'
                f'<h3>{e(c["name"])}</h3><div class="bars">{bars}</div>{moved}<p>{e(c.get("why"))}</p>'
                f'<dl class="kv"><dt>Type</dt><dd>{e(c.get("type"))} ({src_link(c.get("type_source"))})</dd>'
                f'<dt>Verdict</dt><dd>{e(c.get("reason"))} <span class="mut">Rule: {e(c.get("rule"))}</span></dd>'
                + (f'<dt>Fix</dt><dd><b>{e(c["change"])}</b></dd>' if c.get("change") else '')
                + (f'<dt>Format</dt><dd>{e(c["format_note"])}</dd>' if c.get("format_note") else '')
                + (f'<dt>Same job</dt><dd>as creative {e(c["same_job_as"])}</dd>' if c.get("same_job_as") else '')
                + (f'<dt>Order</dt><dd>{c["_sum"]} of 8 <span class="mut">fit {c["order"]["fit"]}, evidence {c["order"]["evidence"]}, gap {c["order"]["gap"]}, ready {c["order"]["ready"]}</span></dd>' if c.get("_sum") is not None else '') + '</dl>'
                + (f'<div class="lab">Needs</div><dl class="kv">{needs}</dl>' if needs else '')
                + (f'<div class="lab">Variations</div><ul>{var}</ul>' if var else '')
                + f'<details><summary>The 15 marks and the Chase rule behind each</summary><table><tr><th></th><th>Question</th><th class="n">Mark</th><th>Source</th></tr>{marks}</table></details></article>')
    for s in STAGES + ["none"]:
        g = [c for c in cs if c["stage"] == s]
        if g:
            H.append(f'<section class="band{" soft" if s in ("TOF", "BOF") else ""}"><div class="in"><h2>{s if s != "none" else "No stage"} · {NAMES[s]} · {len(g)}</h2>'
                     f'<div class="cards">{"".join(card(c) for c in g)}</div></div></section>')

    # 5 new ideas per stage
    ni = d.get("new_ideas", [])
    if ni:
        rows = "".join(f'<tr><td><b>{e(x.get("stage"))}</b></td><td>{e(x.get("type"))} ({src_link(x.get("type_source"))})</td><td>{e(x.get("idea"))}<br><span class="mut">First line: {e(x.get("first_line"))}</span></td>'
                       f'<td>{e(x.get("format"))}</td><td>{e(x.get("evidence"))}</td><td>{e(x.get("needs"))}</td></tr>' for x in sorted(ni, key=lambda x: STAGES.index(x["stage"]) if x.get("stage") in STAGES else 9))
        H.append('<section class="band"><div class="in"><h2>New ideas for the gaps</h2><div class="wrap"><table><tr><th>Stage</th><th>Content type</th><th>Idea</th><th>Format</th><th>Evidence</th><th>Needs</th></tr>'
                 + rows + '</table></div><p class="mut">Ideas, not approved ads. Each one still goes through the creative strategist and the creative reviewer.</p></div></section>')

    # 6 not seen + sources
    ns = "".join(f"<li>{e(x)}</li>" for x in d.get("not_seen", []))
    sr = "".join(f'<li><b>{k}</b> <a href="{e(v[2])}">{e(v[0])}</a>, {e(v[1])}</li>' for k, v in sorted(sources.items()))
    H.append(f'<section class="band soft"><div class="in"><h2>What it could not see</h2><ul>{ns or "<li>Nothing listed.</li>"}</ul>'
             f'<h2 style="margin-top:26px">Where the scores come from</h2><p>Each of the 15 questions is a rule from Chase Chappell\'s videos; open a card\'s marks to see the video behind each one. '
             f'The mark of 0, 1 or 2, the format and the make order are our own judgement. Where the brand\'s own data disagrees with Chase, the brand\'s rule stands and both are shown.</p><ul>{sr}</ul>'
             '<p class="mut">The scores say where a creative fits, not how it will sell. Only a test shows that.</p></div></section>')

    page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(d.get("brand_name", d.get("brand")))} funnel fit report</title>'
            '<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700&family=Libre+Caslon+Text&display=swap" rel="stylesheet">'
            f'<style>{CSS}</style></head><body>{"".join(H)}</body></html>')
    Path(out).write_text(page, encoding="utf-8")
    print(f"wrote {out}: {len(cs)} creatives, " + ", ".join(f"{s} {now[s]}" for s in STAGES) + f", dropped {len(cs) - len(live)}, ranked {len(ranked)}")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] in ("extract", "render"):
        (extract if sys.argv[1] == "extract" else render)(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
