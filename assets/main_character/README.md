# The main character (zaiyh, 2026-12-09)

zaiyh's own character appears in every video as `me` in cast.json. Source: zaiyh's export
`Documents/roblox blendeer/me.obj` (saved 2026-12-09 15:31). NOT the hair library's "Me" rig: that one came from
hairttt.obj and is a different (long, brown) hair; using it was a mistake zaiyh caught.

- **Fixed in every video: the hair**, his short dark curls from me.obj as exported: `assets/roblox/hair/main_me/me_Handle1.obj`.
  No halo (zaiyh: "take off the halo"; it is Handle2 in me.obj). Copy `hair` from `main.json` unchanged, no `color` tint.
- **Skin #694028** (Roblox "Reddish brown"), read from the rig's colour in me.mtl (Kd, linear -> sRGB).
- **Per video: clothes and facial expressions** (zaiyh: "you can change the clothes and the facial expressions per
  video. Just keep the hair"). Dress him for each story in that project's outfits.json.
- Re-extract after zaiyh re-exports: `hair_library.read/rigs_of/write` on me.obj into hair/main_me (see git history of
  this file's commit for the snippet).
