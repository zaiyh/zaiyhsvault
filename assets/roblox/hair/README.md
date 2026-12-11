# Roblox hair (from Roblox Studio)

## The hair library: zaiyh's hairs (2026-12-09, the main source)
zaiyh exports rigs wearing hair from Studio to `Documents/roblox blendeer/hair/*.obj`. All of it is saved here, **hair only**
(zaiyh: "not the models, the hairs"); hats, headphones, glasses, masks, scarves and props are left out, and faces are a
separate set in `assets/roblox/faces/library/`, never paired with a hair.
- `library/<rig>/` : one OBJ + PNG per hair part, worn position kept (`# head x y z`), so it fits exactly.
- `library/hair.json` : the cast.json entry for every hair: `"hair": {"roblox": [ hair.json["<rig>"] ]}` (+ `"color"` to tint).
- `library/index.json` : every rig, its file, head, hair parts, faces and the parts left out (with why).
- Contact sheets of every part: render with the scratch sheet script, or ask; the checked exclusions are in
  `scripts/roblox/hair_library.py` (NOT_HAIR, SCARF, TURNS).

When zaiyh adds exports, run both:
```
python scripts/roblox/hair_library.py index "<Documents>/roblox blendeer/hair/<every .obj>"
python scripts/roblox/hair_library.py save
```
then look at the new parts on a contact sheet and add any hat/prop to NOT_HAIR. The 4 rigs with nothing on the head
(2 bare starter rigs, AwakenedGojo x2) are skipped.

## Other hair
- `otto/` : Otto's messy hair (zaiyh: keep). The old grandma, mayor, me and teacher hairs were removed (zaiyh, 2026-12-09);
  liars-blue's cast.json still names them, so re-rendering liars-blue needs them back from git history (commit bb7d089).
- A catalog accessory by ID: in Studio, InsertService:LoadAsset(id), wear it with Humanoid:AddAccessory on the HairFit rig,
  export and bake with scripts/roblox/wear_obj.py. Record the ID in cast.json (hair.roblox[].catalogId).
  No hands on Studio (zaiyh away): scripts can't read a hair you don't own, but wearing it makes Studio cache the mesh.
  Take the newest `%LOCALAPPDATA%/Roblox/rbx-storage/**` file holding "version 7.00", decode it with
  `scripts/roblox/rbxmesh_draco.py <cache file> <loose.obj>` (Blender's Draco DLL, no Blender run), then
  `wear_obj.py` with Head.HairAttachment.CFrame * Handle.HairAttachment.CFrame:Inverse() (in Edit mode the weld may not have moved the handle yet). Check the decoded size equals Handle.Size.
  Texture: point Studio's camera at the hair so the full-size texture streams in, then decode the new
  `rbx-storage` KTX2 (BC1/BC3 + zstd) with `scripts/roblox/ktx2_png.py`, run by Blender's bundled
  `5.3/python/bin/python.exe` (it has zstandard). Save as `library/<Rig>/<Rig>_Handle1.obj` + `.png` like the other rigs, add it to hair.json and index.json.
  First used for sky-drill: `library/Riko/` (94285694574202, Simon) and `library/BigBro/` (120172615382498, Kamina).
- "color" in cast.json recolours a hair texture: its strand detail is kept, its average becomes that colour.
