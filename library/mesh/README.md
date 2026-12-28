# Painted meshes from Blender into Studio

For detailed models whose colour is painted on the points (creatures, costumes). First used on My Dad Is The Monster, 2026-12-28.

1. In Blender the object has a point colour layer called `Col`. Faces must point outward: Roblox does not draw the back of a face, Blender does.
2. `blender -b <file.blend> -P scripts/blender/props/to_studio.py -- <out.json> <object> ...` (over 20,000 triangles is sliced by itself)
3. `.venv\Scripts\python.exe library/mesh/push.py <place name> <set name> <out.json>` (picks the Studio by the exact place name)
4. In Studio: `require(game.ServerStorage.PaintedMesh:Clone()).build(game.ServerStorage.MeshData.<set>, parent)`

The meshes last only while Studio is open; the data stays in the place if zaiyh saves it, so run `build` again after reopening.
Sculpting tools: `scripts/blender/props/sculpt.py`. Example with joints: `projects/monster-dad/studio/monster.py` and `Beast.luau`.
