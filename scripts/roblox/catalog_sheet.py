"""Search the Roblox catalog and make a labelled thumbnail sheet to pick avatar items by eye.
usage: python scripts/roblox/catalog_sheet.py <out.jpg> <category> "<query>" ["<query>" ...]
env SUB=56 classic shirts / 57 classic pants (catalog subcategory); TYPES=11,12 keeps only classic shirts/pants (8 hat, 41 hair, 42 face acc, 18 face).
category: 3 = classic clothing (shirts/pants), 11 = accessories (hair, hats, beards), 4 = body parts (faces via 13 too).
Top 12 per query by favourites; tiles show the item id, so a pick is one number."""
import io, json, os, sys, time, urllib.parse, urllib.request
from PIL import Image, ImageDraw


def get(url):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "catalog-sheet"}), timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(4 * (k + 1))
    raise RuntimeError("rate limited: " + url)


def search(q, cat, n=12):
    u = "https://catalog.roblox.com/v1/search/items/details?" + urllib.parse.urlencode(dict({"Keyword": q, "Category": cat, "Limit": 30}, **({"Subcategory": os.environ["SUB"]} if os.environ.get("SUB") else {})))
    d = json.loads(get(u)).get("data", [])
    d = [x for x in d if x.get("itemType") == "Asset"]
    types = os.environ.get("TYPES")     # e.g. TYPES=11,12: classic Shirt/Pants only (R6 drops layered clothing)
    if types: d = [x for x in d if str(x.get("assetType")) in types.split(",")]
    d.sort(key=lambda x: -x.get("favoriteCount", 0))
    return d[:n]


def main():
    out, cat, qs = sys.argv[1], sys.argv[2], sys.argv[3:]
    rows = []
    for q in qs:
        items = search(q, cat); rows.append((q, items)); time.sleep(1)
    ids = [x["id"] for _, it in rows for x in it]
    thumbs = {}
    for k in range(0, len(ids), 30):
        u = "https://thumbnails.roblox.com/v1/assets?" + urllib.parse.urlencode(
            {"assetIds": ",".join(map(str, ids[k:k + 30])), "size": "150x150", "format": "Png"})
        for t in json.loads(get(u))["data"]:
            if t.get("imageUrl"): thumbs[t["targetId"]] = t["imageUrl"]
    T = 150; sh = Image.new("RGB", (12 * T, len(rows) * (T + 34)), (40, 40, 40)); dr = ImageDraw.Draw(sh)
    for r, (q, items) in enumerate(rows):
        y = r * (T + 34); dr.text((4, y + T + 20), q, fill=(255, 220, 120))
        for c, x in enumerate(items):
            if x["id"] in thumbs:
                im = Image.open(io.BytesIO(get(thumbs[x["id"]]))).convert("RGBA")
                bg = Image.new("RGBA", im.size, (200, 200, 200, 255)); bg.alpha_composite(im)
                sh.paste(bg.convert("RGB").resize((T, T)), (c * T, y))
            dr.text((c * T + 2, y + T + 2), f"{x['id']}", fill=(255, 255, 255))
    sh.save(out, quality=80)
    json.dump({q: [{"id": x["id"], "name": x["name"], "fav": x.get("favoriteCount")} for x in it] for q, it in rows},
              open(out.rsplit(".", 1)[0] + ".json", "w"), indent=1)
    print(out, sum(len(i) for _, i in rows), "items")


if __name__ == "__main__":
    main()
