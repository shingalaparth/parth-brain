"""Listing from loose photo folders (mangalsutras and rings together).

  python -I mixed.py build <items.json> <work>   photo folders by SKU (ordered, AI star removed), CSVs, sheet, zip
  python -I mixed.py vars  <work>                productSet variables (after listing.py upload wrote staged.json)
  python -I mixed.py finish <products.json> <live.json>  after the drafts exist: CSV links, Sanskruti CSV + message
  python -I mixed.py team <products.json> <live.json>    Team folder: CSV for other platforms + photo pack

items.json: {"date", "source", "out", "location", "items": [{"sku", "type": "Mangalsutra"|"Ring", "name", "title",
"seo_title", "desc", "motif", "meta", "tags", "price", "mrp", "stock",
"photos": ["relative path", ...] in final order, "delogo": {"relative path": [x, y, w, h]}}]}
"""
import csv, json, os, runpy, shutil, subprocess, sys, zipfile

L = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "listing.py"), run_name="listing")
FONT, TEAM, CARE, TC = L["FONT"], L["TEAM"], L["CARE"], L["TC"]
CATEGORY = {"Mangalsutra": "gid://shopify/TaxonomyCategory/aa-6-8", "Ring": "gid://shopify/TaxonomyCategory/aa-6-9"}
EXTRA = ["Source Files", "Image Files", "Website Title", "SEO Title", "SEO Meta Description", "Tags",
         "Website Description (HTML)", "Shopify Status"]


def html(i):
    return (f"<p>{i['desc']}</p><ul>\n<li>Design: {i['motif']}</li>\n<li>Visible finish: Gold-tone</li>\n"
            f"<li>Style: {i['type']}</li>\n</ul>")


def build(items_file, work):
    d = L["load"](items_file)
    out = d["out"]
    os.makedirs(work, exist_ok=True)
    rows, mapping = [], []
    for i in d["items"]:
        folder = os.path.join(out, i["sku"])
        os.makedirs(folder, exist_ok=True)
        i["files"] = []
        for k, rel in enumerate(i["photos"], 1):
            src = os.path.join(d["source"], rel)
            name = f"{i['sku']}_{k}.jpg"
            dst = os.path.join(folder, name)
            box = i.get("delogo", {}).get(rel)
            if box:
                x, y, w, h = box
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"delogo=x={x}:y={y}:w={w}:h={h}",
                                "-q:v", "2", "-pix_fmt", "yuvj420p", dst], check=True)
            else:
                shutil.copy2(src, dst)
            i["files"].append(name)
            mapping.append([i["sku"], i["title"], k, name, rel, "star mark removed" if box else ""])
        i["handle"] = i["seo_title"].lower().replace(" ", "-")
        i["html"] = html(i)
        i["alts"] = [f"{i['seo_title']} - photo {k}" for k in range(1, len(i["files"]) + 1)]
        if len(i["meta"]) > 160:
            L["stop"](f"{i['sku']}: meta too long")
        r = {c: TC for c in TEAM}
        r.update({
            "SKU": i["sku"], "Original Product Name": i["title"], "Listing Title (Marketplace Master)": i["seo_title"],
            "Brand": "Diorin", "Category": f"Fashion Jewellery > {i['type']} (confirm category path per platform)",
            "Product Type": i["type"], "Finish / Colour": "Gold Tone; clear accents", "Design / Motif": i["motif"],
            "Enhanced Product Description": f"{i['desc']} {CARE}", "Bullet 1": f"DESIGN: {i['motif']}.",
            "Bullet 2": "STYLE: Gold-tone finish with clear accents.",
            "Bullet 3": "OCCASIONS: Festive outfits, family gatherings and everyday wear.",
            "Bullet 4": "PAIRING: Works with traditional and contemporary outfits.", "Bullet 5": f"CARE: {CARE}",
            "Search Keywords / Backend Terms": f"{i['seo_title'].lower()}; {i['type'].lower()} for women; gold tone {i['type'].lower()}",
            "Target Search Phrases": f"{i['type'].lower()} for women, gold tone {i['type'].lower()}",
            "SEO URL Slug Suggestion": i["handle"], "Selling Price (Source)": str(i["price"]),
            "MRP / List Price": str(i["mrp"]), "Available Stock (Source purchase stock)": str(i["stock"]),
            "Purchase Cost (Source)": "", "Image Count (Source)": str(len(i["files"])),
            "Image URLs / filenames": " | ".join(i["files"]), "Care Instructions": CARE, "Collection": i["type"],
            "Source Description": i["desc"], "Source Specification": f"Design: {i['motif']} | Finish: Gold Tone",
            "Listing Readiness": "CONTENT DRAFTED - TECHNICAL / COMPLIANCE FIELDS PENDING",
            "Open Items Before Publishing": "Confirm material, plating, stone, size, weight, origin, HSN/GST and barcode.",
            "Source Files": " | ".join(i["photos"]), "Image Files": " | ".join(i["files"]), "Website Title": i["title"],
            "SEO Title": i["seo_title"], "SEO Meta Description": i["meta"], "Tags": ", ".join(i["tags"]),
            "Website Description (HTML)": i["html"].replace("\n", ""), "Shopify Status": "Not created yet",
        })
        rows.append(r)

    listing = os.path.join(out, "Diorin_New_Listing_10.csv")
    with open(listing, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=TEAM + EXTRA)
        w.writeheader()
        w.writerows(rows)
    map_csv = os.path.join(out, "Diorin_Image_to_SKU_Map.csv")
    with open(map_csv, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["SKU", "Product Name", "Photo No", "New Image Name", "Original File", "Change"])
        w.writerows(mapping)

    inputs, graph, refs, layout, n = [], [], [], [], 0
    columns = max(len(i["files"]) for i in d["items"])
    for row, i in enumerate(d["items"]):
        inputs += ["-f", "lavfi", "-i", "color=c=0x1B5E3B:s=300x300:d=1"]
        graph.append(f"[{n}:v]drawtext={FONT}:text='{i['sku']}':fontcolor=white:fontsize=26:x=(w-tw)/2:y=110,"
                     f"drawtext={FONT}:text='{i['name']}':fontcolor=white:fontsize=22:x=(w-tw)/2:y=160[v{n}]")
        refs.append(f"[v{n}]")
        layout.append(f"0_{row * 304}")
        n += 1
        for k, name in enumerate(i["files"], 1):
            inputs += ["-i", os.path.join(out, i["sku"], name)]
            graph.append(f"[{n}:v]scale=300:300[v{n}]")
            refs.append(f"[v{n}]")
            layout.append(f"{k * 304}_{row * 304}")
            n += 1
    sheet = os.path.join(out, "Diorin_SKU_Picture_Sheet.jpg")
    chain = ";".join(graph) + ";" + "".join(refs) + f"xstack=inputs={n}:layout={'|'.join(layout)}:fill=white"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", chain, "-frames:v", "1", "-q:v", "3", sheet], check=True)

    pack = os.path.join(out, "Diorin_New_10_for_listing.zip")
    with zipfile.ZipFile(pack, "w", zipfile.ZIP_STORED) as z:
        for i in d["items"]:
            for name in i["files"]:
                z.write(os.path.join(out, i["sku"], name), f"{i['sku']}/{name}")
        for p in (listing, map_csv, sheet):
            z.write(p, os.path.basename(p))
    L["save"](os.path.join(work, "products.json"), d)
    print(len(d["items"]), "products,", len(mapping), "photos, columns in sheet:", columns + 1)


