"""Diorin mangalsutra listing: supplier zips -> SKU photo folders, Shopify drafts data, team CSVs.

  python -I listing.py unzip   <batch_folder> <work>
  python -I listing.py dupcheck <work> <store.tsv>          store.tsv: one "SKU<TAB>image_url" per line (all live + draft mangalsutras)
  python -I listing.py build   <batch.json> <batch_folder> <work>
  python -I listing.py upload  <staged_response_file> <batch_folder> <work>
  python -I listing.py vars    <work>                        prints the productSet variables
  python -I listing.py outputs <work>                        after the drafts exist: checks online photos, writes CSVs, sheet, zip

<batch_folder> holds the zips; results go to <batch_folder>/Listing. <work> is a temporary folder.
Needs Python 3, ffmpeg and curl. No other packages.
"""
import csv, hashlib, json, math, os, shutil, subprocess, sys, urllib.request, zipfile

CDN = "https://cdn.shopify.com/s/files/1/0856/3792/3173/files/"
STAGE_HOST = "https://shopify-staged-uploads.storage.googleapis.com/"
FONT = "fontfile='C\\:/Windows/Fonts/arialbd.ttf'"
CHAIN = {"full": "full black bead-style chain", "spaced": "spaced black bead-style stations"}
VIEWS = ["On model - front (main)", "On model - view 2", "On model - view 3", "On display stand"]
CARE = "Keep away from water, perfume and moisture. Store separately in a clean, dry pouch."
TC = "To confirm"
TEAM = ["SKU","Original Product Name","Listing Title (Marketplace Master)","Brand","Category","Product Type","Finish / Colour","Design / Motif","Enhanced Product Description","Bullet 1","Bullet 2","Bullet 3","Bullet 4","Bullet 5","Search Keywords / Backend Terms","Target Search Phrases","SEO URL Slug Suggestion","Selling Price (Source)","MRP / List Price","Available Stock (Source purchase stock)","Purchase Cost (Source)","Image Count (Source)","Image URLs / filenames","Base Material","Plating Material / Micron","Stone Type","Chain Length (cm/in)","Pendant Size (L x W)","Product Weight (g)","Closure / Clasp","Net Quantity / Pack Of","Country of Origin","Manufacturer / Packer / Importer Details","HSN Code","GST / Tax Code","Barcode / GTIN / EAN","Care Instructions","Collection","Source Description","Source Specification","Listing Readiness","Open Items Before Publishing"]
EXTRA = ["Source Zip Folder","Original Image Names","Image Files","Image 1 URL (main)","Image 2 URL","Image 3 URL","Image 4 URL","Website Title","SEO Title","SEO Meta Description","Tags","Website Description (HTML)","Shopify Status"]


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def zip_key(name):
    return os.path.splitext(name)[0].strip()


def photos(folder):
    return sorted(f for f in os.listdir(folder) if f.lower().endswith((".jpg", ".jpeg", ".png")))


def unzip(batch, work):
    for name in sorted(os.listdir(batch)):
        if not name.lower().endswith(".zip") or name.endswith("_for_listing.zip"):
            continue
        dest = os.path.join(work, "unz", zip_key(name))
        os.makedirs(dest, exist_ok=True)
        with zipfile.ZipFile(os.path.join(batch, name)) as z:
            for entry in z.infolist():
                if entry.is_dir():
                    continue
                base = os.path.basename(entry.filename)
                if base != entry.filename or ".." in base:
                    sys.exit(f"STOP: unexpected path inside {name}: {entry.filename}")
                with z.open(entry) as src, open(os.path.join(dest, base), "wb") as out:
                    shutil.copyfileobj(src, out)
        print(name, "->", ", ".join(photos(dest)))


