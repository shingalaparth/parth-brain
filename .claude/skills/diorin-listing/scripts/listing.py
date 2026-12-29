"""Diorin mangalsutra listing: supplier zips -> SKU photo folders, Shopify drafts data, team CSVs.
Every command stops with "STOP: ..." instead of guessing.

  python -I listing.py unzip     <batch_folder> <work>
  python -I listing.py storelist <saved_shopify_reply> <work>   makes <work>/store.tsv (SKU, image url, title)
  python -I listing.py dupcheck  <work>                          which new photo sets are already in the store
  python -I listing.py closeups  <work>                          close-up sheets (new and store) for the by-eye check
  python -I listing.py build     <batch.json> <batch_folder> <work>
  python -I listing.py upload    <staged_response_file> <work>
  python -I listing.py vars      <work>                          prints the productSet variables
  python -I listing.py outputs   <work>                          after the drafts exist: checks online photos, writes CSVs, sheet, zip
  python -I listing.py platform-images <work>                    3:4 copies for Myntra (JPG) and Eternz (WEBP)
  python -I listing.py sanskruti-vars <work> <diorin_export_file> <sanskruti_location_id> <chunk 1..3>
                                                                 copy Diorin products to Sanskruti by Diorin (brand swapped)
  python -I listing.py sanskruti-compare <work> <sanskruti_readback_file>   proves the copy matches the Diorin data
  python -I listing.py sanskruti-csv <diorin_export_file> <out_folder> [products.json]
                                                                 full-info CSVs for another AI that has Sanskruti access

<batch_folder> holds the zips; results go to <batch_folder>/Listing. <work> is a temporary folder.
Order: unzip, storelist, dupcheck, build, upload, vars, (create drafts), outputs.
Needs Python 3, ffmpeg and curl. No other packages.
"""
import csv, hashlib, json, math, os, re, shutil, subprocess, sys, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor

CDN = "https://cdn.shopify.com/s/files/1/0856/3792/3173/files/"
STAGE_HOST = "https://shopify-staged-uploads.storage.googleapis.com/"
FONT = "fontfile='C\\:/Windows/Fonts/arialbd.ttf'"
CHAIN = {"full": "full black bead-style chain", "spaced": "spaced black bead-style stations"}
VIEWS = ["On model - front (main)", "On model - view 2", "On model - view 3", "On display stand"]
CARE = "Keep away from water, perfume and moisture. Store separately in a clean, dry pouch."
TC = "To confirm"
ALREADY = 0.90  # dupcheck score from which a photo set counts as already listed

# Owner naming rules (see references/naming-and-copy.md). The second line: same goddess or story as one already used.
BANNED_NAMES = {"sita", "vaidehi", "janaki", "radha", "radhika", "sati", "draupadi", "panchali", "dhumavati", "kali",
                "chamunda", "kalaratri", "chhinnamasta", "swaha", "kushmanda", "indira", "padmini", "rati", "santoshi",
                "indrani", "tulsi", "urmila"}
# Words listing text may not use unless Parth has confirmed the fact (then list it in batch.json "confirmed_words").
CLAIM_WORDS = ["diamond", "anti-tarnish", "antitarnish", "waterproof", "water-proof", "18k", "real gold", "solid gold",
               "silver", "brass", "copper", "cz", "zircon", "warranty", "lifetime", "guarantee", "guaranteed",
               "hallmark", "hallmarked", "hypoallergenic", "skin safe", "skin-safe", "offer", "free", "sale", "best",
               "premium quality"]

TEAM = ["SKU","Original Product Name","Listing Title (Marketplace Master)","Brand","Category","Product Type","Finish / Colour","Design / Motif","Enhanced Product Description","Bullet 1","Bullet 2","Bullet 3","Bullet 4","Bullet 5","Search Keywords / Backend Terms","Target Search Phrases","SEO URL Slug Suggestion","Selling Price (Source)","MRP / List Price","Available Stock (Source purchase stock)","Purchase Cost (Source)","Image Count (Source)","Image URLs / filenames","Base Material","Plating Material / Micron","Stone Type","Chain Length (cm/in)","Pendant Size (L x W)","Product Weight (g)","Closure / Clasp","Net Quantity / Pack Of","Country of Origin","Manufacturer / Packer / Importer Details","HSN Code","GST / Tax Code","Barcode / GTIN / EAN","Care Instructions","Collection","Source Description","Source Specification","Listing Readiness","Open Items Before Publishing"]
EXTRA = ["Source Zip Folder","Original Image Names","Image Files","Image 1 URL (main)","Image 2 URL","Image 3 URL","Image 4 URL","Website Title","SEO Title","SEO Meta Description","Tags","Website Description (HTML)","Shopify Status"]


def stop(message):
    sys.exit("STOP: " + message)


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def zip_key(name):
    return os.path.splitext(name)[0].strip()


def batch_zips(batch):
    return {zip_key(n): n for n in os.listdir(batch) if n.lower().endswith(".zip") and not n.endswith("_for_listing.zip")}


def photos(folder):
    return sorted(f for f in os.listdir(folder) if f.lower().endswith((".jpg", ".jpeg", ".png")))


