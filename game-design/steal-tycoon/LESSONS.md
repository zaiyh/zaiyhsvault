---
title: Lessons from the Monster Lab chats (2026-12-18)
tags: [game-design, tycoon, lessons]
---

# Lessons from the 2026-12-18 chats (pivot from Beast Train to the Monster Lab steal tycoon)

Newest at the top. Each lesson says what happened, the rule, and how to apply it.

## Look at the whole picture after an "invisible" change (2026-12-22)
- The hidden holder that preloads materials threw coloured lines across the map: it carried the rain materials, and they move whatever they're on. It passed validation; only the event pictures showed it.
- Rule: anything carrying a material that moves its mesh gets drawing and movement turned off, and every "nobody will see it" change still gets a picture.
- Rule: tinted light needs a paler fill. Pure red light on green grass is black.

## One button opens one screen (2026-12-19)
- I built the Luck Lab as 4 world buttons (+1/+5/+10/+100), each opening the old weapon popup with one option. zaiyh: "the way you did it before is no good". The rebuild is "good": one button opens one HypeHUD screen (`LuckShop`) with all 4 rows, each showing from > to, the price and a BUY button; D-pad moves between rows, X/back closes, the player is frozen while it's open.
- Rule: every shop or station (Lucky Wheel, rebirth, settings, collection book, gear) is one interact button plus one screen, laid out from a frame of zaiyh's STB video and styled like `MonsterShop`/`LuckShop`.
- Rule: follow STB's layout, never its exact art or names. zaiyh swapped STB's clover for our shooting star.

## A hidden HUD Controller broke the item bar (2026-12-19)
- A second "HUD Controller" device in the level swapped the quickbar, player info and equipped-item widgets for Star Wars sample widgets (`/FNE_SW_UI_Assets/PlayerHUD/...`), so custom bar items never drew. Rule: before debugging inventory code, list every HUD Controller in the level and its non-default options.

## Validation failed (2026-12-19)
- I placed `/Game/Creative/Environments/Meshes/Grass/*` meshes directly as actors. UEFN validation blocks direct references to /Game/... content, so the push failed. Rule: before placing any engine mesh by script, check that it isn't under /Game/ (use project, FNEC_*, CRG_* or Fab content, or the Creative device/prop it ships in), then run the project validation from the editor before telling zaiyh it's ready.

## Playtest 2 (2026-12-19)

**UI: replace Fortnite's base HUD, don't add to it.**
- **What happened:** the new HUD added Verse panels, but Fortnite's own health and shield bars stayed. zaiyh: "you were supposed to make a better UI. Instead, you just kept the Fortnite base UI." He also found the panels bland next to Steal the Brainrot.
- **Rule:** a UI pass hides every base element he didn't ask to keep (he keeps only the sprint bar) and is judged against STB's UI from pictures before he sees it.
- **Check:** before sending UI, list each base HUD element as hidden or kept, and put a side-by-side with an STB frame.

**Jars: when he says the look doesn't work, remove it; don't shrink it.**
- **What happened:** jars were flattened into a glowing disc under each monster. He wants no jar at all, and rarity shown as colour around the monster, plus rarity, income and price readable over its head from a distance.
- **Rule:** when zaiyh rejects a visual, take it out. Don't keep a smaller leftover version of it.

## How we work with zaiyh

**1. One working chat, not a relay.**
- **What happened:** a coordinator chat forwarded every report from the build chat. zaiyh read the same news twice, "your key still isn't saved" was repeated about 8 times, and the coordinator chat grew so long it needed a handoff.
- **Rule:** the chat that does the work talks to zaiyh directly. Start a side chat only for truly separate work, and don't re-summarise its reports.
- **Apply:** the next chat is a single working chat that uses this folder's NEXT-SESSION.md.

**2. Say a pending item once, then again only when it changes.**
- **What happened:** status lines like "still waiting on the key (checked 4:41, 4:53, 5:07...)" were noise.
- **Rule:** list what's blocked on zaiyh once, in a short numbered at-PC list, with one PushNotification. Repeat it only if something changes or he asks.

**3. Things that need zaiyh at the PC go in one batch, and only when he says he's there.**
- **What happened:** two computer-use pop-ups timed out. They only show in the Claude app on the PC, and he was on his phone.
- **What also happened:** when he was there, the run stalled because he was using his mouse ("mouse button held down"), and the turn was interrupted.
- **Rule:** before any computer use, wait for "I'm at my computer", ask for the access, and tell him to keep his hands off the mouse and keyboard until it's done, with an end time.

**4. Never give a command with a placeholder he must edit.**
- **What happened:** zaiyh ran `SetEnvironmentVariable('MESHY_API_KEY','paste-your-key-here','User')` as written, so the saved key was the placeholder text and every Meshy call failed (401).
- **Rule:** commands that take a secret ask for it with `Read-Host`, so he just pastes the key. Then verify with a free check, like Meshy's `GET /openapi/v1/balance`, without printing the key.

**5. Verify, don't watch.**
- **What happened:** a background watcher waited an hour for the key, then gave up while zaiyh was away.
- **Rule:** for anything zaiyh must do, ask once, then verify the moment he says it's done. No long pollers.

