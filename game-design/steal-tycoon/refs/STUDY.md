# Steal-genre video study (2026-12-18)

- **What I watched:** 20 YouTube videos.
  - 10 Fortnite: 8 Steal the Brainrot (STB, plus STB 2) and 2 Steal An Egg.
  - 10 Roblox: Steal a Brainrot (SaB), including a devlog of a 7-day remake.
- **How:**
  - Each video got a 12-frame grid from YouTube's own scrub previews, at evenly spaced times.
  - 7 videos also got a full-size frame to read the GUI and models.
  - The frames are in this folder: `fn*` = Fortnite, `rb*` = Roblox.
- **Caveat:** I looked at frames and didn't listen to the audio. I can't see how controls feel, only what's on screen.

## Videos
| # | Game | Video | Age | Frames |
|---|---|---|---|---|
| fn01 | STB | [Kyle, I Returned To Steal The Brainrot](https://www.youtube.com/watch?v=diZ9kaESn0M) | 20h | grid + HUD full |
| fn02 | STB | [Hexsona, I LOST My BEST Brainrots](https://www.youtube.com/watch?v=iJAJxKJVSUI) | 6d | grid + LEVEL UP panel full |
| fn03 | STB launch | [Tomato, So I Played STEAL THE BRAINROT](https://www.youtube.com/watch?v=me4KS9lLWZA) | 1y | grid + models full |
| fn04 | STB 2 launch | [Avxry, Steal the Brainrot 2 is OUT NOW](https://www.youtube.com/watch?v=O1taA7tcJ4A) | 4mo | grid + models/billboards full |
| fn05 | STB Halloween | [JHAY, Walk Out in Tier 13](https://www.youtube.com/watch?v=ZFOgAPDQjZQ) | 1mo | grid |
| fn06 | Steal An Egg | [LcLc Playz, STARTING OVER](https://www.youtube.com/watch?v=I4XSf7lgg9A) | 2mo | grid |
| fn07 | STB 2 | [Avxry, x1000 LUCK](https://www.youtube.com/watch?v=09MfEOGlEEw) | 4mo | grid |
| fn08 | Steal An Egg | [ESPRITGAME, Secret Eggs](https://www.youtube.com/watch?v=2UKq_dl6Mhc) | 3mo | grid |
| fn09 | STB Honey event | [Hexsona, 10 Seconds RUINED](https://www.youtube.com/watch?v=OyKUOhDrItM) | 2w | grid |
| fn10 | STB Christmas stream | [Avxry, Christmas Admin Abuse](https://www.youtube.com/watch?v=j0HeKHrl8ko) | 6d | grid (6 h stream, half of it is other maps) |
| rb01 | SaB Christmas | [pmR, Stealing During Christmas Update](https://www.youtube.com/watch?v=VOL4GlWtN9M) | 1d | grid |
| rb02 | SaB early | [Foltyn, ROBLOX STEAL A BRAINROT](https://www.youtube.com/watch?v=xnt_2dht8c0) | 1y | grid |
| rb03 | SaB | [CaylusBlox, My Return](https://www.youtube.com/watch?v=FaxgKsm4uhs) | 1mo | grid + models full |
| rb04 | SaB Jupiter update | [steak](https://www.youtube.com/watch?v=tyTkcbu0CPs) | 2w | grid |
| rb05 | Devlog | [Domtu, Making Steal a Brainrot in 7 Days](https://www.youtube.com/watch?v=jfKRxTqqIno) | 1y | grid |
| rb06 | SaB paid | [LazarLazar, I Spent $5000](https://www.youtube.com/watch?v=f2I8sbXrPnA) | 1y | grid |
| rb07 | SaB | [Andevar, Crazy Servers](https://www.youtube.com/watch?v=m5HwcmnNklc) | 4d | grid |
| rb08 | SaB | [Bobert, $0 to $1T No Robux](https://www.youtube.com/watch?v=P0W_sV66aw0) | 1y | grid |
| rb09 | SaB | [peachblox, 24 Hours](https://www.youtube.com/watch?v=QrImQG44bGA) | 1y | grid |
| rb10 | SaB | [Nicks Blox, 1 of 1 Kitsune](https://www.youtube.com/watch?v=hq8VRFjtfPw) | 2w | grid + GUI full |

## 1. Fortnite STB copies the Roblox game almost one-to-one
Seen in fn03, fn04, rb02, rb03 and rb08:
- **Layout:** the same red-carpet belt down the middle, the same grey bases with green "Collect" pads, and the same red laser bars as the lock.
- **Building:** the same multi-floor bases.
- **Characters:** the same meme characters, with a floating name / rarity / $/s label over each one.
- **Feel:** in-game it plays like the Roblox game wearing a Fortnite skin. The only clearly Fortnite parts are the player outfits, the item hotbar (slap hand, items), sprint/slide movement and the Fortnite font.

**Why it "doesn't look like Fortnite":**
- Flat, saturated colours (bright red carpet, neon green pads, plain grey).
- Simple low-poly meshes with plain painted textures and no Fortnite PBR detail.
- Almost no post-process: no fog, bloom or colour grade.
- No Fortnite building pieces or props.
- Readable floating labels everywhere.

## 2. The models
- **Roblox SaB:** chunky, low-poly, cartoon or pixel-art textured characters. Examples are the pixel-faced skull "lucky blocks" in rb03 and simple meme animals and objects. They look meant to be read from far away, not up close. They barely animate: mostly they stand, bob and play a small idle.
- **Fortnite STB:** the same kind of models, for example the cake man with dot eyes in fn04 and the blocky men and dogs at launch in fn03. Mutations are shown as particle auras (lightning, sparkles) and colour swaps, not new models.
- **Steal An Egg:** pure voxel / Minecraft-style animals (fn06, fn08). It's the #2 steal game on Fortnite with even simpler art. So simple art sells in this genre.

**Can we make models like that? Yes.** This is easier than our Old Souls sets. Our pipeline already makes this kind of mesh: concept image, then a Hi3DGen mesh, then Blender decimate, UV and painted colour (the roblox-3d-model skill), then FBX into UEFN. Blender-by-hand also works for blocky/voxel ones.
- **Limit 1:** Hi3DGen runs one model at a time on a public HuggingFace Space, so 20 monsters is a few days of generation and fixing.
- **Limit 2:** the painted colour quality varies, so each model needs a check.

## 3. The GUI
**Fortnite STB today:**
- **Custom panels in Fortnite's own font:**
  - LEVEL UP panel per brainrot: portrait icon, level, base/max value, mutation icons, 1x/10x/100x buttons, orange SELL and red EXIT (fn02)
  - collection index with rarity tabs and silhouettes of locked ones
  - odds table per tier
  - fuse machine with "possible outcomes" and percentages
  - Christmas/Halloween pass with Quests / Shop / Streak tabs and day-reward cards
  - spin wheel
  - luck shop
- **On the HUD:**
  - cash bottom-left: big green text with a black outline
  - luck and tier
  - a custom scoreboard top-right: name, rebirths, steals, luck, cash
  - event countdowns on the right: Honey Event, Chill Hour, Heaven Event
  - control hints on the left
  - a custom-icon hotbar
- **In the world:** signs for VIP, Premium Shop, Eternal Machine and "Join our Discord", plus a patch-notes board.
- **Fortnite STB at launch (fn03, a year ago):** almost none of that. Cash, a basic shop (Slap, Speed, Traps), a scoreboard and the stock hotbar. The polished GUI came over 17 months and 666 updates.
- **Roblox SaB (rb10):**
  - a 2x3 grid of square buttons on the left: Shop, Rebirth, Index, Duels, Trade, Codes, with a "25% off" badge
  - cash bottom-left, plus a friend boost
  - event timers bottom-right
  - other panels: rebirth (needs specific brainrots), fuse machine, trading, codes, polls, base skins from an advent calendar

**Can I make a GUI like STB's?**
- **The look: yes, with work.** UEFN has UMG widgets with custom images, and Custom Buttons whose clicks fire Verse events ([Epic: custom buttons](https://dev.epicgames.com/documentation/fortnite/custom-buttons-in-fortnite)). Panel art (rounded frames, icons, portraits) I can make as textures. Portraits are renders of our own models.
- **The honest parts:**
  - I have never shipped a UEFN UMG UI.
  - In 2026 people report that UMG widgets added through Verse can't be used with a controller ([forum](https://forums.unrealengine.com/t/widget-blueprints-added-through-verse-cannot-be-navigated-on-controller/2711780), [forum](https://forums.unrealengine.com/t/bug-uefn-button-loud-controller-gamepad-buttons-completely-unresponsive-in-umg-widget-latest-uefn-version/2718056)). Buttons made in Verse code reportedly work. Controller and console players are a big share of Fortnite, so this must be tested early, and zaiyh has to test it.
  - Today's STB GUI is 17 months of work. The target for launch is STB-at-launch plus a bit, then grow it with updates.

## 4. What keeps both games alive (not the models)
- **Constant updates and events.**
  - Map-wide themed events: in Honey the whole map turns yellow with bee brainrots; also Void, Chill Hour, Christmas.
  - Seasonal passes, new rarities ("Eternal", "Absolute"), a fuse machine, luck.
  - Roblox SaB has had Jupiter, Hacker mutation, Halloween digging, Taco Tuesday and Egg updates in recent weeks.
- **"Admin abuse" events streamed live on YouTube.** Avxry's STB streams get 60-160K views each, and SaB streams get 100-280K. These are the creator spawning rare items for everyone on stream, an event players come in for.
- **Video creators drive it.** Every video here is a YouTuber playing. zaiyh's channel is our version of that.

## 5. Things we must NOT copy
- **The brainrot meme characters:** they're other people's characters.
- **The exact STB/SaB map look:** red carpet, grey bases, green pads, red lasers.
- **Their names, logo and title.**

We use the genre's parts (belt, bases, pads, lock, rebirth, index) with our own monsters, our own map and our own colour scheme (rules 1.6/1.7, our originality rule).

## 6. Correction to my design v0.1
- I wrote "night factory town". That's wrong for this genre. Every winning steal game is **bright and flat** (daytime, saturated colours, readable labels), and even STB's Halloween and Void events stay readable.
- A dark night map reads badly in thumbnails and from far away.
- **Fix:** keep the creepy monsters but put them in a **bright, colourful lab town**. Creepy lives in the monsters (stitched, one-eyed, toothy, glowing) and in event nights. The base map stays bright.

## 7. What needs to be done, in order
1. **Style test first (about half a day):**
   - Make 3 creepy monsters in our pipeline in the bright Roblox-like style.
   - Put them on a pedestal in a grey-box UEFN scene with a floating label.
   - Render it and put it next to an STB frame. zaiyh approves the look before any more art.
2. **GUI test (about a day):** one HUD (cash, luck, scoreboard) and one panel (the jar panel with SELL / LEVEL UP), built with Verse-made buttons. zaiyh tests it with mouse AND controller.
3. **Engine in grey boxes:**
   - belt
   - 8 bases
   - pedestals
   - collect pad
   - steal / carry / drop
   - lock lasers
   - slap / speed / trap shop
   - scoreboard
   - save data
   - rebirth

   zaiyh playtests it.
4. **Art for launch:** about 15-20 monsters, the lab town map built by hand, signs.
5. **Launch features:** index, events (2-3 themed), luck. Optional in-island shop: Epic pays 100% of V-Bucks value until 2027-01-31, then 50%.
6. **Launch with a YouTube video**, then updates every 2-4 days, with live event streams on zaiyh's channel.