def variables(work):
    d = L["load"](os.path.join(work, "products.json"))
    urls = L["load"](os.path.join(work, "staged.json"))
    out = {}
    for n, i in enumerate(d["items"], 1):
        out[f"p{n}"] = {
            "title": i["title"], "handle": i["handle"], "descriptionHtml": i["html"], "vendor": "Diorin",
            "productType": i["type"], "category": CATEGORY[i["type"]], "status": "DRAFT", "tags": i["tags"],
            "seo": {"title": i["seo_title"], "description": i["meta"]},
            "productOptions": [{"name": "Title", "values": [{"name": "Default Title"}]}],
            "variants": [{"optionValues": [{"optionName": "Title", "name": "Default Title"}], "sku": i["sku"],
                          "price": f"{i['price']}.00", "compareAtPrice": f"{i['mrp']}.00", "inventoryPolicy": "DENY",
                          "taxable": True, "inventoryItem": {"tracked": True, "requiresShipping": True},
                          "inventoryQuantities": [{"locationId": d["location"], "name": "available", "quantity": i["stock"]}]}],
            "files": [{"originalSource": urls[f], "alt": a, "contentType": "IMAGE"} for f, a in zip(i["files"], i["alts"])],
        }
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, separators=(",", ":")))


SANS = "Sanskruti by Diorin"
SANS_MESSAGE = """Please add the products in the attached CSV to the Shopify store "Sanskriti By Diorin" (sanskrutibydiorin.com).

1. First check the connected store name. If it is not Sanskriti By Diorin, stop and tell me.
2. Before creating, search all products (active, draft, archived) for each SKU, handle and title. Skip any that exist and tell me.
3. Create each CSV row as one product with status DRAFT, using every field exactly as written. Vendor and brand tag: Sanskruti by Diorin.
4. Add the 4 photos from the "Photo N URL" columns in order, with the given file name and alt text.
5. Set price, compare-at price, SKU and stock (tracked, do not sell when out of stock) at the store's location.
6. Add mangalsutras to the Mangalsutra collection and rings to the Ring collection.
7. Do not publish, do not change any other product, do not guess a missing value, and do not repeat a failed create without first checking whether it was made.
8. Reply with a table: SKU, title, status, price, MRP, stock, photo count, collection.
"""


