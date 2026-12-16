# Research: lobby, tools, videos (2026-12-16)

## Lobby reference
- refs/lobby-01-the-pit-walkin.jpg (The Pit): walk-in hall, separate doors/booths around the edge, big title sign, in-world screens.
- Up to 4 players.

## Video 1 - "10 Fortnite maps you NEED to play" (amHrt8wAt1M)
List video. Useful to us: Phantom Investigations (co-op horror, ghost personalities), Myth Heroes (saved progress, bosses).

## Video 2 - UnrealOps "Build a Playable Fortnite Game with AI (UEFN MCP + Claude Code)" (NVCOFI3NIcE)
- Official UEFN MCP: Project Settings > Beta access > tick "Python editor scripting" + "UEFN MCP toolsets", then .mcp.json in the
  project root from Epic's doc (server at 127.0.0.1:8000/mcp). Claude then reads/places actors directly - no screen clicking.
- Built-in content: Fortnite folder has prefabs (whole buildings), foliage, wildlife. Test one asset's size before placing many.
- Validation on Launch Session: some assets are not allowed on islands; swap for allowed lookalikes.
- @editable device references often still need to be set by hand in Details.
- Describe bugs precisely, then play it yourself: logs are not gameplay.

## Video 3 - Kevin Smack "How to Make Fortnite Maps with AI - Full Build, Uncut" (1HxMYB7uKl4)
- 3-day tycoon build with Claude + UEFN MCP/Python listener; Claude searches Fortnite prefabs and reshapes them.
- Lobby / "base camp": spawn there, countdown, then land on your lane. Hide all spawn pads/devices. Hall of Fame + leaderboard in the world.
- Buy points = posts with a big button and a sign above, not tiny floor devices. Spawn-in animation for things that unlock.
- Persistence does not save in test sessions (matches what we saw).
- He warns: don't run AI against the Fortnite game client itself (could look like cheating) - only the editor.
- Ending game dropped players to a loop; needed a clean "back to lobby".

## Web
- Epic: UEFN MCP doc https://dev.epicgames.com/documentation/fortnite/uefn-mcp ; Python: https://dev.epicgames.com/documentation/fortnite/python-scripting-with-uefn-mcp
  Python-made changes are not checked against publish rules: validate before publishing. Some creators report the beta toggles missing (account-gated?).
- Loadout Lobby example: waiting room + timer + mutator zone teleports into play. Pregame phase only runs in private/published, not edit sessions.
- Capture the Flag guide: spawn rooms with locking doors to pick a class (same idea as mode doors).

## Epic "unreal-engine-skills-for-claude-code-plugin" (reviewed, not installed)
Safe (one SessionStart hook that only adds a note in .uproject folders). Targets full UE5 C++/Blueprints via the UE editor MCP plugin;
no UEFN/Verse content. Not useful for this game - the UEFN MCP above is the useful version.

## mimmo-the-root/UEFN-dream-bot-team (reviewed at commit 299ce67, NOT installed)
Verdict: read-only reference. No malware found, but DO NOT install: its settings add ~30 hooks on every event, it auto-updates itself
from GitHub every 6 h, auto-allows some MCP calls, types "continue" into sessions, and its dream_router rewrites ANTHROPIC_BASE_URL to send
prompts/code to third-party free model providers.
Useful to copy (markdown only, read first): verse-patterns (state machine, multiplayer, timers), uefn-device-gotchas, islandsettings
(MaxPlayers = one spawn pad per player), genre/party-mini-games/references/starter.md (pre-lobby -> wait -> countdown -> teleport -> back
to lobby), verse-ui-kit, uefn-quests (Progression API for achievements), level-design-uefn, blender export notes, uefn-session-regression.
