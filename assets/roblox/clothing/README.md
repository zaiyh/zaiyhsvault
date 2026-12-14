# Real Roblox clothing (zaiyh, 2026-12-09: "the realistic clothing look they have ... instead of the plain look")

Characters wear real Roblox classic Shirts and Pants: the 585x559 template images, with folds, fabric and shading drawn
in. the old Blender renderer's r6.py `clothed()` (deleted 2026-12-14, in git history) cuts each template into the R6 parts exactly as Roblox maps it (`TPL`).

## Use
In a cast.json character's `outfit`, add the files (vault-relative); the painted `torso`/`legs` fields are then ignored:
```
"outfit": {..., "shirtTemplate": "assets/roblox/clothing/<project>/<name>_shirt.png", "shirtId": 144076436,
                "pantsTemplate": "assets/roblox/clothing/<project>/<name>_pants.png", "pantsId": 129458426}
```
Either one alone works (a shirt over painted skin legs, or pants with a bare torso).

## Our own, made by code (zaiyh, 2026-12-09: "try copying the Roblox style ... plain, but it also looks detailed")
`python scripts/roblox/make_clothing.py <outfits.json> <out dir>` draws template sheets in the Roblox style (flat colour,
fabric grain, darker edges, fold creases, seams, stitches, ribbed cuffs, pockets, buttons, shoes). Shirts: tee, sweater,
hoodie, suit, buttonup; pants: jeans, slacks. Examples: made/test_outfits.json -> made/*.png; compare render
out/blender/clothing_made_vs_roblox.png. All clothing materials are matte (r6.imat roughness 0.85, zaiyh: "too shiny").

## Sheets zaiyh sends (2026-12-09: "say I just send you Roblox clothing sheets, can you use those?")
Yes: any classic Shirt or Pants template works as it is. Save it to assets/roblox/clothing/<project>/ and point
shirtTemplate / pantsTemplate at it. Needs: Roblox's template layout, 585x559 (same shape at another size is scaled to
it); a PNG whose see-through parts are transparent (a JPG has none, so the skin areas would show the sheet's background).

## Getting a template (each download needs zaiyh's OK)
1. Pick the item in the catalog (classic Shirts: Category=3&Subcategory=56; Pants: Subcategory=57); keep its ID.
2. In Studio: `InsertService:LoadAsset(id)` -> its Shirt.ShirtTemplate / Pants.PantsTemplate gives the image ID.
3. `https://assetdelivery.roblox.com/v1/asset/?id=<image id>` -> the PNG. Older and Roblox-made items download without
   signing in; many newer player uploads return 401 (we never sign in for zaiyh): pick another item or ask zaiyh.

## Files
- test/shirt_denim_jacket.png: "Grey Striped Shirt with Denim Jacket" (Roblox, catalog 144076436, image 144076435)
- test/pants_jeans.png: "Jeans" (Roblox, catalog 129458426, image 129458425)
- test/shirt_grey_suit_vest.png: "Grey Suit w/ Black Vest [+]" (TIX Clothing +, catalog 6554200369)
- test/shirt_denim_white_hoodie.png: "Denim Jacket with White Hoodie" (Roblox, 398633584)
- test/shirt_blue_plaid.png: "Blue Plaid Shirt" (Roblox, 398635081)
- test/pants_ripped_skater.png: "Ripped Skater Pants" (Roblox, 398635338)
- test/pants_black_jeans_white_shoes.png: "Black Jeans with White Shoes" (Roblox, 398633812)
- test/pants_dark_green_jeans.png: "Dark Green Jeans" (Roblox, 144076760)
- test/pants_white_suit_black_vest.png: "White Suit 'n' Black Vest [-]" (TIX Clothing +, 6555794614)
Blocked (401, newer player uploads): Grey Knitted Sweater 11469196099, black suit 12116667358, all black pants 7189083561.
Check: the front, side and back render of these on the R6 body (2026-12-09) matched Roblox's own mapping.

Limit: render_video.py's blue-arm fade still repaints sleeves with the painted shirt (liars-blue only).