def vector(path):
    """The area where the pendant sits, small and normalised, for comparing two photos."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf",
                          "crop=iw*0.6:ih*0.45:iw*0.2:ih*0.42,scale=120:90,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    mean = sum(raw) / len(raw)
    d = [v - mean for v in raw]
    n = math.sqrt(sum(v * v for v in d)) or 1
    return [v / n for v in d]


def dupcheck(work, store_file):
    thumbs = os.path.join(work, "store_thumbs")
    os.makedirs(thumbs, exist_ok=True)
    store = []
    for i, line in enumerate(open(store_file, encoding="utf-8")):
        if not line.strip():
            continue
        sku, url = line.strip().split("\t")
        url = url.split("?")[0]
        stem, ext = url.rsplit(".", 1)
        path = os.path.join(thumbs, f"{sku}_{i}.{ext}")
        if not os.path.exists(path):
            urllib.request.urlretrieve(f"{stem}_600x.{ext}", path)
        store.append((sku, vector(path)))
    new = {}
    unz = os.path.join(work, "unz")
    for z in sorted(os.listdir(unz)):
        new[z] = [vector(os.path.join(unz, z, f)) for f in photos(os.path.join(unz, z))]
    print("store pictures compared:", len(store))
    print("Score 1.000 = same photo. 0.90 or more = treat as already listed and look. Below 0.85 = different picture (still check by eye: a new photo of an old design scores low).")
    for z, vecs in new.items():
        best = {}
        for sku, sv in store:
            score = max(sum(a * b for a, b in zip(v, sv)) for v in vecs)
            best[sku] = max(score, best.get(sku, -1))
        top = sorted(best.items(), key=lambda x: -x[1])[:3]
        flag = "ALREADY LISTED?" if top[0][1] >= 0.90 else ""
        print(f"{z}: " + ", ".join(f"{s} {c:.3f}" for s, c in top), flag)


def build(batch_file, batch, work):
    b = load(batch_file)
    out = os.path.join(batch, "Listing")
    zips = {zip_key(n): n for n in os.listdir(batch) if n.lower().endswith(".zip") and not n.endswith("_for_listing.zip")}
    used = [zip_key(x["zip"]) for x in b["items"] + b.get("skip", [])]
    if sorted(used) != sorted(zips):
        sys.exit(f"STOP: every zip must be in batch.json once. zips={sorted(zips)} batch={sorted(used)}")

    def copy_set(zname, folder, stem):
        src_dir = os.path.join(work, "unz", zip_key(zname))
        dst_dir = os.path.join(out, folder)
        os.makedirs(dst_dir, exist_ok=True)
        pairs = []
        for k, original in enumerate(photos(src_dir), 1):
            name = f"{stem}_{k}{os.path.splitext(original)[1].lower()}"
            src, dst = os.path.join(src_dir, original), os.path.join(dst_dir, name)
            shutil.copy2(src, dst)
            if hashlib.md5(open(src, "rb").read()).digest() != hashlib.md5(open(dst, "rb").read()).digest():
                sys.exit(f"STOP: copy differs: {dst}")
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
        if len(x["meta"]) > 160:
            sys.exit(f"STOP: meta over 160 characters for {x['sku']} ({len(x['meta'])})")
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
    for key in ("sku", "name"):
        values = [i[key] for i in items]
        if len(values) != len(set(values)):
            sys.exit(f"STOP: repeated {key} in batch.json")
    data = dict(batch=b, out=out, items=items, skip=skip)
    with open(os.path.join(work, "products.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    for i in items:
        print(i["zip"], "->", i["sku"], i["title"], len(i["files"]), "photos")
    for s in skip:
        print(s["zip"], "-> SKIP", s["sku"], s["title"])


def upload(response_file, batch, work):
    raw = open(response_file, encoding="utf-8").read()
    data = json.JSONDecoder().raw_decode(raw[raw.index('{"data"'):])[0]["data"]["stagedUploadsCreate"]
    if data["userErrors"]:
        sys.exit(f"STOP: {data['userErrors']}")
    d = load(os.path.join(work, "products.json"))
    paths = {f: os.path.join(d["out"], i["sku"], f) for i in d["items"] for f in i["files"]}
    names = [t["resourceUrl"].rsplit("/", 1)[1] for t in data["stagedTargets"]]
    if sorted(names) != sorted(paths):
        sys.exit("STOP: staged upload names do not match the batch photos")
    urls = {}
    for name, t in zip(names, data["stagedTargets"]):
        if t["url"] != STAGE_HOST:
            sys.exit(f"STOP: unexpected upload address {t['url']}")
        cmd = ["curl", "-sS", "-o", os.devnull, "-w", "%{http_code}"]
        for p in t["parameters"]:
            cmd += ["--form-string", f"{p['name']}={p['value']}"]
        cmd += ["-F", f"file=@{paths[name].replace(os.sep, '/')};type=image/jpeg", t["url"]]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        if r.stdout.strip() != "201":
            sys.exit(f"STOP: upload failed for {name}: {r.stdout} {r.stderr}")
        urls[name] = t["resourceUrl"]
    with open(os.path.join(work, "staged.json"), "w") as f:
        json.dump(urls, f, indent=1)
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
        sys.exit("STOP: fix the store photos before sending any file")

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
            "Open Items Before Publishing": "Confirm base material, plating, stone type, chain length, pendant size, weight, clasp, country of origin, manufacturer, HSN/GST and barcode. Check category and price on each platform. If a platform needs a pure white main image (Amazon does), these photos are not pure white.",
            "Source Zip Folder": i["zip"], "Original Image Names": ", ".join(p[0] for p in i["pairs"]),
            "Image Files": ", ".join(files),
            "Website Title": i["title"], "SEO Title": i["seo_title"], "SEO Meta Description": i["meta"],
            "Tags": ", ".join(i["all_tags"]), "Website Description (HTML)": i["html"].replace("\n", ""),
            "Shopify Status": "Draft",
        }
        for k in range(4):
            r["Image 1 URL (main)" if k == 0 else f"Image {k + 1} URL"] = CDN + files[k] if k < len(files) else ""
        if set(r) != set(TEAM + EXTRA):
            sys.exit(f"STOP: column mismatch {set(TEAM + EXTRA) ^ set(r)}")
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


if __name__ == "__main__":
    commands = {"unzip": unzip, "dupcheck": dupcheck, "build": build, "upload": upload, "vars": variables, "outputs": outputs}
    if len(sys.argv) < 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]](*sys.argv[2:])
