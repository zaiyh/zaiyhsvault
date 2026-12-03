# Lanterns: cast and shot plan, first version (3 Dec 2026)

Built for the studio in `/mnt/project-files/engine-pieces/blocky-studio-lanterns-v2.zip` (the new bees, smoke lantern
and fair square), timed to the final 1.4x voice (`words.json` from `lanterns-audio`). Copy `cast.json`, `story.json`
and `make_story.py` into its `projects/lanterns/`, along with the sound thread's `words.json` and `audio/`. To change
shots, edit `make_story.py` and run `python projects/lanterns/make_story.py`. Don't edit `story.json` by hand.

## Cast (12)
| Key | Who | Look |
|---|---|---|
| chimney | narrator, smoke lantern | grey open jacket over a lilac shirt, curly dark hair. Lilac appears on nobody else |
| otto | gold-flame rival | gold-and-cream stripes, cream trousers, spiky blond hair |
| ottoSticky | Otto after the honey | the same outfit in honey amber (the engine can't layer honey over clothes) |
| grandpa | "a lantern never picks wrong" | sage-green coat with brass buttons, white tufts |
| keeper | hive keeper in "the old stories" | stone-grey coat, wide-brim hat. **GUESS**, the script gives no description |
| guard, guard2 | gold guards | gold coats with red trim, red caps, spears |
| baker / fisher | red flame / blue flame | red-and-white stripes, white cap / blue plaid, blue hat |
| teacher | "even my teacher" | berry-coloured coat, bob |
| kidA, kidB | schoolkids and the birthday kid | teal and coral T-shirts, shorts |

Townsfolk in the square are the new `town` crowd palette. I re-checked them after the change that stops crowd members
overlapping: the fair, panic and finale crowds still look full, so the areas are unchanged. Sheets: `cast_main.png`, `cast_support.png`, `cast_kids.png`.

## Shots
87 shots over 142.6 s: mean 1.64 s, median 1.57 s, 36 cuts a minute (target 1.65 s, 1.43 s, 35). One frame per shot is
in `storyboard.jpg`, and `beats.md` has the timing. Places: the aerial town, home, the bakers' street, the fishers'
street, the school yard, and the fair square with the gate tower (by day, at night, at dusk for the old stories,
and in late afternoon for the ending). Storyboard check: detail 86.8 / 100 (edge density 14.6 % vs the target's 13.6 %),
colour 69.0 / 100 (warmth 1.31 vs 1.71).

The tower: it hums at night. On "Crack" the roof splits (`crackAt`), and it stays open after that. The bees pour
from the roof, dive at Otto, bury him, and fall asleep in a wave from Chimney. Smoke rolls along the ground for
"rolled across the whole square". In the ending, Chimney's smoke lantern hangs on the hook.

Sound is not on the shots. The sound thread's approved `sound_plan.json` covers it (`SHOT_SFX = False`).

## Still guesses
- The keeper's look. The cat, cake and honey drips are blocks.
- The guards' torches are orange flames at an estimated hand height. Otto "falls flat" is filmed from above
  because there is no lying-down pose.
- Smoke amounts. Thick smoke greyed out whole close-ups, so it is turned down. "Puff" and "the buzzing got slower"
  still lose some faces to smoke.

## Not done
- No video render or QA score yet. The storyboard was rendered in the cloud with the software renderer, so check it
  on your computer with `--gl=angle`.
