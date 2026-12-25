# Monster Lab: publishing pack (2026-12-21)

Everything for the Creator Portal island page. Nothing is uploaded: zaiyh pastes it in and presses publish.
Rules checked 2026-12-21 against Epic's docs ("Thumbnail image policies", "Game details screen").

## Title (pick one)
1. **Monster Lab: Steal & Mutate** (my pick: says the loop and the twist; avoids "Steal a ...", which every clone uses)
2. **Monster Lab Tycoon**
3. **Monster Lab Heist**

Epic pre-checks titles for similarity to published islands, and a close match gets hidden from the top rows. If the
portal flags it, take the next option. Keep "Brainrot" out of it.

## Game description
Epic has no separate tagline: the first line of the description is the hook.

> Build a monster lab, catch rare monsters off the belt and STEAL your friends' best ones before they lock their door!
>
> - Buy monsters as they ride the belt: Common up to ???, 55 kinds
> - 12 mutations (Molten, Frozen, Cosmic, Glitch and more) and 9 traits from meteor and lightning strikes
> - Sneak into other labs, grab a monster and run it home before the alarm catches you
> - Set traps at your door and lock your lab to stop thieves
> - Fuse three monsters into a rarer one, spin the Lucky Wheel, rebirth for more luck
> - Events: meteor showers, lightning storms, mutation waves and the Lab Meltdown
> - Fill the Monster Book, finish daily quests, keep your login streak
> - Your lab saves: come back to cash waiting for you

Check before pasting: every line must match the published build (Epic rejects misleading pages). If combat, traps or
the 55 count change before launch, edit this.

## Genre and tags
- **Genre:** Tycoon (if the portal has no Tycoon genre, pick Simulation). Changing it later has a 30-day cooldown.
- **Tags (max 4):** tycoon, simulator, pvp, collecting. The portal gives the list; if one isn't there, use the closest
  ("casual", "party").

## How to play (loading-screen bullets)
- Buy monsters from the belt to earn cash every second
- Step on your cash pad to collect
- Steal from other labs and run home before you're caught
- Rebirth for more luck and better monsters

## "What has changed" (first release; only Epic and the rating board see it)
> First release. Tycoon with 8 player labs, a monster belt, stealing between labs, mutations, traits, timed events,
> fusion, a Lucky Wheel, rebirths, daily quests and a Monster Book. Optional in-island purchases (Lab Store) with odds
> shown before every random item.

## Thumbnail
- 2026-12-24: zaiyh picked B. The five files to upload are in `final/`, numbered: 1 and 2 landscape (words, art only), 3 and 4 portrait (words, art only), 5 name logo. Why: THUMBNAIL-RESEARCH.md.
- All five are the same art on purpose: they are one thumbnail in different shapes. Different pictures go in the "up to three gameplay screenshots" spot (not made yet: belt, a steal, the Spiral Lord fight, from a real play recording).
- Epic now needs FIVE pictures (since October 22, 2026): landscape and portrait (1440x1920), each with and without words, and the name logo (1440x608 PNG).
- Old, replaced by v3: `thumbnail_v2_1920x1080.jpg` (811 KB): same line-up, sharp monsters, Spiralord's face visible.
- `thumbnail_1920x1080.jpg` (692 KB; rule: at least 1920x1080, 16:9, under 5 MB).
- Hero line-up on the hub belt (zaiyh 2026-12-21: best monsters, Spiralord in it, every monster in its aura):
  Spiralord (centre, Secret violet), Pyrowyrm (Extraordinary gold), Plasmaray and Gloop (Mythic pink),
  ReactorRex (Legendary orange).
- The in-game aura columns (SM_Aura) cover the monsters in a still picture, so the thumbnail draws each aura as a soft
  rarity-coloured glow behind the monster instead.
- How it's made, in the UEFN editor:
  0. `../uefn/full_res_pictures.py` with `FULL = True` (blurry monsters without it); `FULL = False` when done, before saving.
  1. `thumb_place.py` places the monsters, facing the camera, and hides the "Sample Text" billboards. Capture `thumb_A.png`.
  2. `belt_hide.py`, then capture with the monsters (`thumb_A2.png`).
  3. `thumb_place.py` with `VAR='Crimson'` and `VAR='Frozen'`, one capture each (`thumb_Crimson.png`, `thumb_Frozen.png`).
  4. `belt_show.py` and `thumb_clean.py` put the level back.
  5. `make_thumb.py` builds the masks and glows and adds the title.
- Allowed per Epic's policy: no XP, AFK, "level up", V-Bucks or coin images, no button prompts, no Epic art, no blood
  or guns. Spiralord and Pyrowyrm are the edgiest-looking monsters shown; neither is gory.

## Rating questionnaire (zaiyh)
- Digital purchases: yes (the Lab Store sells V-Bucks items, including random items with shown odds).
- Violence: Fortnite-style weapons between players, cartoon only, no blood. (Combat changes still wait on zaiyh's playtest.)
- No user chat beyond Fortnite's own, no gambling for real money, no real-world currency.

## Still to do before publishing (see PUBLISH-CHECKLIST.md)
- Restore the real event timings on the game device (FirstEvent 360, EventSeconds 720, EventGap 600, StrikeEvery 45,
  MeltdownTestAt -1, MeltdownSeconds 1800). I do this when zaiyh says playtesting is done.
- Mothrax: the name is close to Mothra (Toho). zaiyh's call; renaming is one string plus the book page.
- Publish a private version first; test purchases with 2 accounts; then go public.
