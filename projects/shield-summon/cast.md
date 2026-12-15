# Cast picks (paper, 2026-12-14): my suggestions, to show zaiyh as a lineup in Studio before locking
Sheets: assets/roblox/clothing/shield-summon/{hair,hats,shirts}.jpg (+ .json with ids). Shirts are CLASSIC (R6 drops
layered clothing). Bodies: everyone on Light's body (Back Row rule). Faces: anime face accessories + emotion faces.

| who | hair / head | hat | shirt (classic) | notes |
|---|---|---|---|---|
| Theo (shield hero) | messy black 15474881355 | - | grey hoodie 11787932121 | jeans pants TBD; hoodie sleeve torn at the elbow (clue 3); round wooden shield, green gem |
| Princess Vera | red half-up wavy with bangs 112676134239992 (77905273046950 never loaded) | tiara 16893508059 | red/black royal dress 119112521732920 | sleeve ripped later (swap texture or torn-sleeve decal) |
| King | white beard 118404329146629 | red crown 118122602262348 | red royal robe 1586347940 | |
| Sword hero | (catalog hair TBD) | - | plate armour 14380567615 | sword |
| Spear hero | (TBD) | - | dark armour 99443638495865 | spear |
| Bow hero | long straight pale blonde 13919119206 (was bangs-only 18899397922: bald behind) | - | (ranger green TBD) | bow |
| Knights (8-12) | - | helmet 18541092359 | armour 10628480430 | kneel on cue |
| Maids (4-6) | headband 11928895183 | - | maid 84514717583538 | curtsy |
| Guards / townsfolk | varied | - | (Back Row/town extras reuse) | |
Still to pick: pants for each, the 3 heroes' hair + bow hero shirt, townsfolk. Weapons/shield = library props.

## Built (2026-12-15)
- `studio/build/cast.luau` builds `ServerStorage.SS_Cast`: Theo, Vera, King, Sword, Spear, Bow, Knight, Maid1, Maid2 on
  Light's body, with 3D shoes on everyone (sneaker 8924757886; boots = the same shoe in leather, tinted per character).
  Hair changes after the lineup: Sword uses blond messy hair 14318713535, Spear uses black/white 15303555087 plus a
  ponytail, and Vera adds the red tuft 18658496754.
- Faces act: `assets/roblox/talkfaces/shield/` (cast_emotions + eye_emotions + talk_faces). Uploaded ids are in `ids.json`.
  Swap the face accessory Handle.TextureID ("Accessory (Face)"; Vera's is "Accessory (Blue Girl)").
  Sets: happy / sad2 / worried2 / shocked2, plus talk_0/1/2 on neutral, and talking variants of the main emotions
  (Theo sad2 + worried2, Vera sad2 + shocked2).
