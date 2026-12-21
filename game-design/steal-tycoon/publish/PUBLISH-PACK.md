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
> - Buy monsters as they ride the belt: Common up to Secret, 38 kinds
> - 12 mutations (Molten, Frozen, Cosmic, Glitch and more) and 9 traits from meteor and lightning strikes
> - Sneak into other labs, grab a monster and run it home before the alarm catches you
> - Set traps at your door and lock your lab to stop thieves
> - Fuse three monsters into a rarer one, spin the Lucky Wheel, rebirth for more luck
> - Events: meteor showers, lightning storms, mutation waves and the Lab Meltdown
> - Fill the Monster Book, finish daily quests, keep your login streak
> - Your lab saves: come back to cash waiting for you

Check before pasting: every line must match the published build (Epic rejects misleading pages). If combat, traps or
the 38 count change before launch, edit this.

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
- `thumbnail_1920x1080.jpg` (712 KB; rule: at least 1920x1080, 16:9, under 5 MB).
- Made by `make_thumb.py` from `thumb_raw.png`: an in-editor shot of the hub belt, with Pyrowyrm, Gloop and Plasmaray
  placed for the shot (removed after).
- Allowed per Epic's policy: no XP, AFK, "level up", V-Bucks or coin images, no button prompts, no Epic art, no scary
  "grotesque creature" shots (the monsters shown are the friendly ones), no blood or guns.
- Remake: place the THUMB_ monsters again (`thumb_place.py` here, run in the UEFN editor; `thumb_clean.py` removes them), capture, run `make_thumb.py`.

## Rating questionnaire (zaiyh)
- Digital purchases: yes (the Lab Store sells V-Bucks items, including random items with shown odds).
- Violence: Fortnite-style weapons between players, cartoon only, no blood. (Combat changes still wait on zaiyh's playtest.)
- No user chat beyond Fortnite's own, no gambling for real money, no real-world currency.

## Still to do before publishing (see PUBLISH-CHECKLIST.md)
- Restore the real event timings on the game device (FirstEvent 360, EventSeconds 720, EventGap 600, StrikeEvery 45,
  MeltdownTestAt -1, MeltdownSeconds 1800). I do this when zaiyh says playtesting is done.
- Mothrax: the name is close to Mothra (Toho). zaiyh's call; renaming is one string plus the book page.
- Publish a private version first; test purchases with 2 accounts; then go public.