def finish(products_file, live_file):
    """After the Diorin drafts exist. live: {"urls": {sku: [4 photo links]}, "not_made": {sku: reason}}."""
    d, live = L["load"](products_file), L["load"](live_file)
    out = d["out"]
    listing = os.path.join(out, "Diorin_New_Listing_10.csv")
    with open(listing, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        sku = r["SKU"]
        if sku in live["urls"]:
            r["Shopify Status"] = "Draft on Diorin"
            r["Image URLs / filenames"] = " | ".join(live["urls"][sku])
        else:
            r["Shopify Status"] = "Not created: " + live["not_made"][sku]
    with open(listing, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    folder = os.path.join(out, "Sanskruti")
    os.makedirs(folder, exist_ok=True)
    head = ["SKU", "Product Title", "URL Handle", "Vendor", "Product Type", "Product Category ID", "Status",
            "Description HTML", "Tags (comma separated)", "SEO Title", "SEO Meta Description", "Price (INR)",
            "Compare-at Price (INR)", "Stock Quantity", "Add To Collection"]
    for k in range(1, 5):
        head += [f"Photo {k} File Name", f"Photo {k} URL", f"Photo {k} Alt Text"]
    table = []
    for i in d["items"]:
        if i["sku"] not in live["urls"]:
            continue
        meta = i["meta"].replace("rom Diorin.", f"rom {SANS}.")
        if len(meta) > 160:
            L["stop"](f"{i['sku']}: Sanskruti meta too long")
        row = [i["sku"], i["title"], i["handle"], SANS, i["type"], CATEGORY[i["type"]], "Draft", i["html"].replace("\n", ""),
               ", ".join(SANS if t == "Diorin" else t for t in i["tags"]), i["seo_title"], meta, i["price"], i["mrp"],
               i["stock"], i["type"]]
        for name, url, alt in zip(i["files"], live["urls"][i["sku"]], i["alts"]):
            row += [name, url, alt]
        table.append(row)
    sans = os.path.join(folder, "Sanskruti_New_Listing.csv")
    with open(sans, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(table)
    with open(os.path.join(folder, "Sanskruti_message_for_AI.txt"), "w", encoding="utf-8") as f:
        f.write(SANS_MESSAGE)
    pack = os.path.join(out, "Diorin_New_10_for_listing.zip")
    with zipfile.ZipFile(pack, "w", zipfile.ZIP_STORED) as z:
        for i in d["items"]:
            for name in i["files"]:
                z.write(os.path.join(out, i["sku"], name), f"{i['sku']}/{name}")
        for n in ("Diorin_New_Listing_10.csv", "Diorin_Image_to_SKU_Map.csv", "Diorin_SKU_Picture_Sheet.jpg"):
            z.write(os.path.join(out, n), n)
    print(len(table), "Sanskruti rows written")


def team(products_file, live_file):
    """One folder for the team that lists on other platforms: CSV with photo links, image map, sheet, photos, zip.
    live: {"urls": {sku: [4 photo links]}, "notes": {sku: text the team must read}}. Run listing.py platform-images first."""
    d, live = L["load"](products_file), L["load"](live_file)
    out = d["out"]
    folder = os.path.join(out, "Team")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(out, "Diorin_New_Listing_10.csv"), encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    links = ["Image 1 URL (main)", "Image 2 URL", "Image 3 URL", "Image 4 URL"]
    head = list(rows[0])
    head.remove("Shopify Status")
    head = ["Team Note"] + [h for h in head if h != "Source Files"]
    head[head.index("Image Files") + 1:head.index("Image Files") + 1] = links
    for r in rows:
        sku = r["SKU"]
        r.pop("Shopify Status")
        r.pop("Source Files")
        urls = live["urls"].get(sku, [])
        if len(urls) != 4:
            L["stop"](f"{sku}: 4 photo links needed")
        r.update(dict(zip(links, urls)))
        r["Image URLs / filenames"] = " | ".join(urls)
        r["Team Note"] = live.get("notes", {}).get(sku, "")
    name = "Diorin_Team_Listing_10.csv"
    with open(os.path.join(folder, name), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=head)
        w.writeheader()
        w.writerows(rows)
    with zipfile.ZipFile(os.path.join(folder, "Diorin_Team_Pack.zip"), "w", zipfile.ZIP_STORED) as z:
        z.write(os.path.join(folder, name), name)
        for n in ("Diorin_Image_to_SKU_Map.csv", "Diorin_SKU_Picture_Sheet.jpg"):
            z.write(os.path.join(out, n), n)
        for i in d["items"]:
            for n in i["files"]:
                stem = os.path.splitext(n)[0]
                z.write(os.path.join(out, i["sku"], n), f"Photos_Square/{i['sku']}/{n}")
                z.write(os.path.join(out, "Platform_Myntra_1080x1440", i["sku"], n), f"Photos_Myntra_1080x1440/{i['sku']}/{n}")
                z.write(os.path.join(out, "Platform_Eternz_webp", i["sku"], stem + ".webp"), f"Photos_Eternz_webp/{i['sku']}/{stem}.webp")
    print(len(rows), "rows,", len(head), "columns")


if __name__ == "__main__":
    {"build": build, "vars": variables, "finish": finish, "team": team}[sys.argv[1]](*sys.argv[2:])
