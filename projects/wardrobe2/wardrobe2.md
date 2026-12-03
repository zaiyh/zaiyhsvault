# Wardrobe pack 2, style pack 2, faces pack (2026-12-03)
Built on the umbrella engine. Changed files are in `files/` (studio-relative paths) and `wardrobe2-update.zip` (unzip over the studio).
`wardrobe2.patch` = diff against the umbrella engine src.

## Outfits (cast.json `outfit.torso.kind`)
bomber {color, trim, patch, inner} · denim {color, collar, inner} · dress {color, color2, sash, pattern: plain|dots|flowers|gingham} ·
blazer {color, shirt, tie, tie2, crest, trim} · jersey {color, color2, number} · labCoat {color, inner} · tunic {color, trim, belt} ·
waistcoat {color, shirt, bow, chain} · tracksuit {color, stripe} · chef {color, buttons, scarf}
Legs `style`: + track (stripe), pleated (3D pleated skirt, stripe), check (stripe = check colour), shorts. `socks`: knee socks colour.
`shoeStyle`: + hightop, sandal, loafer, clog.
Gear: + cape {color, lining, clasp}, apron, lanyard, headband, watch.
The 10 finished outfits are in projects/wardrobe2/cast.json (streetBomber, ranchDenim, sundress, schoolBlazer, jerseyPlayer, labScientist, adventurer, dapper, trackStar, chef).

## Hairstyles (`hair.style`)
pixie, wolfCut, locs, manBun, quiff, cornrows, sideBraid, halfUp, bigCurls, crownBraid, flatTop, sleekLong, afroPuffs.
Long hair goes in front of the chest or down the back, never through the torso.

## Faces
New expressions: starstruck, inLove, dizzy, wink, cheeky, grin, crying, sobbing, holdingTears, sleepy, sweatSmile, pout, determined,
suspicious, shocked, surprised, embarrassed, gloomy, fuming, catSmile, thinking, squeeze, proud, awkward. Crowd moods now use them too.
Character face features (cast.json `face`): lashes, freckles (colour), iris (colour), brows none|soft|thick|bushy, nose curve|dot|button|none, mole, blush false.
Face animations (shot actor `faceFx`: [{type, f?, to?}]): tears, stream, sweat, blush, gloom, vein, sparkles (animated overlays),
eyeRoll, glance, lookAround, shiver, wink, chatter, sleepy. Star/heart/spiral/teary eyes animate on their own.
Actor `talkStyle`: normal | shout | whisper | smile | nervous (how the mouth moves while talking).
