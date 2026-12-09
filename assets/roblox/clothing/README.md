# Real Roblox clothing (zaiyh, 2026-12-09: "the realistic clothing look they have ... instead of the plain look")

Characters wear real Roblox classic Shirts and Pants: the 585x559 template images, with folds, fabric and shading drawn
in. scripts/blender/world/r6.py `clothed()` cuts each template into the R6 parts exactly as Roblox maps it (`TPL`).

## Use
In a cast.json character's `outfit`, add the files (vault-relative); the painted `torso`/`legs` fields are then ignored:
```
"outfit": {..., "shirtTemplate": "assets/roblox/clothing/<project>/<name>_shirt.png", "shirtId": 144076436,
                "pantsTemplate": "assets/roblox/clothing/<project>/<name>_pants.png", "pantsId": 129458426}
```
Either one alone works (a shirt over painted skin legs, or pants with a bare torso).

## Getting a template (each download needs zaiyh's OK)
1. Pick the item in the catalog (classic Shirts: Category=3&Subcategory=56; Pants: Subcategory=57); keep its ID.
2. In Studio: `InsertService:LoadAsset(id)` -> its Shirt.ShirtTemplate / Pants.PantsTemplate gives the image ID.
3. `https://assetdelivery.roblox.com/v1/asset/?id=<image id>` -> the PNG. Older and Roblox-made items download without
   signing in; many newer player uploads return 401 (we never sign in for zaiyh): pick another item or ask zaiyh.

## Files
- test/shirt_denim_jacket.png: "Grey Striped Shirt with Denim Jacket" (Roblox, catalog 144076436, image 144076435)
- test/pants_jeans.png: "Jeans" (Roblox, catalog 129458426, image 129458425)
Check: the front, side and back render of these on the R6 body (2026-12-09) matched Roblox's own mapping.

Limit: render_video.py's blue-arm fade still repaints sleeves with the painted shirt (liars-blue only).