def md5(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def size_of(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", path],
                       capture_output=True, text=True, check=True)
    w, h = r.stdout.strip().split(",")[:2]
    return int(w), int(h)


def sku_number(sku):
    m = re.fullmatch(r"Mangalsutra_(\d{3})", sku)
    if not m:
        stop(f"bad SKU '{sku}', expected Mangalsutra_NNN")
    return int(m.group(1))


def unzip(batch, work):
    zips = batch_zips(batch)
    if not zips:
        stop(f"no zips in {batch}")
    seen = {}
    for key, name in sorted(zips.items()):
        dest = os.path.join(work, "unz", key)
        os.makedirs(dest, exist_ok=True)
        with zipfile.ZipFile(os.path.join(batch, name)) as z:
            for entry in z.infolist():
                if entry.is_dir():
                    continue
                base = os.path.basename(entry.filename)
                if base != entry.filename or ".." in base:
                    stop(f"unexpected path inside {name}: {entry.filename}")
                if not base.lower().endswith((".jpg", ".jpeg", ".png")):
                    stop(f"not a photo inside {name}: {base}")
                with z.open(entry) as src, open(os.path.join(dest, base), "wb") as out:
                    shutil.copyfileobj(src, out)
        files = photos(dest)
        notes = []
        for f in files:
            path = os.path.join(dest, f)
            digest = md5(path)
            if digest in seen and seen[digest][0] != key:
                stop(f"{name}/{f} is the same file as {seen[digest][0]}/{seen[digest][1]}")
            seen[digest] = (key, f)
            w, h = size_of(path)
            if min(w, h) < 1000 or w != h:
                notes.append(f"{f} is {w}x{h}")
        print(name, "->", ", ".join(files), ("| CHECK size: " + "; ".join(notes)) if notes else "")
        if len(files) != 4:
            print(f"   CHECK: {len(files)} photos (4 is normal)")


def storelist(reply_file, work):
    raw = open(reply_file, encoding="utf-8").read()
    data = json.JSONDecoder().raw_decode(raw[raw.index('{"data"'):])[0]["data"]["products"]
    if data.get("pageInfo", {}).get("hasNextPage"):
        print("CHECK: more pages exist; run this again for the next page and keep all lines")
    lines = []
    for p in data["nodes"]:
        sku = (p["variants"]["nodes"] or [{}])[0].get("sku")
        if not sku:
            continue
        for m in p["media"]["nodes"]:
            if m.get("preview") and m["preview"].get("image"):
                lines.append(f"{sku}\t{m['preview']['image']['url']}\t{p['title']}")
    os.makedirs(work, exist_ok=True)
    path = os.path.join(work, "store.tsv")
    old = open(path, encoding="utf-8").read().splitlines() if os.path.exists(path) else []
    merged = list(dict.fromkeys(old + lines))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(merged) + "\n")
    print("store.tsv:", len(merged), "photos of", len({x.split('\t')[0] for x in merged}), "products")


def read_store(work):
    path = os.path.join(work, "store.tsv")
    if not os.path.exists(path):
        stop("no store.tsv: query the store and run 'storelist' first")
    rows = [line.split("\t") for line in open(path, encoding="utf-8").read().splitlines() if line.strip()]
    if any(len(r) < 3 for r in rows):
        stop("store.tsv needs 3 columns: SKU, image url, title")
    return rows


