# Roblox hair exports (from Roblox Studio)
One sub-folder per character, each holding the .obj, .mtl and texture .png that Studio writes:
  me/  grandma/  mayor/  otto/  teacher/
Export the hair WORN BY a default R6 block rig (select the whole rig, right-click, Export Selection):
the rig's head is used to line the hair up on the Blender avatar (scripts/blender/world/r6.py).
  python scripts/roblox_hair.py "<export>.obj" <hair group> assets/roblox/hair/<char>/<name>.obj <head group>
writes the hair, its texture (<name>.png) and "# head x y z"; r6 then puts it back exactly as worn
(me/twists_worn.obj came from the user's "me" avatar: Handle1 = hair, Rig1 = head).
Hairs copied out of a loose pack (no head group) are placed by r6.fit_hair, a guess; worn exports look better.
"color" in cast.json recolours the texture: its strand detail is kept, its average becomes that colour.

## Best: a catalog accessory by ID (zaiyh, 2026-12-09)
For every new character, get the hair's **catalog ID** (the number in its roblox.com/catalog link) when the hair is picked.
In Studio, InsertService:LoadAsset(id) gives the real Accessory with Roblox's own HairAttachment (what accessory-inserter
plugins do); wear it on the character's rig in Workspace.HairFit with Humanoid:AddAccessory, export the rig, and bake it
with scripts/roblox/wear_obj.py. The fit is exact, like Otto's. Record the ID in cast.json (hair.roblox[].catalogId).
Hairs without an ID (loose pack meshes, player 'RenderMesh' uploads) have no attachment: fit them by eye on the HairFit rig
(front and side) and bake that. Never swap a chosen hair for a different one to make it fit.
