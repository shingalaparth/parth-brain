"""Builds _edits/VIDEO-REGISTRY.csv: every finished ad video (READY-25 + BATCH-2), one row per video.
Check this file before making new videos so the same footage/product/hook is not repeated."""
import csv, glob, json, os, subprocess
ROOT = 'E:/Z temps/Diorin Creative'
R25_TMP = 'C:/Users/parth/AppData/Local/Temp/claude/E--Z-temps-Diorin-Creative/30c09a01-a4d3-4bab-9cd8-17e102a7fcef/scratchpad/r25tmp'
B2_TMP = 'C:/Users/parth/AppData/Local/Temp/claude/E--Z-temps-Diorin-Creative/5efcb415-89ba-4c0f-9d05-9e82abbd2ce2/scratchpad/b2tmp'
FMT = {'single': 'Single product/look + hook', 'which': 'Category: Which one is you? (3 products, numbered)', 'guess': 'Category: Guess the price (hidden price -> reveal)',
       'beat': 'Category: Beat-cut fast edit (3 products)', 'vox': 'Vox pop street: Guess the price (funny)'}
CAT = {'RING': 'Rings', 'EAR': 'Earrings', 'NECK': 'Necklaces', 'BRAC': 'Bracelets', 'SET': 'Sets'}

def probe(p):
    o = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height:format=duration,size', '-of', 'json', p], capture_output=True, text=True).stdout)
    return f"{o['streams'][0]['width']}x{o['streams'][0]['height']}", round(float(o['format']['duration']), 1), round(int(o['format']['size']) / 1e6, 1)

def money(x): return f'Rs {int(x):,}' if x else ''

rows = []
for n in range(1, 26):
    p = f'{R25_TMP}/{n:02d}/info.json'
    if not os.path.exists(p): continue
    i = json.load(open(p, encoding='utf-8')); f = f"{ROOT}/_edits/READY-25/{i['file']}"
    if not os.path.exists(f): continue
    wh, d, mb = probe(f); o = i['offer']
    prod = f"{o['name']} ({o['color']})" if o['kind'] == 'pdp' else f"{o['name']} collection"
    rows.append(dict(video_id=f'R25-{n:02d}', batch='READY-25', file=f'_edits/READY-25/{i["file"]}', category='Single product' if o['kind'] == 'pdp' else 'Lookbook / collection',
        format='Single product/look + hook (hook 1 card + offer pill double hook)', hook_1=i['h1'], hook_2_double_hook=(f"DIWALI SALE · {o['pct']}% OFF · {money(o['price'])}" if o['kind'] == 'pdp' else f"DIWALI SALE IS LIVE · {o['name']} from {money(o['frm'])}"),
        products=prod, product_urls=o['url'] if o['kind'] == 'pdp' else '', price_shown=(f"{money(o['price'])} (was {money(o['cmp'])}, {o['pct']}% OFF)" if o['kind'] == 'pdp' else f"from {money(o['frm'])}"),
        landing_url=i['landing'], source_clips=f"#{i['row']} {i['src']}", music=f"{i['music']} (from {i['music_from']}s)" + (' + creator voice' if i.get('voice') else ''), length_s=d, size=f'{wh}, {mb} MB', made='2026-10-13',
        notes='HOLD: gold sold out' if 'HOLD' in i['file'] else ''))
for p in sorted(glob.glob(f'{B2_TMP}/*/info.json')):
    i = json.load(open(p, encoding='utf-8')); f = f"{ROOT}/_edits/BATCH-2/{i['file']}"
    if not os.path.exists(f): continue
    wh, d, mb = probe(f); ps = i['products']; vid = i['id']
    cat = CAT.get(vid.split('-')[1], 'Single product') if vid.startswith('CAT') else ('Collection: ' + ps[0]['name'] if not ps[0].get('color') else 'Single product')
    def pr(x): return f"{money(x['price'])}" + (f" (was {money(x['cmp'])}, {x['pct']}% OFF)" if x.get('pct') else '')
    rows.append(dict(video_id=vid, batch='BATCH-2', file=f'_edits/BATCH-2/{i["file"]}', category=cat, format=FMT[i['fmt']], hook_1=i['h1'],
        hook_2_double_hook={'which': 'Numbered product cards 1-2-3 with price + % OFF; "1, 2 ya 3? Comment karo."', 'guess': 'Hidden price "Rs ? ? ?" -> reveal + % OFF stamp per product',
                            'beat': '"FROM Rs X · DIWALI SALE · UP TO Y% OFF" stamp', 'vox': '"GALAT!" stamp on her guess -> ASLI PRICE reveal card', 'single': 'Offer pill (live diorin.com price / % OFF)'}[i['fmt']],
        products=' | '.join(f"{x['name']}" + (f" ({x['color']})" if x.get('color') else ' collection') for x in ps),
        product_urls=' | '.join(x['url'] for x in ps if '/products/' in x['url']), price_shown=' | '.join(pr(x) if x.get('color') else f"from {money(x['price'])}" for x in ps),
        landing_url=i['landing'], source_clips=' | '.join(f"#{x['row']} {x['src']}" for x in ps), music=f"{i['music']} (from {i['music_from']}s)" + (' + real voices' if i.get('voice') else ''),
        length_s=d, size=f'{wh}, {mb} MB', made='2026-10-13', notes=''))
cols = list(rows[0].keys())
# MOTION rows are hand-logged (no info.json); carry them over from the current CSV so a rebuild never drops them
reg = f'{ROOT}/_edits/VIDEO-REGISTRY.csv'
if os.path.exists(reg):
    rows += [r for r in csv.DictReader(open(reg, encoding='utf-8-sig')) if r.get('batch') in ('MOTION', 'READY-25-PREMIUM')]
with open(f'{ROOT}/_edits/VIDEO-REGISTRY.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
print(len(rows), 'rows')