def vector(path):
    """The area where the pendant sits, small and normalised, for comparing two photos."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf",
                          "crop=iw*0.6:ih*0.45:iw*0.2:ih*0.42,scale=120:90,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    mean = sum(raw) / len(raw)
    d = [v - mean for v in raw]
    n = math.sqrt(sum(v * v for v in d)) or 1
    return [v / n for v in d]


def dupcheck(work):
    thumbs = os.path.join(work, "store_thumbs")
    os.makedirs(thumbs, exist_ok=True)
    store = []
    for sku, url, _title in read_store(work):
        url = url.split("?")[0]
        stem, ext = url.rsplit(".", 1)
        path = os.path.join(thumbs, hashlib.md5(url.encode()).hexdigest()[:16] + "." + ext)
        if not os.path.exists(path):
            urllib.request.urlretrieve(f"{stem}_600x.{ext}", path)
        store.append((sku, vector(path)))
    unz = os.path.join(work, "unz")
    print("store pictures compared:", len(store))
    print(f"Score 1.000 = same photo. {ALREADY:.2f} or more = already listed. Lower = different picture, "
          "but a NEW photo of an old design also scores low: still look by eye.")
    result = {}
    for z in sorted(os.listdir(unz)):
        vecs = [vector(os.path.join(unz, z, f)) for f in photos(os.path.join(unz, z))]
        best = {}
        for sku, sv in store:
            score = max(sum(a * b for a, b in zip(v, sv)) for v in vecs)
            best[sku] = max(score, best.get(sku, -1))
        top = sorted(best.items(), key=lambda x: -x[1])[:3]
        result[z] = top[0]
        print(f"{z}: " + ", ".join(f"{s} {c:.3f}" for s, c in top), "ALREADY LISTED" if top[0][1] >= ALREADY else "")
    save(os.path.join(work, "dupcheck.json"), result)
    numbers = [sku_number(s) for s, _ in store if re.fullmatch(r"Mangalsutra_\d{3}", s)]
    print(f"highest SKU in the store: Mangalsutra_{max(numbers):03d} -> next: Mangalsutra_{max(numbers) + 1:03d}")


def grid(cells, columns, target, work):
    """cells = [(path, label)] -> one labelled close-up picture of the pendant area."""
    graph, refs, layout, inputs = [], [], [], []
    for n, (path, label) in enumerate(cells):
        inputs += ["-i", os.path.relpath(path, work)]  # short relative paths keep the command line small
        graph.append(f"[{n}:v]crop=iw*0.56:ih*0.44:iw*0.22:ih*0.46,scale=320:252,pad=326:258:3:3:color=black,"
                     f"drawtext={FONT}:text='{label}':fontcolor=white:box=1:boxcolor=black:fontsize=18:x=6:y=6[v{n}]")
        refs.append(f"[v{n}]")
        layout.append(f"{(n % columns) * 326}_{(n // columns) * 258}")
    chain = ";".join(graph) + ";" + "".join(refs)
    chain += f"xstack=inputs={len(cells)}:layout={'|'.join(layout)}:fill=white" if len(cells) > 1 else "null"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", chain, "-frames:v", "1", "-q:v", "3",
                    os.path.abspath(target)], check=True, cwd=work)
    print(target)


def closeups(work):
    """For the by-eye check: every new photo, and the first photo of every store mangalsutra."""
    unz = os.path.join(work, "unz")
    cells = [(os.path.join(unz, z, f), f"{z} p{k}") for z in sorted(os.listdir(unz))
             for k, f in enumerate(photos(os.path.join(unz, z)), 1)]
    grid(cells, 4, os.path.join(work, "closeups_new.jpg"), work)
    first = {}
    for sku, url, _title in read_store(work):
        url = url.split("?")[0]
        path = os.path.join(work, "store_thumbs", hashlib.md5(url.encode()).hexdigest()[:16] + "." + url.rsplit(".", 1)[1])
        if sku not in first:
            if not os.path.exists(path):
                stop("run 'dupcheck' first: store pictures are not downloaded")
            first[sku] = path
    cells = [(path, sku.split("_")[-1]) for sku, path in sorted(first.items())]
    for page in range(0, len(cells), 48):
        grid(cells[page:page + 48], 8, os.path.join(work, f"closeups_store_{page // 48 + 1}.jpg"), work)


def check_batch(b, batch, work):
    """All the rules that can be checked by machine, before anything is written."""
    problems = []
    for key in ("date", "price", "mrp", "stock", "location", "items"):
        if key not in b:
            stop(f"batch.json has no '{key}'")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", b["date"]):
        problems.append("date must be YYYY-MM-DD")
    if not 0 < float(b["price"]) <= float(b["mrp"]):
        problems.append("price must be above 0 and not above mrp")
    if not isinstance(b["stock"], int) or b["stock"] < 0:
        problems.append("stock must be a whole number")

    zips = batch_zips(batch)
    entries = b["items"] + b.get("skip", [])
    used = [zip_key(x["zip"]) for x in entries]
    if sorted(used) != sorted(zips):
        problems.append(f"every zip must be in batch.json exactly once. zips={sorted(zips)} batch={sorted(used)}")

    store = read_store(work)
    store_skus = {s for s, _, _ in store}
    first_words = {t.split()[0].lower(): s for s, _, t in store if t.strip()}
    dup_path = os.path.join(work, "dupcheck.json")
    if not os.path.exists(dup_path):
        stop("run 'dupcheck' before 'build'")
    dups = load(dup_path)
    for i in b["items"]:
        z = zip_key(i["zip"])
        if z in dups and dups[z][1] >= ALREADY:
            problems.append(f"{i['zip']} is already listed as {dups[z][0]} (score {dups[z][1]:.3f}): put it in 'skip'")

    numbers = []
    names = []
    confirmed = {w.lower() for w in b.get("confirmed_words", [])}
    for i in b["items"]:
        for key in ("zip", "sku", "name", "design", "chain", "motif", "desc", "tags", "stones", "meta"):
            if not i.get(key):
                stop(f"{i.get('sku', i.get('zip'))}: missing '{key}'")
        numbers.append(sku_number(i["sku"]))
        if i["sku"] in store_skus:
            problems.append(f"{i['sku']} already exists in the store")
        name = i["name"].strip().lower()
        names.append(name)
        if name in BANNED_NAMES:
            problems.append(f"{i['sku']}: name '{i['name']}' is banned for a mangalsutra")
        if name in first_words:
            problems.append(f"{i['sku']}: name '{i['name']}' is already used by {first_words[name]}")
        if i["chain"] not in CHAIN:
            problems.append(f"{i['sku']}: chain must be 'full' or 'spaced'")
        if len(i["meta"]) > 160:
            problems.append(f"{i['sku']}: meta is {len(i['meta'])} characters (max 160)")
        text = " ".join([i["design"], i["motif"], i["desc"], i["meta"], i["stones"], " ".join(i["tags"])]).lower()
        for word in CLAIM_WORDS:
            if word not in confirmed and re.search(r"(?<![a-z0-9])" + re.escape(word) + r"(?![a-z0-9])", text):
                problems.append(f"{i['sku']}: text says '{word}', not confirmed for these pieces")
    if len(set(names)) != len(names):
        problems.append("the same name is used twice in this batch")
    if numbers:
        top = max((sku_number(s) for s in store_skus if re.fullmatch(r"Mangalsutra_\d{3}", s)), default=0)
        if sorted(numbers) != list(range(min(numbers), min(numbers) + len(numbers))):
            problems.append(f"SKU numbers are not one after another: {sorted(numbers)}")
        if min(numbers) <= top:
            problems.append(f"first new SKU {min(numbers)} is not above the store's highest {top}")
        elif min(numbers) != top + 1:
            print(f"CHECK: store's highest is {top}, this batch starts at {min(numbers)}")
    for s in b.get("skip", []):
        if s["sku"] not in store_skus:
            problems.append(f"skip entry {s['sku']} is not in the store")
    if problems:
        stop("fix batch.json first:\n  - " + "\n  - ".join(problems))
    return zips


def build(batch_file, batch, work):
    b = load(batch_file)
    zips = check_batch(b, batch, work)
    out = os.path.join(batch, "Listing")

    def copy_set(zname, folder, stem):
        src_dir = os.path.join(work, "unz", zip_key(zname))
        dst_dir = os.path.join(out, folder)
        os.makedirs(dst_dir, exist_ok=True)
        pairs = []
        for k, original in enumerate(photos(src_dir), 1):
            name = f"{stem}_{k}{os.path.splitext(original)[1].lower()}"
            src, dst = os.path.join(src_dir, original), os.path.join(dst_dir, name)
            if os.path.exists(dst) and md5(dst) != md5(src):
                stop(f"{dst} exists with another photo: move the old Listing folder away first")
            shutil.copy2(src, dst)
            if md5(src) != md5(dst):
                stop(f"copy differs: {dst}")
            pairs.append([original, name])
        return pairs

    items = []
    for x in b["items"]:
        i = dict(x)
        i["zip"] = zips[zip_key(x["zip"])]
        i["beads"] = CHAIN[x["chain"]]
        i["title"] = f"{x['name']} Mangalsutra"
        i["seo_title"] = f"{x['name']} {x['design']} Mangalsutra"
        i["handle"] = i["seo_title"].lower().replace(" ", "-")
        i["html"] = (f"<p>{x['desc']}</p><ul>\n<li>Design: {x['motif']}</li>\n"
                     "<li>Visible finish: Gold-tone</li>\n<li>Style: Mangalsutra</li>\n</ul>")
        i["pairs"] = copy_set(x["zip"], x["sku"], x["sku"])
        i["files"] = [p[1] for p in i["pairs"]]
        i["alts"] = [f"{i['seo_title']} - photo {k}" for k in range(1, len(i["files"]) + 1)]
        i["all_tags"] = ["black bead necklace", "Diorin", "Mangalsutra", f"Mangalsutra-New-{b['date']}"] + x["tags"]
        items.append(i)
    skip = []
    for x in b.get("skip", []):
        s = dict(x)
        s["zip"] = zips[zip_key(x["zip"])]
        s["pairs"] = copy_set(x["zip"], f"SKIP_{x['sku']}_already_listed", x["sku"])
        skip.append(s)
    save(os.path.join(work, "products.json"), dict(batch=b, out=out, items=items, skip=skip))
    for i in items:
        print(i["zip"], "->", i["sku"], i["title"], len(i["files"]), "photos")
    for s in skip:
        print(s["zip"], "-> SKIP", s["sku"], s["title"])
    print("all checks passed")


def upload(response_file, work):
    raw = open(response_file, encoding="utf-8").read()
    data = json.JSONDecoder().raw_decode(raw[raw.index('{"data"'):])[0]["data"]["stagedUploadsCreate"]
    if data["userErrors"]:
        stop(str(data["userErrors"]))
    d = load(os.path.join(work, "products.json"))
    paths = {f: os.path.join(d["out"], i["sku"], f) for i in d["items"] for f in i["files"]}
    names = [t["resourceUrl"].rsplit("/", 1)[1] for t in data["stagedTargets"]]
    if sorted(names) != sorted(paths):
        stop("staged upload names do not match the batch photos")
    def send(pair):
        name, t = pair
        if t["url"] != STAGE_HOST:
            stop(f"unexpected upload address {t['url']}")
        cmd = ["curl", "-sS", "-o", os.devnull, "-w", "%{http_code}"]
        for p in t["parameters"]:
            cmd += ["--form-string", f"{p['name']}={p['value']}"]
        cmd += ["-F", f"file=@{paths[name].replace(os.sep, '/')};type=image/jpeg", t["url"]]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        return name, t["resourceUrl"], r.stdout.strip(), r.stderr

    urls = {}
    with ThreadPoolExecutor(4) as pool:  # four uploads at a time
        for name, url, code, err in pool.map(send, zip(names, data["stagedTargets"])):
            if code != "201":
                stop(f"upload failed for {name}: {code} {err}")
            urls[name] = url
    save(os.path.join(work, "staged.json"), urls)
    print("uploaded", len(urls))


def variables(work):
    d = load(os.path.join(work, "products.json"))
    b = d["batch"]
    urls = load(os.path.join(work, "staged.json"))
    out = {}
    for n, i in enumerate(d["items"], 1):
        out[f"p{n}"] = {
            "title": i["title"], "handle": i["handle"], "descriptionHtml": i["html"], "vendor": "Diorin",
            "productType": "Mangalsutra", "category": "gid://shopify/TaxonomyCategory/aa-6-8", "status": "DRAFT",
            "tags": i["all_tags"], "seo": {"title": i["seo_title"], "description": i["meta"]},
            "productOptions": [{"name": "Title", "values": [{"name": "Default Title"}]}],
            "variants": [{"optionValues": [{"optionName": "Title", "name": "Default Title"}], "sku": i["sku"],
                          "price": b["price"], "compareAtPrice": b["mrp"], "inventoryPolicy": "DENY", "taxable": True,
                          "inventoryItem": {"tracked": True, "requiresShipping": True},
                          "inventoryQuantities": [{"locationId": b["location"], "name": "available", "quantity": b["stock"]}]}],
            "files": [{"originalSource": urls[f], "alt": a, "contentType": "IMAGE"} for f, a in zip(i["files"], i["alts"])],
        }
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, separators=(",", ":")))


def gray(path):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", "scale=200:200,format=gray", "-f", "rawvideo", "-"],
                          capture_output=True, check=True).stdout


def outputs(work):
    d = load(os.path.join(work, "products.json"))
    b, items, skip, out = d["batch"], d["items"], d["skip"], d["out"]
    check = os.path.join(work, "cdn_check")
    os.makedirs(check, exist_ok=True)

    # 1. every online photo must match the file it was meant to be, and no other one
    local = {f: gray(os.path.join(out, i["sku"], f)) for i in items for f in i["files"]}
    wrong = []
    for name in local:
        path = os.path.join(check, name)
        urllib.request.urlretrieve(CDN + name, path)
        g = gray(path)
        best = min(local, key=lambda k: sum(abs(a - c) for a, c in zip(g, local[k])))
        if best != name:
            wrong.append((name, "looks like", best))
    print("online photos checked:", len(local), "| wrong:", wrong or "none")
    if wrong:
        stop("fix the store photos before sending any file")

    # 2. listing CSV: the team's master-sheet columns first, then extra columns
    rows = []
    for i in items:
        low = i["design"].lower()
        files = i["files"]
        r = {
            "SKU": i["sku"], "Original Product Name": i["title"],
            "Listing Title (Marketplace Master)": f"{i['title']} | Gold-Tone Black Bead Mangalsutra",
            "Brand": "Diorin", "Category": "Fashion Jewellery > Necklaces > Mangalsutra (confirm category path per platform)",
            "Product Type": "Mangalsutra",
            "Finish / Colour": "Gold Tone; black bead-style detailing; " + i["stones"].lower(),
            "Design / Motif": i["motif"],
            "Enhanced Product Description": f"Add a graceful Indian-jewellery accent to your look with the {i['title']}. {i['desc']} {CARE}",
            "Bullet 1": f"DESIGN: {i['motif']}.",
            "Bullet 2": "STYLE: Gold-tone finish with " + ("a " if i["chain"] == "full" else "") + i["beads"] + ".",
            "Bullet 3": "OCCASIONS: Style with sarees, kurtas, festive outfits, family gatherings and everyday Indian wear.",
            "Bullet 4": "PAIRING: Complements traditional and contemporary Indian outfits; see the product images for exact design details.",
            "Bullet 5": f"CARE: {CARE}",
            "Search Keywords / Backend Terms": f"{i['name'].lower()} mangalsutra; {low} mangalsutra; mangalsutra for women; mangalsutra design; black bead mangalsutra; gold tone mangalsutra; traditional mangalsutra; daily wear mangalsutra; festive mangalsutra; indian jewellery for women",
            "Target Search Phrases": f"mangalsutra for women, {i['name'].lower()} mangalsutra, {low} mangalsutra design, gold tone mangalsutra, black bead mangalsutra, daily wear mangalsutra",
            "SEO URL Slug Suggestion": i["handle"],
            "Selling Price (Source)": b["price"].split(".")[0], "MRP / List Price": b["mrp"].split(".")[0],
            "Available Stock (Source purchase stock)": str(b["stock"]), "Purchase Cost (Source)": "",
            "Image Count (Source)": str(len(files)),
            "Image URLs / filenames": " | ".join(CDN + f for f in files),
            "Base Material": TC, "Plating Material / Micron": TC,
            "Stone Type": f"{TC}: {i['stones'].lower()}; do not claim CZ, AD or diamond without checking",
            "Chain Length (cm/in)": TC, "Pendant Size (L x W)": TC, "Product Weight (g)": TC, "Closure / Clasp": TC,
            "Net Quantity / Pack Of": f"{TC} (likely 1)", "Country of Origin": TC,
            "Manufacturer / Packer / Importer Details": TC, "HSN Code": TC, "GST / Tax Code": TC,
            "Barcode / GTIN / EAN": TC, "Care Instructions": CARE, "Collection": "Mangalsutra",
            "Source Description": i["desc"],
            "Source Specification": f"DETAILS | Product Type : Mangalsutra | Finish : Gold Tone | Design Details : {i['motif']} | CARE | {CARE}",
            "Listing Readiness": "CONTENT DRAFTED - TECHNICAL / COMPLIANCE FIELDS PENDING",
            "Open Items Before Publishing": "Confirm base material, plating, stone type, chain length, pendant size, weight, clasp, country of origin, manufacturer, HSN/GST and barcode. Check category, selling price and MRP on each platform. Myntra and Eternz need 3:4 images. A platform that needs a pure white main image (Amazon) cannot use these as main.",
            "Source Zip Folder": i["zip"], "Original Image Names": ", ".join(p[0] for p in i["pairs"]),
            "Image Files": ", ".join(files),
            "Website Title": i["title"], "SEO Title": i["seo_title"], "SEO Meta Description": i["meta"],
            "Tags": ", ".join(i["all_tags"]), "Website Description (HTML)": i["html"].replace("\n", ""),
            "Shopify Status": "Draft",
        }
        for k in range(4):
            r["Image 1 URL (main)" if k == 0 else f"Image {k + 1} URL"] = CDN + files[k] if k < len(files) else ""
        # values Parth confirmed for this batch replace "To confirm"
        for column, value in b.get("specs", {}).items():
            if column not in TEAM:
                stop(f"specs has an unknown column: {column}")
            r[column] = value
        if set(r) != set(TEAM + EXTRA):
            stop(f"column mismatch {set(TEAM + EXTRA) ^ set(r)}")
        rows.append(r)
    first, last = items[0]["sku"].split("_")[1], items[-1]["sku"].split("_")[1]
    listing = os.path.join(out, f"Diorin_Mangalsutra_{first}-{last}_Listing.csv")
    with open(listing, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=TEAM + EXTRA)
        w.writeheader()
        w.writerows(rows)

    # 3. image-to-SKU map, one line per photo
    mapping = os.path.join(out, "Diorin_Image_to_SKU_Map.csv")
    everything = sorted([(i, False) for i in items] + [(s, True) for s in skip], key=lambda x: x[0]["zip"])
    with open(mapping, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Source Zip Folder", "Original Image Name", "SKU", "New Image Name", "New Image Folder", "Photo View", "Product Name", "What To Do", "Image URL"])
        for i, done in everything:
            for k, (original, name) in enumerate(i["pairs"]):
                url = (i["urls"][k] if k < len(i.get("urls", [])) else "") if done else CDN + name
                w.writerow([i["zip"], original, i["sku"], name,
                            f"SKIP_{i['sku']}_already_listed" if done else i["sku"],
                            VIEWS[k] if k < len(VIEWS) else f"View {k + 1}", i["title"],
                            f"DO NOT LIST AGAIN - {i['reason']}" if done else "List as new product", url])

    # 4. one picture: SKU beside its photos
    def text(t, y, size, color="white"):
        return f"drawtext={FONT}:text='{t}':fontcolor={color}:fontsize={size}:x=(w-tw)/2:y={y}"

    inputs, graph, refs, layout, n = [], [], [], [], 0
    for row, (i, done) in enumerate(sorted(everything, key=lambda x: x[1])):
        inputs += ["-f", "lavfi", "-i", f"color=c={'0xA8324A' if done else '0x1B5E3B'}:s=360x360:d=1"]
        lines = [text(i["sku"], 90, 34), text(i["title"].replace(" Mangalsutra", ""), 150, 34),
                 text("from " + i["zip"], 215, 24), text("SKIP - already listed" if done else "NEW", 265, 28, "yellow")]
        graph.append(f"[{n}:v]" + ",".join(lines) + f"[v{n}]")
        refs.append(f"[v{n}]")
        layout.append(f"0_{row * 364}")
        n += 1
        folder = f"SKIP_{i['sku']}_already_listed" if done else i["sku"]
        for k, (_, name) in enumerate(i["pairs"], 1):
            inputs += ["-i", os.path.join(out, folder, name)]
            graph.append(f"[{n}:v]scale=360:360,drawtext={FONT}:text='{os.path.splitext(name)[0]}':fontcolor=white:fontsize=20:box=1:boxcolor=black:x=8:y=8[v{n}]")
            refs.append(f"[v{n}]")
            layout.append(f"{k * 364}_{row * 364}")
            n += 1
    sheet = os.path.join(out, "Diorin_SKU_Picture_Sheet.jpg")
    chain = ";".join(graph) + ";" + "".join(refs) + f"xstack=inputs={n}:layout={'|'.join(layout)}:fill=white"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", chain, "-frames:v", "1", "-q:v", "3", sheet], check=True)

    # 5. one zip to hand to whoever lists on other platforms
    pack = os.path.join(out, f"Diorin_Mangalsutra_{first}-{last}_for_listing.zip")
    with zipfile.ZipFile(pack, "w", zipfile.ZIP_STORED) as z:
        for i in items:
            for name in i["files"]:
                z.write(os.path.join(out, i["sku"], name), f"{i['sku']}/{name}")
        for p in (listing, mapping, sheet):
            z.write(p, os.path.basename(p))
    for p in (listing, mapping, sheet, pack):
        print(p, os.path.getsize(p))


SANS = "Sanskruti by Diorin"


def read_products(reply_file):
    raw = open(reply_file, encoding="utf-8").read()
    nodes = json.JSONDecoder().raw_decode(raw[raw.index('{"data"'):])[0]["data"]["products"]["nodes"]
    return sorted(nodes, key=lambda p: sku_number(p["variants"]["nodes"][0]["sku"]))


def sanskruti_data(export_file, location_id, status="DRAFT", stock=25, price="699.00", mrp="1099.00"):
    """Copy of Diorin products for Sanskruti by Diorin: brand swapped, photos by Diorin link, SKU-based file names."""
    out = []
    for p in read_products(export_file):
        v = p["variants"]["nodes"][0]
        sku = v["sku"]
        if v["price"] != price or v["compareAtPrice"] != mrp:
            stop(f"{sku}: Diorin price {v['price']}/{v['compareAtPrice']} is not {price}/{mrp}")
        if "diorin" in re.sub(r"(?i)sanskruti by diorin", "", p["descriptionHtml"]).lower():
            stop(f"{sku}: the description mentions the brand; rewrite it by hand")
        seo_title = p["seo"]["title"]
        meta = re.sub(r"\bDiorin\b", SANS, p["seo"]["description"])
        if len(meta) > 160:
            stop(f"{sku}: meta is {len(meta)} characters after the brand change")
        tags = [SANS if t == "Diorin" else t for t in p["tags"]]
        if SANS not in tags:
            stop(f"{sku}: no Diorin tag to swap")
        files = []
        for k, m in enumerate(p["media"]["nodes"], 1):
            url = m["preview"]["image"]["url"].split("?")[0]
            files.append({"originalSource": url, "filename": f"{sku}_{k}." + url.rsplit(".", 1)[1],
                          "alt": m["alt"] or f"{seo_title} - photo {k}", "contentType": "IMAGE"})
        design = re.search(r"<li>Design: (.*?)</li>", p["descriptionHtml"], re.S)
        plain = re.sub(r"<[^>]+>", " ", re.search(r"<p>(.*?)</p>", p["descriptionHtml"], re.S).group(1))
        out.append({"diorin_status": p["status"], "diorin_stock": v["inventoryQuantity"],
                    "motif": design.group(1) if design else "", "plain": " ".join(plain.split()),
                    "sku": sku, "title": p["title"], "handle": p["handle"], "html": p["descriptionHtml"],
                    "seo_title": seo_title, "meta": meta, "tags": tags, "files": files,
                    "category": (p.get("category") or {}).get("id"), "type": p["productType"], "status": status,
                    "stock": stock, "price": price, "mrp": mrp, "location": location_id})
    return out


def sanskruti_input(x):
    return {"title": x["title"], "handle": x["handle"], "descriptionHtml": x["html"], "vendor": SANS,
            "productType": x["type"], "category": x["category"], "status": x["status"], "tags": x["tags"],
            "seo": {"title": x["seo_title"], "description": x["meta"]},
            "productOptions": [{"name": "Title", "values": [{"name": "Default Title"}]}],
            "variants": [{"optionValues": [{"optionName": "Title", "name": "Default Title"}], "sku": x["sku"],
                          "price": x["price"], "compareAtPrice": x["mrp"], "inventoryPolicy": "DENY", "taxable": True,
                          "inventoryItem": {"tracked": True, "requiresShipping": True},
                          "inventoryQuantities": [{"locationId": x["location"], "name": "available", "quantity": x["stock"]}]}],
            "files": x["files"]}


SANS_NOTES = {"Mangalsutra_110": "Photos 2-4 are PNG files the team changed after the first listing. Use them as given.",
              "Mangalsutra_116": "Draft on Diorin too."}


def sanskruti_csv(export_file, out_dir, products_json=""):
    """Full-info files for another AI (or person) that creates the products on Sanskruti by Diorin."""
    os.makedirs(out_dir, exist_ok=True)
    data = sanskruti_data(export_file, "look it up: the store's only location")
    made = {}
    if products_json:
        for i in load(products_json)["items"]:
            made[i["sku"]] = i
    head = ["SKU", "Batch", "Product Title", "URL Handle", "Vendor", "Product Type", "Product Category",
            "Product Category ID", "Status", "Description HTML", "Description Plain", "Design / Motif",
            "Tags (comma separated)", "SEO Title", "SEO Meta Description", "Price (INR)", "Compare-at Price (INR)",
            "Stock Quantity", "Track Quantity", "Continue Selling When Out Of Stock", "Requires Shipping", "Taxable",
            "Option Name", "Option Value", "Stock Location", "Add To Collection", "Photo Count"]
    for k in range(1, 5):
        head += [f"Photo {k} File Name", f"Photo {k} URL", f"Photo {k} Alt Text"]
    head += ["Diorin Status Now (info only)", "Diorin Stock Now (info only)", "Notes"]
    rows = []
    for x in data:
        r = [x["sku"], "2026-11-28" if sku_number(x["sku"]) <= 117 else "2026-12-14", x["title"], x["handle"], SANS,
             x["type"], "Apparel & Accessories > Jewelry > Necklaces", x["category"], "Draft", x["html"].replace("\n", ""),
             x["plain"], x["motif"], ", ".join(x["tags"]), x["seo_title"], x["meta"], x["price"], x["mrp"], x["stock"],
             "Yes", "No (deny)", "Yes", "Yes", "Title", "Default Title", "the store's only location (look it up)",
             "Mangalsutra", len(x["files"])]
        for k in range(4):
            f = x["files"][k] if k < len(x["files"]) else None
            r += [f["filename"], f["originalSource"], f["alt"]] if f else ["", "", ""]
        r += [x["diorin_status"].title(), x["diorin_stock"], SANS_NOTES.get(x["sku"], "")]
        rows.append(r)
    listing = os.path.join(out_dir, f"Sanskruti_Mangalsutra_{data[0]['sku'].split('_')[1]}-{data[-1]['sku'].split('_')[1]}_Listing.csv")
    with open(listing, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)
    mapping = os.path.join(out_dir, "Sanskruti_Image_to_SKU_Map.csv")
    with open(mapping, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["SKU", "Product Title", "Batch", "Photo No", "File Name To Use In Sanskruti", "Alt Text", "Photo Link (source, public)",
                    "Source File Name On Diorin", "Original Zip Folder", "Original Image Name", "Photo View"])
        for x in data:
            m = made.get(x["sku"])
            for k, fl in enumerate(x["files"], 1):
                orig = (m["pairs"][k - 1][0] if "pairs" in m else f"{k}.jpg") if m else ""  # first run's file had no pairs: the zips held 1.jpg-4.jpg
                view = VIEWS[k - 1] if m and k <= 4 else ("Main photo" if k == 1 else "Extra photo")
                w.writerow([x["sku"], x["title"], "2026-11-28" if sku_number(x["sku"]) <= 117 else "2026-12-14", k,
                            fl["filename"], fl["alt"], fl["originalSource"], fl["originalSource"].rsplit("/", 1)[1],
                            m["zip"] if m else "not recorded", orig or "not recorded", view])
    print(listing, len(rows), "rows;", mapping)
    return data, listing, mapping


def sanskruti_vars(work, export_file, location_id, chunk, status="DRAFT"):
    """Prints the productSet variables for products 6*(chunk-1)+1 ... 6*chunk. Also saves what the store must hold afterwards."""
    data = sanskruti_data(export_file, location_id, status)
    save(os.path.join(work, "sanskruti_expected.json"), data)
    part = data[6 * (int(chunk) - 1): 6 * int(chunk)]
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps({f"p{n}": sanskruti_input(x) for n, x in enumerate(part, 1)}, ensure_ascii=False, separators=(",", ":")))


def sanskruti_compare(work, readback_file):
    """Compares what Sanskruti now holds (same query as the Diorin export) with what it should hold."""
    want = {x["sku"]: x for x in load(os.path.join(work, "sanskruti_expected.json"))}
    have = {p["variants"]["nodes"][0]["sku"]: p for p in read_products(readback_file)}
    problems = []
    for sku, x in want.items():
        p = have.get(sku)
        if not p:
            problems.append(f"{sku}: missing in Sanskruti")
            continue
        v = p["variants"]["nodes"][0]
        checks = {"title": (p["title"], x["title"]), "handle": (p["handle"], x["handle"]), "status": (p["status"], x["status"]),
                  "vendor": (p["vendor"], SANS), "tags": (p["tags"], x["tags"]), "seo title": (p["seo"]["title"], x["seo_title"]),
                  "meta": (p["seo"]["description"], x["meta"]), "description": (p["descriptionHtml"], x["html"]),
                  "price": (v["price"], x["price"]), "mrp": (v["compareAtPrice"], x["mrp"]), "stock": (v["inventoryQuantity"], x["stock"]),
                  "photo count": (len(p["media"]["nodes"]), len(x["files"]))}
        for name, (got, exp) in checks.items():
            if got != exp:
                problems.append(f"{sku}: {name} is {got!r}, expected {exp!r}")
        for k, (m, f) in enumerate(zip(p["media"]["nodes"], x["files"]), 1):
            got = m["preview"]["image"]["url"].split("?")[0].rsplit("/", 1)[1]
            want_name = f["filename"]
            if not got.startswith(os.path.splitext(want_name)[0]):
                problems.append(f"{sku}: photo {k} file is {got}, expected {want_name}")
            if m["alt"] != f["alt"]:
                problems.append(f"{sku}: photo {k} alt is {m['alt']!r}")
    extra = [s for s in have if s not in want]
    print(f"checked {len(want)} products against Diorin data;", "problems:" if problems else "no problems")
    for line in problems:
        print("  -", line)
    if extra:
        print("  (other SKUs in the reply, not checked:", extra, ")")
    if problems:
        sys.exit(1)


def platform_images(work):
    """Centre 3:4 crop. Myntra: 1080x1440 JPG. Eternz: 900x1200 WEBP near 100 KB. Look before uploading."""
    d = load(os.path.join(work, "products.json"))
    out = d["out"]
    crop = "crop='min(iw,ih*3/4)':'min(ih,iw*4/3)'"
    notes = []
    for i in d["items"]:
        for name in i["files"]:
            src = os.path.join(out, i["sku"], name)
            stem = os.path.splitext(name)[0]
            jpg_dir = os.path.join(out, "Platform_Myntra_1080x1440", i["sku"])
            webp_dir = os.path.join(out, "Platform_Eternz_webp", i["sku"])
            os.makedirs(jpg_dir, exist_ok=True)
            os.makedirs(webp_dir, exist_ok=True)
            jpg = os.path.join(jpg_dir, stem + ".jpg")
            for q in (1, 2, 4):  # best quality first
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"{crop},scale=1080:1440:flags=lanczos",
                                "-qmin", "1", "-q:v", str(q), jpg], check=True)
                if os.path.getsize(jpg) <= 1_000_000:
                    break
            kb = os.path.getsize(jpg) // 1000
            if not 500 <= kb <= 1000:
                notes.append(kb)
            webp = os.path.join(webp_dir, stem + ".webp")
            for q in (85, 75, 65, 55, 45):
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"{crop},scale=900:1200:flags=lanczos",
                                "-c:v", "libwebp", "-quality", str(q), webp], check=True)
                if os.path.getsize(webp) <= 110_000:
                    break
    print("made 3:4 copies in", out)
    print("CHECK: the crop cuts the left and right edges; look at every product before uploading")
    if notes:
        print(f"CHECK: {len(notes)} JPGs are {min(notes)}-{max(notes)} KB; the Myntra template asks 500 KB - 1 MB. "
              "1080 px sources cannot reach it: if Myntra rejects them, ask for larger original photos")


if __name__ == "__main__":
    commands = {"unzip": unzip, "storelist": storelist, "dupcheck": dupcheck, "closeups": closeups, "build": build, "upload": upload,
                "vars": variables, "outputs": outputs, "platform-images": platform_images,
                "sanskruti-vars": sanskruti_vars, "sanskruti-compare": sanskruti_compare, "sanskruti-csv": sanskruti_csv}
    if len(sys.argv) < 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]](*sys.argv[2:])