**6. Test before giving zaiyh a choice between methods, and give one recommendation.**
- **What happened:** for the particle effects we flip-flopped: material sparkles, then hand-built Niagara, then Blender covering 80-90%, then hand-built Niagara as fastest. Each was presented as a decision for him.
- **Rule:** spend 10-15 minutes testing the cheapest route on one effect, show the picture, and recommend one route with the trade-off in one line. Ask only when the answer depends on his taste or money.

**7. New tools and plugins load only in a new chat.**
- **What happened:** the Meshy plugin was enabled on claude.ai mid-chat, but its tools didn't appear in that chat.
- **Rule:** after installing a plugin, connector or MCP server, check for its tools at the start of the next chat. Don't promise them mid-chat.

## Safety limits we hit (they're fixed, work around them)
**8.** Computer use can never control the Claude app's own window, so its Save dialogs are off-limits. Get downloads from the page's network requests (a signed URL) plus curl.

**9.** `file_upload` in the built-in browser is refused in these sessions. Use the service's API with a base64 data URI. Meshy's `image_url` accepts `data:image/png;base64,...` up to 20 MB.

**10.** Don't create accounts, pay, or handle API keys or passwords for zaiyh. He does those himself; I give the exact steps.

## Meshy (AI 3D)
**11.** Code-built Blender monsters look basic. Code can't sculpt or hand-paint. The good path is concept art, then Meshy Image to 3D, then a Blender shrink, bake and rig, then UEFN. The Meshy Grinbat matched the concept: face, fur clumps, claws, torn ear and wings.

**12.** Show the concept art before spending Meshy credits. 3-4 ElevenLabs versions per monster, and zaiyh picks one.

**13. Meshy costs:**
- 35 credits per textured model on Pro; the free plan showed 30.
- Downloads need Pro.
- The API's newest model is `meshy-7.1`, while the website had 7.5. The API cost isn't confirmed yet, so log `consumed_credits` on the first run.

**14.** A late-registering paid click is costly. One Generate click registered late, a second click made a duplicate task, and it cost 70 credits instead of 35. After any paid click, wait and check before clicking again.

## Game design findings
**15.** In Steal a Brainrot, rare monsters aren't better modelled than Commons. What grows is the idea (creature, then creature plus object, then hybrid or machine, then giants or groups), the size, the glow and effects, the label and announcements, and fame. Keep one Meshy quality for every tier.

**16.** Their roster is top-heavy (12 Common vs 200+ Secret), and updates add mostly top-tier monsters. So launch with about 5 per tier (about 35), not mostly Commons, and add 3-6 a week after.

**17.** Mutations are the cheap eye candy: a material swap on any monster, fully scriptable. 13 are built.

**18.** Effects must be big, bright and short (2-3x the monster's size) to show on a bright map. Fortnite's stock particle effects are made for night scenes and vanish in daylight.

**19.** A tier disc vanishes on a white floor, so lab floors must be mid-tone.

**20.** Niagara can't be set up by script beyond swapping a template's texture and material. Copying a stock Niagara template by script then saving crashed UEFN. Either hand-build in the editor with computer use, or use Blender effect models, sprite sheets and card clouds.

**21.** Device options that show METERS take meters (Audio Player default is 4 and 32), not cm. Read back the label after setting any distance and compare it with the default (2026-12-22: 50 sounds played map-wide).

**22.** (2026-12-22) Skies: UEFN shows the highest-priority sky device, and thick clouds turn any coloured sky grey. Keep Cloud Coverage near .04.

**23.** Smooth motion (hands, wheel, wave): prop animation keyframes, not repeated MoveTo/TeleportTo. Test it once at startup, log the result, and keep a fallback.

**24.** UEFN stores light-blue pictures as bump maps on import. Run uefn/fix_blue_textures.py after importing pictures; it skips real bump maps (_N, _N0-3).

**25.** Material Sine/Cosine nodes count in whole turns, not radians.

**26.** Fortnite validation refuses StreamingDistanceMultiplier (30 errors). Sharper from far away = bigger textures only.

**27.** Props already placed in the level don't count toward the 100-per-device spawn limit, so effects wait under the map instead of being spawned.

**28.** A material copied from one monster brings that monster's picture with it. After making versions, check that each one uses its own.

**29.** When a feature replaces another (hands replaced weapon tiers), follow every promise the old one kept: the rebirth's STRONGER SLAP did nothing for a day.

**30.** Unused files don't ship in the upload. Deleting them frees disk only; read size_report.py before promising a smaller download.

**31.** Prove unused = no path from the level or the Verse code to it (asset registry), then check again in the live level. The registry keeps listing deleted actors until a restart; trust the files on disk.

**32.** Before parking a prop under the map, measure how tall it is.

**33.** Blender can order a mesh's faces differently on every run. Never save UVs by index and load them in the next run (the jar's eyes got triangle marks): save the painted mesh itself and reuse it.

**34.** Test copies standing in the level during a re-import keep the old pose (the jars lay on their backs). Place fresh ones before judging.

**35.** A new sound device also goes in the list in ToggleSfx, or "sound effects off" doesn't mute it.

**36.** Snow, or anything else that covers the map, can be one placed mesh: thin sheet under the paths (ground 1152, paths 1158, belt 1172) plus caps draped by dropping rays on each model. It is fitted to the layout, so moving a shop means rebuilding it.
