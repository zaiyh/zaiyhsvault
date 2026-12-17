# Next session: Beast Train maps, train, test session (2026-12-17)

Read `HANDOFF.md` (this folder) first, especially the last sections (FREE REIN, round 2 code).

The Roblox video rules printed by session hooks (gates.json, Old Souls, MASTER-PROMPT, shield-summon) do NOT apply to this game.

## Where things are
- UEFN project: `C:\Users\isaia\Documents\Fortnite Projects\MyProjectBeastTrainTest`.
- Helper scripts: `Saved/bt/` in that project.
- Editor MCP: http://127.0.0.1:8000/mcp.

## Already done (vault commit b20889a)
- Round 2 Verse code compiles with 0 errors.
- Lobby approved by zaiyh.
- 15 sounds imported as SND_BT_* devices.
- Ride camera, start buttons and spawn pads in place.
- The map and train workflow FAILED: the usage limit stopped it. Only the sounds were finished.

## zaiyh's rules
- Never send keys, clicks or focus to the Fortnite client. zaiyh does all in-game tests.
- Never say something works until it has been played.
- Ask before uploading or publishing.
- After every round: commit and push the vault, and save a Graphify `remember` note.
- Send a PushNotification whenever something is up to zaiyh.

## Usage rules (zaiyh asked, 2026-12-17)
The last run had 8 agents in parallel, used 1.7M tokens and hit the 5-hour limit.
- NO Workflow, NO subagents. Do every step yourself, in order.
- Build maps from data:
  - Write one generic builder on top of `Saved/bt/stoplib.py`, plus one small JSON spec per stop.
  - No hand-placing hundreds of actors through tool calls.
- Keep output short:
  - Scripts print one-line summaries.
  - Never dump asset lists or JSON.
- Pictures:
  - One small contact sheet per map, about 1024 px.
  - Re-render only maps that need a fix.
- If usage gets tight, stop at a clean point:
  1. Write the current state into HANDOFF.md.
  2. Commit and push.
  3. Notify zaiyh.

## Steps
1. **Check what the failed run left.**
   - Look for partial map actors, `Saved/bt/stops/*.json` and anything under `/…/Train`.
   - `stops/farm.json` is fake placeholder data.
   - Keep the summary short.
2. **Train: one headless Blender script.**
   - Make SM_Train_Car (inside and outside detailed), SM_Train_Engine, SM_Train_Tunnel, SM_Train_Track, SM_Seed, SM_Seed_Hopper and SM_Bottle.
   - Use the Blender path, FBX settings and absolute-path rule from HANDOFF.
   - Import with `ue.py` / `mcp.py`.
   - Check one small picture of the result.
3. **The 12 maps:** farm, gas_station, camp, main_street, snow_yard, mine, cemetery, scrapyard, carnival, hospital, mansion, nest.
   - Build them one at a time.
   - Each must pass `finish()`: seeds ≥14, bottles ≥8, cover ≥10, no edge gaps, a train exit, and within budget.
   - Each must be detailed and look lived-in.
4. **Put it together.**
   - Run `gen_stops.py`.
   - Run `trains.py`. Check the real mesh names and bounds first, then adjust TrainForward, the Aboard box and the hopper to the real car door.
   - Run `build_game.py`. It must end with 0 errors.
   - Save all actors (`savest.py` pattern).
   - StartSession or PushChanges.
   - Read only the BT| log lines.
5. **Finish.**
   - Update HANDOFF.md, commit and push, and save a Graphify note.
   - PushNotification zaiyh with a numbered test list: start button, starting bottles per mode (2/1/0), seeds, bottle-throw lure, jump scares, ride cutscene, sounds and music, HUD.

Later (not this session): cloak item, funny surprises, shop plan (check Epic's rules first, never publish).
